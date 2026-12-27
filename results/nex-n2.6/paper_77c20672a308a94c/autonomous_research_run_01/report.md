# Molecular explanation of backbone substitution effects on donor electronic behavior and aggregation tendency

**System.** PM6-derived alternating backbone: BDT-F (donor) – BDD (acceptor). We compare two matched, methyl-capped finite segments built from the residue definitions in `data/inputs/system.json`:

- **tetramer_A** = BDT-F–BDD–BDT-F–BDD (146 atoms, 104 heavy)
- **tetramer_B** = BDT-F–BDD–BDT-F–3T-CN (138 atoms, 97 heavy)

i.e. the terminal BDD is swapped for the dicyanated terthiophene (3T-CN, connected at position 5″); long alkyls are replaced by methyl and free backbone valences are capped with H. The terminal junction (3rd BDT-F → 4th unit) is the comparison site. The three constituent units (BDT-F, BDD, 3T-CN) and the two nearest-neighbour dimers (BDT-F+BDD, BDT-F+3T-CN) provide the unit-level reference.

**Methods.** RDKit ETKDGv3/MMFF94 conformers → GFN2-xTB 6.7.1 tight optimization (lowest-energy conformer per species). Electronics: ORCA 6.1.1 PBE0-D4/def2-SVP TightSCF single points on the xtb geometries (neutral singlet; cation doublet for ΔSCF IPs); frontier-orbital composition from residue-resolved Mulliken populations of the orca_2json MO coefficients and overlap matrix. Torsion: GFN2-xTB relaxed scans (15° grid) of the terminal junction. Aggregation: cofacial dimers built by opposing the backbone least-squares planes (180° rotation about the long axis, plane-normal translation dz = 2.9–4.0 Å, 1.7 Å lateral slip), each candidate **verified clash-free before use** (min inter-monomer heavy-atom distance ≥ 3.4 Å); rigid-monomer interaction energies E_int = E(dimer) − 2E(monomer), plus fully relaxed dimers.

---

## 1. Donor electronic behavior: unit level vs backbone level

**Isolated units (EV-01).** BDT-F: HOMO −5.610 eV. BDD: HOMO −5.791, LUMO −2.288 eV (gap 3.502 eV). 3T-CN: HOMO −5.842, LUMO −2.211 eV (gap 3.631 eV). Despite its CN groups, **3T-CN is the weaker acceptor of the two**: the carbonyl-bearing BDD has the deeper LUMO (−2.288 vs −2.211 eV).

**Nearest-neighbour dimers (EV-02).** In both pairings the HOMO is ~65 % on the BDT-F donor (64.5 % with BDD, 64.9 % with 3T-CN) and the LUMO is on the acceptor (77.7 % on BDD, 73.2 % on 3T-CN). Swapping BDD → 3T-CN raises the dimer LUMO by **+0.066 eV** and lowers the HOMO by 0.024 eV (gap 2.837 → 2.927 eV).

**Backbone level (EV-03, EV-04).** In the tetramers the substitution effect is strongly attenuated:

| quantity | tetramer_A (…-BDD) | tetramer_B (…-3T-CN) | Δ (B−A) |
|---|---|---|---|
| HOMO (eV) | −5.275 | −5.311 | **−0.036** |
| LUMO (eV) | −2.811 | −2.813 | **−0.002** |
| gap (eV) | 2.464 | 2.498 | +0.034 |
| vertical IP (eV, ΔSCF) | 5.897 | 5.937 | **+0.041** |

The HOMO stays on the BDT-F donors (53.1 % in A, 52.2 % in B); the terminal unit's HOMO share is essentially unchanged (BDD4 18.8 % vs T3CN4 18.3 %). The LUMO remains on the BDD units (the terminal unit holds 24.8 % in A vs 14.2 % in B; in B the LUMO shifts toward the internal BDD2). The ΔSCF IP increase (+0.041 eV) matches the HOMO stabilization (−0.036 eV): **the 3T-CN substitution makes hole removal slightly harder without materially moving the electron side.**

**Attribution.** The *unit-level* effect (T3CN raises the acceptor-pairing LUMO by 0.066 eV) belongs to the constituent pair; the *backbone-level* effect (LUMO change ≈ 0, HOMO −0.036 eV, IP +0.041 eV) is what survives incorporation, because the substituted unit is one of four and the frontier orbitals delocalize over the whole conjugated backbone.

