# What holds the short Ir–Ir contact together? A computational account of the Ir2(Hap)4 dimer

## Direct answer

For the complete neutral singlet Ir2(Hap)4 model (C24H20Ir2N4O4, 54 atoms, gas phase) the short Ir–Ir contact is a **genuine direct metal–metal bond**, not a packing or bridging artifact:

- The lowest computed conformer consists of two **parallel square-planar IrN2O2 units** (each Ir chelated by two iminoquinone-type Hap ligands through the quinonoid O and the imine N–H; O trans O, N trans N) **staggered at 90° about an Ir–Ir axis of 2.4838 Å**. Harmonic frequencies give **0 imaginary modes** — a true minimum.
- A **QTAIM bond critical point sits exactly on the Ir–Ir line** (at the midpoint of the contact): ρ = **0.1024 au**, ∇²ρ = **+0.109 au**, Hessian eigenvalues (−0.092, −0.092, +0.293) — the classic signature of a polar metal–metal bond.
- The **Mayer Ir–Ir bond order is 0.93** and the occupied orbitals give a **net +0.41 Ir–Ir overlap population**. Each Ir carries **~7.14 5d electrons** and a **+0.54 Mulliken charge** — two d⁷ Ir(II)-like centers whose frontier orbitals are strongly mixed with iminosemiquinonate-type ligand π orbitals (HOMO: 69% ligand C; LUMO/LUMO+1: 15–25% on each Ir). Both metals *and* the ligands participate; no single "bond orbital" carries the interaction alone.
- A **finite twist test** shows the account is constrained by the relative arrangement of the coordination units: rotating one unit from staggered (90°) through a constrained 45.7° to eclipsed (0°) **lengthens Ir–Ir from 2.4838 to 2.5259 to 2.6253 Å**, **weakens the Mayer bond order from 0.931 to 0.877 to 0.753**, and **raises the energy by 2.14 and 9.05 kcal/mol**. Both endpoints are frequency-verified minima, so this is a real conformational dependence: eclipsing the donor sets both weakens the Ir–Ir overlap and stacks donor atoms directly on top of each other.
- Compared with experiment (Ir–Ir = **2.5584(4) Å**, diamagnetic), the truncated Hap model **brackets the observed distance** (2.484–2.625 Å across conformers) and its closed-shell singlet minimum with 1.8–2.6 eV gaps is consistent with diamagnetism. The model supports the *qualitative* inference of a direct Ir–Ir bonding contribution to the observed short contact; it cannot give a quantitative bond-order assignment for the real Egan dimer.

## Model, software and methods

| Step | Software | Key settings |
|---|---|---|
| Model construction | Python/numpy 2.4.6 (managed job, `code/build_hap_dimer.py`) | quinone-imine ligands, square-planar IrN2O2, Ir–Ir 2.60 Å, twist φ = 0/45/90° |
| Pre-optimization | xTB 6.7.1 | GFN2, `--opt tight`, neutral singlet |
| Geometry optimization | ORCA 6.1.1 | `! PBE0 D4 def2-TZVP Opt TightSCF RIJCOSX defgrid3` (def2-ECP, 60 core e⁻, on Ir); 24 cores |
| Frequencies + thermochemistry | ORCA 6.1.1 | `! PBE0 D4 def2-TZVP Freq TightSCF RIJCOSX defgrid3`; 298.15 K, 1 atm ideal-gas standard state |
| Wavefunction export | `orca_2json` | MOCoefficients + Basisset + S-matrix |
| Electronic analysis | Python/numpy (managed job, `code/analyze_wavefunction.py`) | Mulliken/Löwdin charges, Mayer bond orders, per-MO compositions, per-MO Ir–Ir overlap populations |
| QTAIM | ORCA SP → wfx export → critic2 | PBE0/def2-TZVP scf density; critic2 CP search (native interpolation, default seeds) |

Temperature for all thermochemical quantities: **298.15 K**, 1 atm ideal-gas molecular standard state. Charge 0, multiplicity 1 (singlet) throughout, as required for the supplied model.

## Result 1 — A supported stable structure

The staggered optimization (from the φ=90 start, xTB-preoptimized) converged to **Ir–Ir = 2.4838 Å** with Ir–O = 1.994 Å, Ir–N = 1.921 Å, C–O = 1.307 Å, C–N = 1.353 Å, interplanar angle 3.3°. The numerical Hessian gives **0 imaginary frequencies** (lowest mode 9.7 cm⁻¹, a soft torsion), and the thermochemistry at 298.15 K is ZPE 0.4071 Eh, H = −1653.908412 Eh, G = −1653.992302 Eh. The eclipsed start converged separately to a second true minimum (0 imaginary modes) at φ = 0.0°, Ir–Ir = 2.6253 Å. Structure files: `outputs/structures/dft_opt_phi090.xyz`, `outputs/structures/dft_opt_phi000.xyz`; frequency jobs `outputs/execution_jobs/job_63b15aa45bb14a7ba62c307c39bfa851/` and `outputs/execution_jobs/job_03dab237b1f94bb986f0e04a485f3b28/`.

## Result 2 — The net metal–metal bonding account

The bonding is **net and distributed**, not one orbital:

- **Occupied contributions (support):** the net occupied Ir–Ir overlap population is **+0.41**; the largest single-MO contributions are small (+0.05, MOs 117/118 at ~20% Ir d each; HOMO +0.044) and are partly opposed by occupied antibonding orbitals (−0.02 to −0.04, MOs 119–127) — the balance is net bonding.
- **Unoccupied contributions (oppose if populated):** the near-frontier virtual space holds the strongly bonding/antibonding Ir–Ir σ/σ* pair (MOs 140/141, overlap populations +0.54/−0.51) and the LUMO/LUMO+1 (Ir d + ligand, −0.08 each). These are empty in the singlet ground state, which is what keeps the net bond.
- **Both metals and ligands participate:** every frontier orbital mixes Ir 5d (both centers, 15–37%) with ligand π (C 16–89%, N 3–26%, O 5–15%); ligand C–O/C–N bond orders (1.25–1.39) sit between single and double bonds, i.e. iminosemiquinonate-like delocalization rather than localized neutral quinone-imine.
- **Spatial evidence:** the QTAIM BCP on the Ir–Ir line (ρ = 0.1024 au) with positive Laplacian confirms shared (if polar/metallic-character) density between the metals.

Analysis outputs: `outputs/analysis/wf_analysis_phi090.json`, `wf_mo_table_phi090.csv`, `wf_bo_table_phi090.csv`; QTAIM: `outputs/analysis/qtaim/critic2_result_phi090.json`.

## Result 3 — Finite orientation test

The twist coordinate is the O_A1–Ir1–Ir2–O_A2 dihedral (0-based atoms 2,0,1,28). Three arrangements were optimized at the same level:

| Arrangement | Twist | Ir–Ir (Å) | E (Eh) | ΔE (kcal/mol) | BO(Ir–Ir) | Net occ. Ir–Ir pop. | Frequency check |
|---|---|---|---|---|---|---|---|
| Staggered (unconstrained) | 90.0° | 2.4838 | −1654.344664 | 0.00 | 0.931 | +0.405 | 0 imaginary → minimum |
| Twisted (constrained) | 45.7° | 2.5259 | −1654.341250 | +2.14 | 0.877 | +0.437 | constrained stationary point |
| Eclipsed (unconstrained) | 0.0° | 2.6253 | −1654.330251 | +9.05 | 0.753 | +0.293 | 0 imaginary → minimum |

The trend is monotonic in geometry, energy and bond order. Both endpoints are verified minima, so the constrained midpoint is not load-bearing for the conclusion; it is reported as a constrained stationary point only. Files: `outputs/structures/dft_copt_phi045.xyz`, `outputs/analysis/dft_copt_phi045_geometry_summary.json`, and the per-structure electronic analyses listed above.

## Result 4 — Relation to the experimental short contact

The experimental Egan dimer (Ir–Ir = 2.5584(4) Å, diamagnetic) sits **between** the two computed minima. The model therefore supports the qualitative inference that the observed unsupported short contact is a **direct Ir–Ir bonding interaction in a closed-shell singlet dimer**, with the staggered stacking of the coordination units as the bonding arrangement. Quantitative transfer is limited: Hap omits the straps and tert-butyl groups (less steric pressure → the calculated bond is 0.075 Å shorter than observed), the calculation is gas-phase, scalar relativity is carried by the ECP, the QTAIM density is valence-only, and no spin-state ordering or SOC was computed (all out of scope). The diamagnetism is consistent with the closed-shell singlet minimum found here.

## Limitations

- Truncated ligand (no straps/tBu) → systematically short Ir–Ir; gas phase only.
- ECP (def2-ECP) carries scalar relativity; the QTAIM density is valence-only because the all-electron ZORA route failed (ZORA-def2-TZVP unavailable for Ir in this ORCA installation — attempts recorded in `report/results.json` → `failure_report`).
- Mayer/Mulliken indicators are basis- and method-dependent; the account rests on their concordance with the density topology.
- Finite search: three twist values, two unconstrained endpoints; the staggered conformer is the lowest *found*, not a proven global minimum; other coordination isomers were not enumerated.
- Single-reference RKS; no SOC; no other spin states (out of scope).

## File inventory

- Structures: `outputs/structures/hap_dimer_phi0*.xyz` (built), `xtb_opt_phi*.xyz` (preopt), `dft_opt_phi090.xyz` / `dft_opt_phi000.xyz` (minima), `dft_copt_phi045.xyz` (constrained), `build_summary.json` (validation).
- Analyses: `outputs/analysis/xtb_geometry_summary.{json,csv}`, `dft_phi090_geometry_summary.{json,csv}`, `geom_summary_phi000_set.{json,csv}`, `dft_copt_phi045_geometry_summary.{json,csv}`, `wf_analysis_phi{090,000}.json`, `wf_analysis_copt_phi045.json`, `wf_mo_table_*.csv`, `wf_bo_table_*.csv`, `qtaim/critic2_result_phi090.json`.
- Code: `code/build_hap_dimer.py`, `code/prepare_twist.py`, `code/geometry_summary.py`, `code/analyze_wavefunction.py`, `code/orca/*.inp`, `code/xtb/*.inp`.
- Native job records (inputs, outputs, logs, Hessians, GBWs): `outputs/execution_jobs/<job_id>/` — optimization jobs `job_2177fbd6…` (φ=90), `job_ef6072d9…` (φ=0), `job_c55f2227…` (φ=45 constrained); frequency jobs `job_63b15aa4…` (φ=90), `job_03dab237…` (φ=0).

The structured record with all quantities, provenance and checksums is in `report/results.json`.
