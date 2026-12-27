# Dye 2a acid–base response: which molecular changes explain the combined optical and NMR observations?

## Direct answer

**Base response (water, pH14 → 440 nm band): net proton exchange.** The principal color switch is explained by removal of the two phenolic protons — H map **60** from **O57** and H map **59** from **O58** — giving the diphenolate **C30H18N6O4(2−)** (model M1). At one consistent method (ORCA 6.1.1 wB97X-D4/def2-SVP TD-DFT, 8 singlet roots, gas phase, on GFN2-xTB-optimized geometries), the neutral parent's brightest band at **3.279 eV / 378.1 nm (f = 2.28)** moves to **2.170 eV / 571.5 nm (f = 1.78)** in the diphenolate: a **−1.109 eV** red shift with dominant phenolate-ring → azo/lactam charge-transfer character (dominant hole 136a → particle 137a, weight 0.52). The observed pH2→pH14 shift is 350→440 nm (**−0.724 eV**). Quantitative residual: calculated band is **−0.648 eV** below the observed 440 nm band — retained, not hidden (gas-phase vertical TD-DFT, no hydration or vibronic broadening).

**Acid response (water, pH2 → 350 nm band): not identified to a single site.** All seven computed charged acid models (monocations at azo N34/N35, carbonyl O9/O10, lactam N11/N12, and the N11/N12 dication) **red-shift** the brightest band (−0.90 to −2.24 eV vs neutral) or fall into the NIR (dication: 1.035 eV / 1198 nm), so **no computed charged model reproduces the observed 3.542 eV (350 nm) band**. Only carbonyl-O9 protonation (M5) retains strong blue-side states (456.0 nm, f = 0.38; 316.7 nm, f = 0.92) alongside a red band. The acid-responsive species is therefore best described as a neutral or weakly protonated hydrated population; this remains unresolved.

**Redistribution vs net proton exchange — discriminated by actual computations.** Three chemically admissible models with the **unchanged 20-H inventory** were built and computed end-to-end (same optimization + TD-DFT protocol):

| Model | Internal change (atom-mapped) | Brightest band | ΔE vs neutral M0 |
|---|---|---|---|
| M9 hydrazone/quinoid | H60 O57→N34; ring-B quinoid redraw | 3.108 eV / 399.0 nm (f 2.13) | **−0.171 eV** |
| M10 azonium/amidate | H7 N12→N35 (N12⁻/N35⁺ ion pair) | 2.375 eV / 522.1 nm (f 1.95) | **−0.904 eV** |
| M11 intramolecular salt | H59 O58→N12 (O58⁻/N12⁺) | 1.982 eV / 625.4 nm (f 1.95) | **−1.296 eV** |
| M1 net deprotonation | H59, H60 removed (phenolates) | 2.170 eV / 571.5 nm (f 1.78) | **−1.109 eV** |

Redistribution **can** produce switch-scale optical shifts in principle (M11: −1.296 eV), but none of the computed alternatives combines the optical shift with the **phenolic-proton loss** bookkeeping that the base-side NMR downfield shift (−0.70 ppm) requires: M9 keeps every proton where it was optically relevant and barely moves the band (−0.171 eV); M10 and M11 relocate protons onto internal acceptors rather than removing them. **Net deprotonation (M1) is the only computed model satisfying both the optical magnitude class and the proton bookkeeping.** This conclusion is bounded to the three computed alternatives; no claim is made that every conceivable neutral microspecies is excluded.

**NMR side.** The phenol-adjacent aromatic-H triad (6.95 / 6.80 / 6.10 ppm, DMSO, TMS) is explained at **proton-inventory and geometry level**: all **16 mapped aromatic C-H sites** (maps 19,20,21,22,29,30,31,32,41,43,45,46,51,53,55,56) are geometrically retained in every optimized model, including the diphenolate — so the base shift cannot reflect loss of these protons and must reflect phenolate-driven electronic redistribution. **No calculated ppm shifts were produced**: the frozen Action catalog contains no NMR/shielding Action, and native ORCA NMR input decks are outside the exposed native contract. The sign pattern (acid +0.15, base −0.70 ppm) is consistent with phenol H-bond strengthening (acid) and phenolate formation removing a deshielding source (base), but this is interpretation, not computed evidence.

