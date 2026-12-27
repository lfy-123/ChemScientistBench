# Molecular origin of the 3T-CN backbone substitution effect in a PM6-derived donor segment

**Submission:** schema `research-submission/v1-20261014` (see `report/results.json`).
All scientific calculations and all numerical parsing/analysis were executed as
managed jobs (Action layer `optimize_geometry`/`calculate_energy` on backend `xtb`;
native `xtb` 6.7.1 and ORCA 6.1.1 jobs; programmable analysis programs on runtime
`core`). No scientific number quoted here was produced by an unmanaged interpreter.

---

## 1. Direct answer

Replacing the fourth backbone unit **BDD → 3T-CN** at the terminal junction of the
matched segment `BDT-F–BDD–BDT-F–X` (X = BDD in **TET_A**, 3T-CN in **TET_B**; every
residue exactly as specified in `data/inputs/system.json`: BDT-F with F on the
bridging carbon, methyl instead of n-octyl chains, H caps at free backbone ends,
3T-CN joined through its 5″-thiophene 2-position, 3′-CN retained, unprimed-5 H-capped)
changes the donor's electronic behavior and aggregation tendency through **three
molecular effects that are separable in this model**, and **not** through the two
effects one might naively expect (junction torsion or junction bond weakening):

| quantity (matched protocol) | TET_A (…–BDD) | TET_B (…–3T-CN) | Δ (B–A) |
|---|---|---|---|
| junction torsion minimum (GFN2 relaxed scan) | 178.2° | 178.4° | ≈0 |
| barrier to 90° twist (same junction) | 0.317 eV | 0.263 eV | −0.05 eV |
| terminal-junction BDE (GFN2, relaxed doublet radicals) | 6.47 eV | 6.72 eV | **+0.26 eV (stronger)** |
| HOMO (PBEh-3c sp) | −5.833 eV | −5.901 eV | −0.068 eV |
| LUMO (PBEh-3c sp) | −2.482 eV | −2.565 eV | −0.084 eV |
| H–L gap | 3.351 eV | 3.335 eV | −0.015 eV |
| vertical IE (ΔSCF, +1 doublet, gas) | 3.880 eV | 3.958 eV | +0.078 eV |
| permanent dipole | 0.61 D | 1.47 D | **+0.86 D** |
| TDA S1 onset | 2.359 eV | 2.350 eV | −0.009 eV |
| clash-free close π-stack slips (frozen monomers) | 1 (−1.19 eV best) | 7 (−2.41 eV best) | — |

So: **the backbone becomes a slightly deeper, harder-to-oxidize donor with an
essentially unchanged optical gap and a much stronger end-chain dipole, its terminal
junction is if anything chemically stronger, and it gains access to a broader set of
closer interchain packing registers.** Donor energetics and aggregation are explained
by one coherent account: the 3T-CN unit is an intrinsic acceptor-like dipolar end group
whose effect is *added* to the backbone largely intact (electrostatics nearly additive),
while its smaller, more linear trimeric core exposes fewer steric crosslinks than the
bulky benzodithiophene-flanked diketopyrrolopyrrole it replaces, allowing closer π-slip
stacking. Nothing in the conformational or bond-strength data supports a torsional or
junction-lability mechanism.

**Which effects belong to the constituent units vs the backbone (the transfer test):**

* *Unit-intrinsic (transfer directly):* the junction torsion scale (dimer scans
  DIM_A/DIM_B barriers 0.31/0.25 eV already reproduce the tetramer values 0.32/0.26 eV)
  and the local dipole magnitude (unit Δ +1.28 D → tetramer Δ +0.86 D, nearly additive).
* *Backbone-emergent (do NOT transfer from isolated units):* the frontier-level and
  redox ordering **change sign on incorporation** — the isolated 3T-CN unit has the
  *smaller* gap (4.630 vs 4.770 eV) and the *lower* vertical IE (3.800 vs 3.952 eV,
  easier to oxidize) than BDD, yet the tetramer ending in 3T-CN has the deeper HOMO
  (−5.901 vs −5.833 eV) and the *higher* vertical IE (3.958 vs 3.880 eV, harder to
  oxidize). The B–A HOMO difference also grows non-additively with conjugation length
  (dimer −0.027 eV → tetramer −0.068 eV, ≈2.5×), so isolated-unit values both
  under-predict and mis-sign the orbital effect in the chain. The stacking-registry
  difference is a strictly two-chain emergent property of the substituted backbone
  (no single-unit quantity predicts it), and the junction BDE difference (6.72 vs
  6.47 eV, stronger with 3T-CN) is a junction-*pair* property: the dimer-level
  cleavage is nearly isoenergetic (6.67 vs 6.70 eV) and the connection-orientation
  control moves the tetramer value by only 0.002 eV.

