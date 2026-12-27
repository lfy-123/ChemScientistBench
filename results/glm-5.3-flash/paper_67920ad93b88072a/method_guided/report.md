# N-Phenylbenzamidine + Benzil → Tetraphenyl Imidazolone under BF₃·OEt₂: Computational Mechanistic Study

## 1. Direct answer

**Question.** How does N-phenylbenzamidine react with benzil in the presence of BF₃·OEt₂ to form the tetraphenyl imidazolone O=C1–N(Ph)–C(Ph)=N–C1(Ph)Ph, and what controls the accessibility of competing routes and the observed connectivity?

**Answer supported by this run's computations.**

1. **The reaction is strongly product-driven.** The balanced net organic reaction
   `amidine + benzil → imidazolone + H₂O` has a gas-phase GFN2-xTB electronic reaction energy of **−52.54 kcal/mol** (E(product) + E(H₂O) − E(amidine) − E(benzil) = −77.92742747 − 5.07054444 + 82.91425158 Eh). The product-containing endpoint conserving BF₃ (`product + BF₃ + H₂O`) lies **−61.29 kcal/mol** below `amidine + benzil + BF₃`, and relaxes to three *separated* fragments (no cross-fragment bonds detected), i.e. the neutral product, free BF₃ and water are each stable final species — this is the stabilized product-containing endpoint.

2. **The naive stepwise route is refuted at this level.** We built and optimized every candidate of the canonical sequence (N–C addition by each nitrogen, proton transfer, second N–C ring closure on intact benzil, cis/trans diol variants, BF₃-assisted variants). In **all** of these, the benzil C–C bond **cleaves** during optimization (C···C distance 3.5–3.7 Å, Wiberg bond order below the 0.15 reporting threshold) instead of giving a hemiaminal or 5-membered cyclic-diol minimum; the amidine condenses toward benzoyl-imine-type connectivities (N=C WBO up to 2.05). No stable 5-membered cyclic diol minimum was found, and cis/trans ring-closure attempts converged to the *same* ring-contracted artifact (ΔE = 0.0006 kcal/mol).

3. **The two amidine nitrogens are strongly inequivalent.** The imine-N (=NH) branch lies ~50 kcal/mol below the anilide-N (NH–Ph) branch in the unassisted comparison (+32.12 vs +81.96 kcal/mol vs amidine+benzil) and ~27 kcal/mol below it in the BF₃-assisted comparison (+20.68 vs +47.42 kcal/mol vs amidine+benzil+BF₃). The imine nitrogen is the computed preferred initial-connection site.

4. **BF₃ acts as a carbonyl-activating Lewis acid.** BF₃ binds benzil's carbonyl oxygen in every assisted candidate (B–O 1.51–1.71 Å) and lowers the imine-N branch by **11.4 kcal/mol** (32.12 → 20.68 kcal/mol). It does not by itself enable ring closure in our searches. This molecular evidence is consistent with the observed catalyst control (64% yield with BF₃·OEt₂, **0% without**), with DMAP suppression (30%; Lewis-base sequestration of BF₃ — directly supported by our Et₂O-containing endpoint relaxing to a BF₃–OEt₂ adduct, B–O 1.649 Å), with BHT having no effect (62% — no radical pathway), and with molecular sieves slightly improving yield (70% — removal of the water coproduct of the condensation). The additive effects themselves are supplied observations; only the BF₃ binding and the BF₃–ether adduct are computed.

5. **Highest relative-energy region.** On the common balanced references, the highest computed regions are the ring-closure endpoints (+76.8 to +83.3 kcal/mol unassisted; +60.6 kcal/mol with BF₃). No transition states were located in this run, so these are candidate-well energies on a common reference — **not** local barriers, and not a rate-determining-step assignment.

**Honest mechanistic reading.** The computed evidence supports: (i) carbonyl activation by BF₃ as the necessary first step (no stable connected minimum is found close to unassisted reactants), (ii) the imine nitrogen as the lower-energy initial connection, and (iii) a product-favorable condensation. The specific path from activated benzil to product — likely involving either benzil C–C bond participation or a concerted condensation that our discrete-intermediate search could not resolve — remains open at this level of theory, and we report the benzil C–C cleavage in all relaxed candidates as a genuine computed finding rather than forcing the canonical intermediates.