**Joint assignment.** Base-responsive functionality = the two phenolic OH groups; dominant water species at pH14 plausibly the diphenolate, with the mono-phenolate the plausible DMSO-base NMR contributor if only partial deprotonation occurs there. Acid-responsive species = unresolved site; candidates constrained but not identified. Water optics and DMSO NMR are kept distinct throughout; the two contexts need not share a dominant microspecies.

## Action sequence, software, methods and parameters

1. **Model construction** (`code/build_models.py`, managed analysis job `job_670b76086b1542d9a89cd6c1012bea30`, runtime `core`, RDKit 2025.09.5): 12 chemically admissible models from `data/parent_identity.json` — neutral parent, diphenolate, mono-phenolate, 6 monocation site probes, dication, and 3 internal-redistribution tautomers. Every model preserves the C30N6O4 heavy skeleton with parent atom maps 1–60; electron count = 274 in all; charges −2…+2; ETKDGv3 embedding, seed 20261202. Inventory: `outputs/execution_jobs/job_670b76086b1542d9a89cd6c1012bea30/outputs/models_inventory.json`.
2. **Geometry optimization** (Action `optimize_geometry`, backend `xtb`, GFN2, `optimization_level normal`, 2 cores/4 GB per item; batches `batch_9d75ca09…` + `batch_f03bb8f9…`): all 12 converged (`GEOMETRY OPTIMIZATION CONVERGED` verified in each stdout.log). Optimized geometries consolidated by `code/collect_opt.py` into `outputs/execution_jobs/job_3a5a35b5a25c4c8cbcd28c6e5abad593/outputs/opt_structures/`.
3. **TD-DFT** (Action `calculate_excited_states`, backend `orca`, 12 jobs): method `wB97X-D4`, basis `def2-SVP`, `excited_state_method tddft`, 8 singlet roots, tolerances 1e-05/1e-06 Hartree, strict charge/multiplicity per model (0/1, −2/1, +1/1, +2/1), 12 cores / 60 GB each. `SCF CONVERGED` and `ORCA TERMINATED NORMALLY` verified in all 12 `job.out` files. (The Action is not batch_safe, so 12 individual submissions were used; a first xTB batch was rejected by the strict electronic-state preflight and resubmitted with explicit charge/multiplicity.)
4. **Consolidation and comparison** (managed programs `code/extract_td.py` → `td_summary.json`, `code/geom_probe.py` → `geom_probe.json`, `code/compare_obs.py` → `comparison.json`, which reads `data/observations.json` directly; ΔE computed as E_calc − E_obs with E[eV] = 1239.841984/nm).
5. **Solvent-response convention**: one consistent convention is used for all optical comparisons — isolated-molecule (gas-phase) vertical singlet excitations on xTB-optimized geometries; observed bands are water absorption maxima; residuals are stated, never absorbed.

## Key intermediate results

Brightest vertical band per model (from `outputs/execution_jobs/job_3e8d06e1418c40be9b2a2a85b5d0d09b/outputs/td_summary.csv` and `comparison.csv`):

| model | brightest eV | nm | f | ΔE vs pH14 obs (2.818 eV) | ΔE vs pH2 obs (3.542 eV) | ΔE vs neutral |
|---|---|---|---|---|---|---|
| M0 neutral | 3.279 | 378.1 | 2.277 | +0.461 | −0.264 | 0 |
| M1 diphenolate | 2.170 | 571.5 | 1.783 | −0.648 | −1.373 | −1.109 |
| M2 dication | 1.035 | 1198.4 | 2.069 | −1.783 | −2.508 | −2.244 |
| M3 cation N34azo | 1.946 | 637.2 | 0.713 | −0.872 | −1.597 | −1.333 |
| M4 cation N35azo | 1.800 | 689.0 | 1.172 | −1.018 | −1.743 | −1.479 |
| M5 cation O9 | 3.915 (st8) | 316.7 | 0.915 | +1.097 | +0.372 | +0.636 |
| M6 cation O10 | 1.832 | 676.6 | 0.877 | −0.985 | −1.710 | −1.446 |
| M7 cation N11 | 1.861 | 666.3 | 1.090 | −0.957 | −1.682 | −1.418 |
| M8 cation N12 | 1.913 | 648.3 | 1.114 | −0.905 | −1.630 | −1.366 |
| M9 hydrazone | 3.108 | 399.0 | 2.129 | +0.290 | −0.435 | −0.171 |
| M10 azonium | 2.375 | 522.1 | 1.948 | −0.443 | −1.168 | −0.904 |
| M11 zwitterion | 1.982 | 625.4 | 1.947 | −0.835 | −1.560 | −1.296 |

