# Short Ir–Ir contact in Ir₂(Hap)₄: structure, bonding, and orientation gating

**Paper:** `paper_e31cc7bc7b21b610` · **Model:** neutral singlet Ir₂(Hap)₄ (C24H20Ir2N4O4, 54 atoms), gas phase · **Main method:** ORCA 6.1.1 r2SCAN-3c (TightSCF), GFN2-xTB screening · **Electronic state policy:** charge 0 / multiplicity 1 declared explicitly for every calculation (strict policy; no automatic spin substitution).

## Direct answer

The short Ir–Ir contact is not a classical shared-electric-pair single bond. It is a **weak, net metal–metal bonding interaction whose strength is gated by the relative twist of the two square-planar Ir(N^O)₂ coordination units**, superimposed on a strongly repulsive, closed-shell-type density. The computed stable structure is the **staggered (twisted) co-facial dimer, φ(O3–Ir1–Ir2–O27) = −90.0°, with d(Ir–Ir) = 2.4998 Å** — a validated minimum (0 imaginary frequencies) — which is **10.4 kcal/mol below the eclipsed arrangement** (φ = 0°, d = 2.6552 Å). The eclipsed form is *not* a conformer minimum: it is a **second-order saddle** (two imaginary modes, −40.1 and −29.4 cm⁻¹, the degenerate counter-rotation of the two stools).

Three independent, orientation-resolved measures show why the twist wins:

1. **Channel-resolved Ir–Ir overlap populations** (SCF density reconstructed from the wavefunction): the σ(dz²) contribution is nearly orientation-blind (0.066 → 0.050), the d-π manifold is strongly bonding only at the twist (0.116 → 0.007), and the d-δ channel changes sign from weakly bonding (+0.024) to net antibonding (−0.015) upon eclipsing. Total Ir–Ir overlap population: 0.159 (staggered) vs 0.058 (eclipsed).
2. **ETS-NOCV energy decomposition** (neutral doublet Ir(Hap)₂ fragments): orbital stabilization −174.8 → −113.7 kcal/mol and the leading full-pair NOCV (|λ| = 1.00 e) −64.4 → −43.0 kcal/mol, while Pauli repulsion *decreases* (+311.9 → +216.1) with distance; net interaction energy −49.7 (staggered) vs −41.9 (eclipsed) kcal/mol. Eclipsing relieves Pauli strain but destroys more orbital bonding than it saves — the short contact at 90° twist is the energetic optimum.
3. **QTAIM**: a bond critical point exists on the Ir–Ir axis at *both* geometries, with low density and **positive Laplacian** (ρ = 0.0947 a.u., ∇²ρ = +0.1255 at staggered; ρ = 0.0723, ∇²ρ = +0.0772 at eclipsed) and (−1) signature — the closed-shell/dative density type, not a covalent shared pair.

A scalar bond order alone is explicitly *insufficient*: the eclipsed saddle has the **higher** Mayer bond order (1.266 vs 1.128) while being longer and weaker in every energetic/topological measure.

Both metals and the ligand spheres participate. The staggered frontier orbitals are **fragment-polarized** (HOMO pair split 69/31, LUMO pair 90/10 top/bottom in Mulliken fragment populations), whereas the eclipsed frontier set is delocalized g/u-like (50/50) and nearly degenerate (gap 0.30 eV vs 1.39 eV). The inter-unit Löwdin bond order (which counts the ligand-arm interpenetration channel) falls 2.66 → 1.90. Each Ir is held in a rigid square-plane of two anionic iminoxolato O and two neutral pyridyl N donors (r2SCAN-3c Ir–O 2.023 Å, Ir–N 1.952 Å; planes parallel to <0.01°; the two N₂O₂ squares stacked face-to-face), so the dz²/πδ manifold presented to the other metal is set by the ligand environment, and the peripheral aryl C–H arms control how closely the stools may approach at each twist.

**Relation to experiment.** The reported Egan observations — Ir–Ir = 2.5584(4) Å, diamagnetic — are reproduced in kind and in near-value: the computed staggered minimum is *shorter* than experiment by 0.059 Å (composite-DFT and truncated-parent-ligand offset, no crystal packing), and the singlet is a robust closed shell (RKS wavefunction stable, lowest augmented-Hessian eigenvalue +0.029 Eh; weak static correlation, N_FOD = 2.25 electrons; 1.39 eV frontier gap), consistent with diamagnetism. Model caveats: gas phase, parent Hap instead of the strap-bridged ligands, singlet-only scope, no SOC.

## Action sequence (what was run, in order)