## 2. Action sequence, software, methods and parameters

| Stage | Tool | Software/Backend | Settings |
|---|---|---|---|
| Monomer build | `submit_analysis_program` (runtime `core`) | RDKit ETKDGv3 + MMFF | 8 conformers, seed 0xC0FFEE |
| Monomer optimization | `optimize_geometry` ×6 (`batch_f6de552d31474bc2b5badfe80855f1d1`) | xTB 6.7.1 (`backend_id=xtb`) | GFN2, tight, chrg 0, mult 1 |
| Intermediate build | `submit_analysis_program` (`build-intermed-002`, `cyc-restart-001`, `cyc-bf3-build-002`) | NumPy coordinate surgery | explicit atom maps |
| Intermediate optimization | `optimize_geometry` ×13 (`batch_7c5a9b2e78394faab6db4c58d6fabd52`, `batch_19793c2d28bf4944ab14d5a997f0557e`, `batch_baf418c5a30a4e4da7125e74f920769a`) | xTB 6.7.1 | GFN2, normal, chrg 0, mult 1 |
| Bond orders | `calculate_bond_orders` ×3 (`wbo-I1a-001`, `wbo-I1b-001`, `wbo-cyc-001`) | xTB 6.7.1 | GFN2, minimum_bond_order 0.15 |
| Endpoint energy check | `calculate_energy` (`cyc-trans-energy-001`) | xTB 6.7.1 | GFN2, single point |
| Connectivity/WBO/ledger analysis | `submit_analysis_program` ×8 | runtime `core`, NumPy | covalent-radius × 1.25 bond detection; union-find fragments; 1 Eh = 627.5094740621 kcal/mol |

**Model condition (verified, not assumed):** every executed xTB call was `--gfn 2 --chrg 0 --uhf 0 --opt {tight|normal}` — **gas phase**. ALPB(toluene) was requested in the method spec but was **not applied** by the Action backend (no `--alpb` in any command line; `GBSA solvation false` in all Calculation Setup blocks). All energies reported here are therefore gas-phase electronic energies; this is stated in every artifact.

**Temperature/standard state:** no thermal corrections were applied (electronic energies at 0 K reference geometries). The experimental 115 °C bath temperature was **not** used as a thermochemistry temperature. Comparisons are between fixed inventories of optimized minima, i.e. ΔE, not ΔG.

## 3. Important intermediate results

### 3.1 Atom mapping (preserved through all artifacts)
0-based xyz frame: amidine atoms 0–26 (N0 imine + H15, C1, N2 anilide + H16, phenyl 3–14); benzil atoms 27–52 (O27=C28 carbonyl A, C35=O36 carbonyl B, phenyls 29–34 / 37–42); BF₃ appended last (B = second atom of its 4-atom block). The .wbo files use the 1-based frame of the same ordering (N1, C2, N3, H16, H17, O28, C29, C36, O37) — verified independently by valence classification (H-like atoms are exactly 16–27 & 44–53, O-like 28 & 37, N-like 1 & 3).

### 3.2 Branch energies (kcal/mol, gas-phase electronic)

| Structure | Connectivity (audited) | ΔE vs its reference |
|---|---|---|
| I1a (imine-N, unassisted) | N1=C36 (2.05), C29=O28 (1.68), **C29–C36 cleaved**, both N–H kept | **+32.12** (vs amidine+benzil) |
| I1b (anilide-N, unassisted) | H17→O28 (0.889), N1=C36 (1.42), C29–OH (0.98), **C–C cleaved** | **+81.96** |
| cyc_I2_cis (ring attempt) | ring-contracted artifact (3-membered N–C–C ring), **C–C cleaved** | **+76.83** |
| cyc_I2_trans (ring attempt) | same artifact as cis | **+76.83** (Δ vs cis = 0.0006) |
| cyc_I1b (H-transfer variant) | N1=C35 (1.29), H17 on O27 (0.963), ring open | +83.25 |
| I1a_BF3 | as I1a + BF3–O36 (1.546 Å) | **+20.68** (vs amidine+benzil+BF₃) |
| I1b_BF3 | as I1b + BF3–O36 (1.510 Å) | **+47.42** |
| cyc_BF3 (BF₃-assisted ring attempt) | BF3–O27 (1.707 Å), N2···C28 = 2.38 Å (not bonded) | **+60.55** |
| END: product+BF₃+H₂O | 3 separated fragments (50/4/3), no cross bonds | **−61.29** (vs amidine+benzil+BF₃) |