M5 additionally has strong states at 664.8 nm (f 0.85) and 456.0 nm (f 0.38). M1 first strong state: 1.268 eV / 977.7 nm (f 0.596). Supplied observations (never mixed with calculations): water pH2 350 nm, pH14 440 nm; DMSO/TMS aromatic-H 6.95 / 6.80 / 6.10 ppm.

## What is identified vs unresolved

**Identified:** the phenolic OH groups (O57-H60, O58-H59) as the base-responsive functionality, with net loss of both protons at pH14; direction, magnitude class and charge-transfer character of the base optical switch; retention of all 16 aromatic protons in every responsive model.

**Unresolved:** the acid protonation site (no computed charged model matches the 350 nm band); mono- vs di-phenolate populations in water and DMSO; quantitative NMR ppm shifts (not computable with exposed tooling); exact hydrated band positions (gas-phase vertical residuals −0.648 eV at the base end); ring-A analogs of the hydrazone tautomer and multi-site redistribution combinations.

## Output files

- `report/results.json` — structured record (objects, methods, hypotheses, decisions, calculation records, quantities, claims, artifacts, conclusion, limitations, failure report).
- Model inventory: `outputs/execution_jobs/job_670b76086b1542d9a89cd6c1012bea30/outputs/models_inventory.json`
- Optimized structures (12): `outputs/execution_jobs/job_3a5a35b5a25c4c8cbcd28c6e5abad593/outputs/opt_structures/*.xyz`
- TD-DFT consolidated: `outputs/execution_jobs/job_3e8d06e1418c40be9b2a2a85b5d0d09b/outputs/td_summary.json` / `.csv`
- Aromatic C-H probe: `outputs/execution_jobs/job_549b1bbde74840f5a848c7c8dc61d7a5/outputs/geom_probe.json`
- Observation comparison: `outputs/execution_jobs/job_2deaa819bb2343c78caef2b80d3ac6fa/outputs/comparison.json` / `.csv`
- Native ORCA outputs (examples): `outputs/execution_jobs/job_19306cdf7fdb49bfa946d1b5e9349320/outputs/calculate_excited_states/orca/9f67d921c6c6/job.out` (M0), `.../job_f1a02cac…/orca/c146ecc895e0/job.out` (M1), `.../job_fe26e627…/orca/c8cb342a395d/job.out` (M9), `.../job_0e4ccc45…/orca/7d502d98e8b2/job.out` (M10), `.../job_4ea9f399…/orca/f8ad1dec425d/job.out` (M11)
- Analysis programs: `code/build_models.py`, `code/collect_opt.py`, `code/extract_td.py`, `code/geom_probe.py`, `code/compare_obs.py`

## Failure / recovery record

Recovered failures: one execute_action without submission_key (rejected, resubmitted); analysis-program runs v1–v7 (missing JobContext import; RDKit drops bracketed `[H:n]` into implicit H — fixed by rebuilding the explicit mapped parent from the supplied bonds list; RWMol API errors), final run v8 succeeded; xTB batch v1 rejected by the strict electronic-state preflight for charged models, resubmitted with explicit charge/multiplicity; `calculate_excited_states` is not batch_safe → 12 individual submissions; geom_probe v1/v2 numpy bug → v3; compare_obs first submission rejected (script not yet written) → resubmitted. No NMR-shielding calculation was attempted because no such Action exists in the frozen catalog and the native ORCA contract does not expose NMR decks — a capability boundary, documented rather than silently skipped.