## 2. Action sequence actually executed (all managed)

1. **Model construction** (program `job_2167759e0bd44647bb13866eb6c7441c`,
   key `build-systems-v2`; trimer `job_da7f7d51578c477b9fe15d46820a4abe`):
   RDKit explicit named-graph builders for BDT-F/BDD/3T-CN from the `system.json`
   graphs, connectivity per spec, Kekulized aromatic fragments, methyl side chains,
   H caps; formula/SMILES verified (e.g. 3T-CN C₁₅H₁₂N₂S₃ family with 3′-CN; tetramer
   formulas in `outputs/build_manifest.json`). Outputs: `outputs/structures_clean/`,
   labeled xyz with atom-name comments in `outputs/built_structures_labeled/`.
2. **Conformers/geometry** (Action `optimize_geometry`, backend `xtb`, GFN2-xTB tight,
   charge 0 singlet) for all 9 neutral systems → `outputs/geom_xtb/*.xyz`; ETKDG+MMFF
   seeding only as starting points.
3. **Torsion landscapes** (native `xtb`, `$scan` in xcontrol, 25 points −180…180°,
   keys `torsion-scan-*`; jobs `job_b8d7a64c…` (TET_A terminal), `job_71abe48b…`
   (TET_B terminal), four internal-junction scans, three dimer controls incl. the
   connection-flip control DIM_B2 `job_485794b9…`).
4. **DFT electronic structure** (native `orca` single points on GFN2 geometries;
   keys `orca-spP-*`, `orca-spW*`): PBEh-3c + TDA8 (dipoles) and wB97X-D3/def2-SVP +
   TDA12 (dipoles, quadrupoles, polarizabilities) for units/dimers/trimer; both levels
   for the matched tetramers (12 procs, 45 GB for tetramer wB97X).
5. **Redox states** (keys `orca-catP/anP/catW/anW/catWX/anWX-*`): ΔSCF single points,
   strict +1/−1 charge, doublet multiplicity, frozen neutral geometry; ⟨S²⟩ audit
   0.775–0.854 (near-pure doublets).
6. **Junction cleavage** (program `job_9f2e8dd27ced4b1cad30014ae5550aa2` for radical
   fragments FRAG_LA/RA/RB/RB2/D1 with verified radical centers; GFN2 doublet
   optimizations keys `xtb-rad-*`; PBEh-3c sp keys `orca-spP-FRAG_*`):
   BDE = E(frag_L•)+E(frag_R•)−E(parent).
7. **Aggregation** (programs `job_c38c0ca7…` two-chain stack seeds, `job_1914af20…`
   frozen slip grid; Action `calculate_energy` batches `stack-sp-v1`,
   `gfn2-sp-stackopt-v1`, `gfn2-sp-monomers-v1`): (a) fully relaxed GFN2 two-chain
   dimers in syn-0/half-slip/antiparallel registries; (b) rigid-monomer slip grids
   (d 3.6–5.2 Å × s −9…+9 Å, clash-filtered at 2.4 Å) single-pointed at GFN2.
8. **Evidence assembly** (programs keys `parse-evidence-v6/v7`,
   `final-analysis-v3/v4`): deterministic extraction of every managed log into
   `outputs/orca_parsed.json` (91 entries) and derived quantities into
   `outputs/analysis_summary.json`. The submission registry
   `outputs/submission_registry.json` maps every submission key to its job id.

## 3. Methods and parameters (exact)

* **xtb 6.7.1**, GFN2-xTB, tight optimizations (`--opt tight`), UHf where noted
  (`--chrg 0 --uhf 1` doublet radicals; scan mode via `$scan` xcontrol with explicit
  1-based atom indices from the connection-site manifest).
* **ORCA 6.1.1**: `! PBEh-3c TightSCF` (+`%elprop Dipole`, `+ %tddft nroots 8 tda`);
  `! wB97X-D3 def2-SVP def2/J RIJCOSX TightSCF` (+Dipole/Quadrupole/Polar,
  `%tddft nroots 12 tda`). Memory rule `%pal nprocs × %maxcore ≤ job memory`
  (4×1800/9216 MB; 4×3200/14336 MB; 12×3500/45056 MB).
* **Electronic states declared everywhere**: neutral 0/singlet; cation +1/doublet;
  anion −1/doublet; radicals 0/doublet. Methyl-for-octyl and H-cap conventions per
  `system.json`.
* DFT used only for single points on GFN2 geometries (energy decomposition without
  level-mixing at the geometry stage); no DFT geometry optimizations in the final
  numbers except where explicitly stated as caveats.

## 4. Key intermediate results