1. **Initial design / structure build** — 54-atom stacked guesses (φ = 0…180°, aryl propeller variants) rebuilt from the immutable `data/Hap_core_identity.json` (`code/build_initial_hap.py`, managed build job).
2. **xTB screening** — GFN2-xTB tight optimizations of 10 guesses via the managed `optimize_geometry` batch action; metrics extracted (`outputs/execution_jobs/job_5328be97ceaf4f7ebd15bb4e000f27fc/outputs/xtb_opt_compare.json`). Staggered ≈ 2.51 Å preferred over eclipsed ≈ 2.62 Å; used as DFT starts only.
3. **DFT stationary points** — full r2SCAN-3c/TightSCF optimizations of φ = 90 and 0 forms; single-point energies reproduced to <10⁻⁷ Eh by independent managed density calculations.
4. **Stationary-point validation** — harmonic frequencies: staggered 0 imaginary (minimum); eclipsed 2 imaginary (saddle, counter-rotation). Thermochemistry at 298.15 K/1 atm: ΔG = −11.0 kcal/mol for staggered.
5. **First bonding probes** — Mayer bond orders (`calculate_bond_orders`/orca): Ir–Ir 1.128 (stag) / 1.266 (ecl) — the *inversion* versus expectation was the first evidence against the scalar-bond-order story. QTAIM (`analyze_electron_density_topology`/critic2 on WFN exports, native interpolation): bond path at both geometries, ρ ≈ 0.07–0.095 a.u., positive Laplacian → closed-shell character. SCF stability + FOD (separate decks; finite-T is incompatible with STABPerform): stable RKS, N_FOD = 2.25, FOD gap 1.392 eV.
6. **Finite orientation test** — Rodrigues construction of rotated starts (`code/rotate_scan_starts.py`), constrained optimizations fixing D(O3–Ir1–Ir2–O27) at ±45°, ±67.5°, +22.5° (ORCA-6 syntax `{ D 2 0 1 26 <val> C }`), plus a relaxed scan deck (7 points; 3 converged before early stop by decision, energies within 0.3 kcal of the constrained curve). Profile (kcal/mol above staggered minimum): **67.5°: 0.89 · 45°: 3.26 · 22.5°: 6.22 · 0°(saddle): 10.41**, mirror-symmetric to <0.02; d(Ir–Ir) expands monotonically 2.514 → 2.540 → 2.599 → 2.655 Å toward eclipsing (one mirror start at −22.5° failed initial-constraint imposition, exit 115; not repeated).
7. **Quantitative bonding decomposition** — (a) fragment-tagged r2SCAN-3c SP runs (per-MO Mulliken fragment populations + Löwdin fragment bond orders) at both geometries; (b) `orca_2json` exports (MOs, S, basis) analyzed by a managed analysis program (`code/mo_bond_analysis.py`, runtime `core`) yielding σ/π/δ overlap populations and Löwdin natural bonding/antibonding occupations per d-shell channel; (c) ETS-NOCV (`%EDA` with inline fragment tags, neutral doublet fragments, FRAG2_SF spin-flip). The first *parallel* EDA runs died inside `orca_eda_mpi` (fragment SCFs fine; decomposition abort writing `*.REL.SHARKINP.tmp` — MPI race); both decompositions were rerun serially (`%pal nprocs 1`) and completed, and serial totals reproduce E(dimer) − 2·E(fragment) exactly.
8. **Consolidation** — managed program extracting all geometry metrics and parsing the ETS-NOCV/NOCV tables (`code/consolidate_results.py` → `outputs/consolidated/`), followed by `report/results.json` + this report.

## Methods and parameters (as executed)

| Item | Setting |
|---|---|
| Screening | GFN2-xTB, `optimization_level: tight`, managed action batch |
| All DFT | ORCA 6.1.1, `! r2SCAN-3c` + TightSCF, `SlowConv` where needed; %pal 8–16, %maxcore 1200–2800 MB (EDA: nprocs 1) |
| States | neutral, singlet (charge 0, mult 1); fragments charge 0, mult 2 with FRAG2_SF (spin-flip) |
| Freq | r2SCAN-3c Freq, RRho/harmonic, 298.15 K, 1 atm |
| Stability | `%scf STABPerform true STABRestartUHFifUnstable false end` (own deck) |
| FOD | `! r2SCAN-3c FOD TightSCF` (own deck) |
| Bond orders | `calculate_bond_orders` (Mayer), and Löwdin fragment BO from `%output Print[P_FragPopMO_M]/[P_FragBondOrder_M]` + inline `(1)/(2)` tags |
| QTAIM | `export_electron_density_grid` (wfn) → `analyze_electron_density_topology` (critic2): `system_type=molecule, interpolation=native, gradient_tolerance=1e-5, seed_strategy=default, report_detail=long, critical_point_types=[bond]` |
| EDA | `! r2SCAN-3c EDA TightSCF`, `%EDA FRAG1/FRAG2 "r2SCAN-3c", *_C 0, *_M 2, FRAG2_SF TRUE END` |
| MO program | numpy; D = 2·C_occ·C_occᵀ; OP = 2 Σ D_AB S_BA per σ/π/δ block; Löwdin-pair natural occupations |