## 2. Aggregation tendency

**Planarity (EV-05).** All junction dihedrals are within 4° of planar in both optimized tetramers (terminal junction: −178.4° in A, +179.6° in B); inter-unit bonds 1.421–1.424 Å; no backbone folding (terminal-unit ↔ unit-2 contacts ≈ 9.8 Å). The 3T-CN substitution does **not** disrupt the planar conjugated scaffold.

**Torsional stiffness (EV-05).** Relaxed terminal-junction scans: both prefer planarity (global minimum at 180°). The 90° barrier is 27.92 kJ/mol (A) vs 30.69 kJ/mol (B) — the CN unit stiffens the junction slightly (+2.8 kJ/mol), reinforcing coplanarity rather than twisting it.

**Stacking (EV-06, EV-07).** On the clash-free rigid grid both curves are smooth and parallel, E_int from ≈ −33 kJ/mol (dz 4.0 Å) to ≈ −180 kJ/mol (dz 2.9 Å). Absolute E_int(A) is deeper by 1.3–10.7 kJ/mol, but **per contact heavy atom the two curves coincide within 0.02 kJ/mol** (e.g. −0.803 vs −0.814 kJ/mol per heavy atom at dz 3.5 Å — B marginally deeper). Fully relaxed dimers converge to intact, closely contacting pairs (min inter-monomer heavy-atom distance 3.05/3.11 Å; zero heavy-atom pairs < 2.2 Å, i.e. no bond formation; monomers internally intact), with E_int = −500.6 (A) and −438.9 (B) kJ/mol — deep values reflecting GFN2-xTB's known overbinding of large-area contacts, not chemisorption.

**Attribution.** Aggregation propensity originates in the shared planar BDT-F backbone. The CN substitution neither strengthens nor weakens the π-contact intrinsically (per-atom curves coincide); the total binding difference tracks contact area (A has ~7 % more contact atoms). Hypothesis H5 (CN-specific stacking enhancement) is **rejected**.

## 3. One account connecting the two

The substitution acts almost entirely *electronically* and only marginally *structurally*. Electronically, 3T-CN slightly stabilizes the donor-side HOMO (IP +0.041 eV) while leaving the LUMO and the frontier composition unchanged — the donor units keep carrying the hole. Structurally, the backbone stays planar and its per-atom stacking interaction is unchanged; the slightly stiffer terminal junction even protects coplanarity. Hence the expected bulk consequence is a modestly lower HOMO (slightly deeper hole-transport level) with essentially preserved aggregation behavior — not a change in aggregation tendency.

## 4. What the model cannot separate

- Electronic vs steric/dispersion contributions to the stacking curves (GFN2-xTB gives one total energy).
- Absolute binding depth (xTB overbinds short-range π contacts; only the identical-protocol A-vs-B comparison is used).
- Bulk aggregation free energies, morphology, polymer entropy, solvent/temperature effects — out of scope by design.
- Basis-set dependence of the Mulliken shares (semiquantitative only).

## 5. Failed/superseded attempts (honesty record)

- The first stacking construction (long-axis alignment of rigid monomers, `code/build_stacks_v3.py`) produced severely overlapping dimers (min inter-monomer distances 0.2–1.2 Å); all 12 of its single-point energies were physically meaningless and were **discarded** (INV-10). The conclusions above rely only on the verified plane-fit construction (`code/build_stacks_v4.py`, INV-08/09).

## 6. Artifacts

Consolidated machine-readable results: `outputs/execution_jobs/job_2d322a0f747644e2a00fa658ec068fc2/outputs/final_analysis.json`
Tables: `outputs/execution_jobs/job_2d322a0f747644e2a00fa658ec068fc2/outputs/tables/{frontier_orbitals,frontier_composition,stacking_curves,torsion_scans}.csv`
Stack curves (local mirror): `outputs/stack_curves_v4.json`; job-id maps: `code/stack_jobs_v4.json`, `code/xtb_jobs_map.json`, `code/final_analysis_inputs.json`.
Full inventory and settings: `report/results.json` → `reproducibility`.