* GFN2 energies (Eh): UNI_BDTF −71.40633, UNI_BDD −70.04780, UNI_3TCN −50.34287,
  DIM_A −140.47747, DIM_B −120.76410 (DIM_B2 −120.75920, 6.5 kJ/mol above),
  TET_A −279.96949, TET_B −260.26453; doublet radicals FRAG_LA −210.29223,
  FRAG_RA −69.43963, FRAG_RB −49.72523 (FRAG_RB2 −49.72530), FRAG_D1 −70.79258.
* PBEh-3c vertical IE/EA (eV): TET_A 3.880/4.438, TET_B 3.958/4.506;
  units BDT-F 3.443/4.355, BDD 3.952/4.437, 3T-CN 3.800/4.548.
* Torsion: all minima |φ| ≥ 177.8°; A-vs-B differences ≤0.05 eV (terminal junction),
  internals ≤0.02 eV; 0° strain ≤0.12 eV everywhere.
* Slip grid (frozen GFN2 monomers): TET_B best −2.41 eV at d=4.0 Å, s=−4.5 Å;
  TET_A only one clash-free point (−1.19 eV at d=5.2 Å, s=0) — the BDD-side
  thiophene-methyl sweep sterically forbids close slips for TET_A within this grid.
* Deformable GFN2 dimers (with deformation contamination, magnitudes only):
  syn-0 −4.81 (A) vs −4.28 (B) eV; half-slip −0.14 (A) vs −2.41 (B) eV;
  antiparallel −0.44 vs −0.64 eV.

## 5. What the model can and cannot separate

**Can:** intramolecular planarity, frontier-level redistribution, junction
heterolysis-style bond strengths, permanent multipole differences, two-body π-stack
registry availability at fixed conformations, and the dimer→tetramer amplification of
the orbital substitution effect.

**Cannot separate (with this evidence):** (i) inductive vs mesomeric contributions to
the 0.07–0.08 eV level shifts (no energy-decomposition scheme was run); (ii) the
stacking-preference energy from its entropic and cooperative-crystallization parts
(single dimers, 0 K); (iii) charge-transfer-mediated aggregation quenching (no
interchain TD runs); (iv) any regioregularity or random-copolymer statistics of PM6
(each chain is one sequence; the 5′/5″ flip control shows a 0.7 D dipole spread that
this would induce in reality); (v) solid-state polarization offsets to IE/EA (~1 eV);
(vi) side-chain-length effects (methyl convention).

## 6. Honest accounting of failures and partial states

* Early single-point/Hessian jobs labeled as optimizations (misused `xtb --oh`) were
  discarded and redone as proper `--opt` runs; the stack-seed builders v1/v3 emitted
  single-chain files by mistake and were superseded by `job_c38c0ca7…` (292/276-atom
  true dimers verified).
* The first radical builder produced closed-shell duplicates; corrected in
  `build-radicals-v3` with explicit radical electrons (verified H-counts, ⟨S²⟩).
* The first deck generator violated the %maxcore×nprocs rule (rejected, fixed in v3);
  the first five radical sp jobs staged MMFF geometries and were canceled
  (`canceled` section of the registry) before GFN2 geometries were available, then
  resubmitted correctly (keys `…-v2`).
* TRIMER GFN2 optimization hit the cycle limit (gradient 7.9e-5 Eh/a0) — retained with
  this caveat (E15); it is only used in the assembly trend, not in the A/B contrasts.
* DIM_B2/FRAG_RB2 flip controls: frontier levels insensitive (Δgap 0.015 eV) but
  dipole differs by ~0.7 D — reported, not hidden.
* Parse/analysis staging errors (three failed/invalid submissions before
  `parse-evidence-v6`) were corrected by declaring every log as a named staged input;
  the final table `outputs/orca_parsed.json` comes from `job_ecda46a5…`.
* wB97X-D3 tetramer anion ΔSCF values (EA ≈1.6–1.8 eV) reflect the frozen-geometry
  vertical process of a functional with a much deeper LUMO; only differences were used.

## 7. File map (workspace-relative)

Code: `code/build_systems.py`, `code/build_trimers.py`, `code/build_radicals3.py`,
`code/prep_native_inputs.py`, `code/make_orca_decks.py`, `code/build_stack_seeds.py`,
`code/make_stack_grid.py`, `code/parse_results*.py`, `code/final_analysis.py`.
Structures: `outputs/structures_clean/`, `outputs/geom_xtb/`, `outputs/radicals/`,
`outputs/radicals_gfn2/`, `outputs/stack_seeds/`, `outputs/stack_grid_v2/`.
Input decks: `outputs/scan_inputs/`, `outputs/orca_decks/`.
Evidence: `outputs/orca_parsed.json`, `outputs/analysis_summary.json`,
`outputs/submission_registry.json`, `outputs/build_manifest.json`,
`outputs/stack_grid_manifest.json`, per-job logs under `outputs/execution_jobs/`.
Deliverables: `report/results.json`, `report/report.md`.