## Key numbers (machine-readable: `outputs/consolidated/structure_metrics.json`, `outputs/consolidated/eda_summary.json`, `outputs/mo_bond_summary.json`, `outputs/torsion_points.json`)

- E(r2SCAN-3c): staggered **−1655.229509191** Eh, eclipsed **−1655.212912512** Eh (Δ = −10.41 kcal/mol; ΔG = −11.03).
- d(Ir–Ir): 2.4998 / 2.6552 Å; Ir–O 2.023/2.037, Ir–N 1.952/1.948 Å; N₂O₂ plane–plane angle ≤ 0.01° at both.
- Mayer Ir–Ir: 1.1285 (stag) / 1.2664 (ecl). Löwdin inter-fragment BO: 2.6622 / 1.8974.
- Total Ir–Ir OP: 0.1593 / 0.0583; d-only σ/π/δ: stag (+0.0659, +0.1158, +0.0240), ecl (+0.0495, +0.0067, −0.0147).
- Natural bond−antibond occupations of the Löwdin-transformed Ir–Ir d-channel subspaces (bonding minus antibonding electrons): σ(dz²) +0.35 (stag) / +0.30 (ecl); π(xz,yz) −0.54 / +0.26; δ(xy,x²−y²) −0.73 / −1.09 — the δ channel moves deeper into antibonding-dominated occupation upon eclipsing (full table: `outputs/mo_bond_summary.json`).
- QTAIM BCP (midpoint): stag ρ = 0.09472 a.u., ∇²ρ = +0.12553; ecl ρ = 0.07233, ∇²ρ = +0.07717.
- ETS (kcal/mol): stag — bond −49.69 = Pauli +311.93 + elst −66.70 + orb −174.76 + ΔE⁰(XC) −114.37 + disp −6.71 (+gCP +0.94); ecl — bond −41.90 = +216.13 − 46.08 − 113.74 − 90.71 − 8.00 (+0.52). Leading NOCV pair (α+β, |λ|=1.0): −64.4 (stag) vs −43.0 (ecl) kcal/mol.
- Diagnostics: stability eigenvalues +0.0290/+0.0314 Eh; N_FOD 2.2548 e; KS gaps 1.388 (stag) / 0.297 (eV).
- Torsion profile ΔE/φ: 0.89/67.5 · 3.26/45 · 6.22/22.5 · 10.41/0 · 0/90 (kcal/mol, ±-mirror consistent; relaxed scan agrees ≤0.3).

## Files

- Structures: staggered minimum `outputs/execution_jobs/job_c8c1e6803bcb4205b258a91ef66c433e/opt_r2scan3c_phi90.xyz`; eclipsed saddle `outputs/execution_jobs/job_19b801807aa94d59b13b63dad4f1af34/opt_r2scan3c_phi0.xyz`; constrained frames `.../job_*/con_*_trj.xyz`; scan points `.../job_2df8a747493240598e713bf67911dd7e/scan_tors2.00{1,2,3}.xyz`.
- Logs: optimizations/frequencies/stability/FOD/fragpop/EDA under `outputs/execution_jobs/<job_id>/stdout.log` (job ids in `report/results.json` → `artifacts`).
- Wavefunctions: `outputs/execution_jobs/job_fc3cb9175f8c4cfabd8a38c34d546243/job.json` (stag), `job_c1a466fe41db4708806bf1654ec0e8e4/job.json` (ecl); NOCV GBWs `job_a1a26de4294b42aba1414449f434ff24/eda_stag_s1.nocv.gbw`, `job_30240203b7aa4a97b8b7cc071c93e36a/eda_ecl_s1.nocv.gbw`.
- Code: `code/build_initial_hap.py`, `extract_xtb_opts.py`, `rotate_scan_starts.py`, `gen_sp_decks.py`, `gen_eda_decks.py`, `mo_bond_analysis.py`, `consolidate_results.py`; ORCA decks `code/orca/*.inp|conf`.
- Full bookkeeping (objects, methods, hypotheses, decisions, 22 calculation records, 30 quantities, 6 claims, 63 artifacts): `report/results.json`.

## Limitations

Gas-phase truncated model (parent Hap, no straps/crystal); singlet-only (no spin-ordering, no SOC); composite minimal-basis method (gCP handles BSSE approximately); finite torsion sampling with one missing mirror point (−22.5°); single EDA fragment-state convention with ORCA's large-NOCV-eigenvalue warning (dative metal–metal typical); Mulliken/Löwdin quantities are partition- and basis-sensitive (only same-protocol stag-vs-ecl contrasts used); NOCV/EDA not separated into pure steric vs electronic components; the relaxed scan was stopped early by decision; all conclusions are for stationary points found, not a claim of the global minimum.