### 3.3 Key Wiberg bond orders (original 1-based frame, `outputs/research/wbo_final.json`)
- I1a: N1=C36 2.047 (Schiff base), O28–C29 1.68 (intact carbonyl), N1–H16 0.84, N3–H17 0.943; 29–36 pair absent.
- I1b: H17–O28 0.889 (proton transferred), O28–C29 0.984 (tetrahedral C–O), N1=C36 1.424, N3–C2 1.552.
- cyc_I2_cis: N1–C29 0.898, N3–C36 1.189, C29–O28 1.006, C36=O37 1.708, C29–C2 0.906 (artifact), 29–36 absent.

### 3.4 Arithmetic for the headline reaction value
```
E(product)   = -77.927427468749 Eh
E(H2O)       =  -5.070544444348 Eh
E(amidine)   = -39.765825711431 Eh
E(benzil)    = -43.148425871384 Eh
ΔE = (-77.927427468749 - 5.070544444348) - (-39.765825711431 - 43.148425871384)
   = -82.997971913097 - (-82.914251582815) = -0.083720330282 Eh
   = -0.083720330282 × 627.5094740621 = -52.54 kcal/mol
```

## 4. Output file paths

- Energy ledger: `outputs/research/energy_ledger_gas.json`
- Wiberg bond orders: `outputs/research/wbo_final.json`
- Connectivity audits: `outputs/research/connectivity_audit.json`, `outputs/research/cyclic_audit.json`, `outputs/research/cyc_bf3_audit.json`, `outputs/research/atom_remap.json`
- Structural interpretation: `outputs/research/structural_interpretation.json`
- Consolidated summary: `outputs/research/final_summary.json`
- Optimized structures: `outputs/xtb_structures/*.xyz`, `outputs/xtb_structures/opt_intermediates/*_opt.xyz`
- Raw job evidence: `outputs/execution_jobs/job_*/` (request.json, stdout.log with exact xTB command lines, xtbopt.xyz), `outputs/execution_results/*.json`
- Machine-readable results: `report/results.json`

## 5. Assumptions and limitations

1. **Semi-empirical level only.** GFN2-xTB; no DFT confirmation. Bond-cleavage behavior of the candidate intermediates could be level-dependent.
2. **Gas phase.** ALPB(toluene) was requested but not applied by the backend (verified from the executed command lines). Solvent and thermal corrections are absent; the profile is ΔE, not ΔG, and association steps would be entropically penalized in ΔG.
3. **Minima only, no transition states.** No TS search or IRC was completed in this run, so no local barriers or rate statements are made; the "highest region" statement refers to candidate-well energies on a common reference.
4. **Benzil C–C cleavage** in all relaxed candidates is a computed finding; whether it reflects real chemistry (e.g. C–C bond involvement under Lewis-acid activation) or an artifact of hand-built starting geometries at this level is not adjudicated here.
5. **BF₃ reference convention.** Assisted-branch relative energies embed BF₃ association; no separate binding-energy decomposition was computed.
6. **Additive controls (DMAP, BHT, sieves)** are supplied observations; their interpretation in this report is inference, and only the BF₃–OEt₂ adduct observation is a computed molecular fact.
7. **Failed attempts retained:** the first IP_prod ion-pair build had odd electron count (245 electrons, rejected by preflight — logged in `batch_7c5a9b2e78394faab6db4c58d6fabd52`); the initial connectivity-check scripts had index-frame bugs (4 failed jobs retained under `outputs/execution_jobs/`); the ALPB request silently not applied was caught by audit (INV5).

## 6. Resource use

19 xTB optimization jobs + 1 single point + 3 Wiberg analyses + 9 managed analysis programs; peak per-job usage ≤ 8 GB / 4 cores; total wall time dominated by the two 4-core optimization batches (~4 min each). All within the 48-core / 200 GB envelope.
