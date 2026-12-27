# Ground-state electronic and bonding model of complex4 (neutral C87H72Cl2N2NiO)

## Direct answer

For the supplied neutral nickel complex (165 atoms, full identity and adjacency retained, including both axial chlorides), the computational evidence supports the following model:

1. **Electronic state.** The two lowest electronic states are a **closed-shell singlet (S=0)** and a **metal-centered triplet (S=1)** that are **quasi-degenerate**. Adiabatic gaps (triplet − lowest singlet, both at their own B3LYP-D4/def2-SVP optimized geometries):
   - B3LYP-D4: **−6.2 kcal/mol** (triplet lower)
   - TPSSh: −4.3 kcal/mol (triplet lower)
   - PBE0: −10.6 kcal/mol (triplet lower)
   - BP86: **+3.3 kcal/mol** (singlet lower)
   - GFN2-xTB: **+15.4 kcal/mol** (singlet lower)

   Because the sign of the gap flips between hybrid and pure-GGA functionals, **a definitive ground-state assignment (S=0 vs S=1) is not supported** by the available evidence; the best-supported statement is a near-degenerate singlet/triplet pair, with the **triplet favored by 3 of 4 DFT functionals** and by the clean single-reference character of its solution. A **quintet is excluded** (≥34 kcal/mol above the lowest states at GFN2 level). No broken-symmetry open-shell singlet below the triplet was found (GUESSMIX UKS singlets either collapse to the closed shell or lie ≥9 kcal/mol above the triplet).

2. **Triplet character (where it is lowest).** The triplet is a nearly pure, metal-centered S=1 state: `<S²>` = 2.012 (ideal 2.000), Mulliken spin population on Ni = **1.64 e** (~82% of the two unpaired electrons), distributed over Ni 3d orbitals (dxz 0.64, dxy 0.30, dx2y2 0.22, dz2 0.18, dyz 0.19); axial chlorides carry only 0.03–0.10 e each and nitrogens ≤0.07 e. This is a **d8 ligand-field triplet, not a ligand radical**.

3. **Bonding.**
   - *Axial chlorides:* both Ni–Cl contacts are genuine **covalent bonds** — Mayer bond orders **0.25–0.78** at distances **2.25–2.49 Å** in every converged model (not pure electrostatic contacts). The two chlorides are inequivalent because the macrocycle is non-planar (axial heights ±1.1–1.9 Å).
   - *Equatorial macrocycle:* strongly covalent and asymmetric. The **Ni–C49 bond is the strongest metal–ligand bond** (Mayer bond order **0.88–1.16**, 1.90–1.98 Å) — the carbene-like sector of the carbaporphyrinoid; one Ni–N is strong (0.53–0.72, 1.83–1.96 Å), the second Ni–N is weakened (0.14–0.40, 2.15–2.50 Å), and Ni–C59 is a long, weak contact (<0.1, 2.84–2.88 Å) in the optimized basin. The meso carbonyl C91=O75 has bond order 1.62–1.63 (normal C=O), and macrocycle C–C orders of 1.3–1.6 indicate aromatic delocalization.

4. **Formal valence and oxidation state.** A **self-consistent formal account is Ni(II) (d8) + 2 Cl− + macrocycle(2−)** = neutral molecule; a Kekulé assignment of the macrocycle satisfying all C/N/O valences with all Ni contacts single was found (33 double bonds) and used to build the 3D model. The calculated electronic structure is **consistent with this formal d8 count but shows strong covalency**: Ni 3d population 8.28–8.66 e (vs formal 8), Mulliken/Loewdin Ni charges **−0.10 to +0.47** (vs formal +2), Mayer bonded valence 3.1–4.1. **The physical oxidation state is therefore covalently screened: formal Ni(II) is the defensible assignment; Ni(I) or Ni(III) descriptions are not supported** (d-count far from 9 or 7, spin is metal-centered and d8-like). Fractional orbital populations (e.g., Ni 3d ≈ 8.3–8.7, Cl charges between −0.43 and +0.28) must not be read as fractional oxidation states — they measure covalent electron sharing, not the integer formal bookkeeping.

## Action sequence, software, methods, and parameters

| Stage | Tool / software | Method / settings | Purpose |
|---|---|---|---|
| Structure build | RDKit (ETKDG) + custom distance-geometry | ETKDGv3, random coords, seed 42; then constraint-relaxed planar macrocycle core (L-BFGS on bond/1-3/donor-radius restraints) | build 3D model from adjacency |
| Kekulé assignment | in-house backtracking search | C valence 3–4, N 3, O 2; C91=O75 fixed double | formal valence structure for model building |
| Pre-relaxation | xtb 6.7.1 | `--gfnff --opt normal` | clash relief of the template |
| Spin-state screening | xtb 6.7.1 | `--gfn 2 --chrg 0 --uhf 0/2/4 --opt tight` (24–40 cores) | S=0/1/2 minima |
| DFT optimizations | ORCA 6.1.1 | B3LYP-D4/def2-SVP, tightscf tightopt, RIJCOSX def2/J, charge 0, mult 1 and 3, nprocs 24, maxcore 4000 | singlet and triplet geometries |
| Cross-geometry state SPs | ORCA 6.1.1 | B3LYP-D4/def2-SVP and def2-TZVP; RKS mult 1, UKS mult 1 (GUESSMIX), UKS mult 3 | state energies at consistent geometries; broken-symmetry test |
| Functional scan | ORCA 6.1.1 | TPSSh, BP86, PBE0 (D4, def2-SVP), mult 1 and 3 at both optimized geometries | bound the S–T gap |
| Final analysis | ORCA 6.1.1 | B3LYP-D4/**def2-TZVP** single point at the singlet-optimized geometry with Mulliken, Loewdin and Mayer printing | charges, d populations, bond orders |

All quantum calculations used an explicitly declared charge (0) and multiplicity (1, 3, or 5) — electronic-state strict mode. Temperature: 0 K (electronic energies only); no solvation; isolated molecule.

## Key intermediate results

**Structure construction (critical step).** A naive ETKDG embedding + xtb relaxation collapsed to a topology-trapped "minimum" 232 kcal/mol above the final structure (Ni had migrated out of the macrocycle cavity; Ni–N reached 2.7–3.6 Å). Rebuilding with a constraint-relaxed macrocycle core (donor radii 1.90–1.95 Å, aromatic bond lengths) gave a chemically sensible GFN2 minimum:

- GFN2-xTB minima: S=0 **−247.2212** Eh, S=1 **−247.1966** Eh, S=2 **−247.1424** Eh (all converged, gnorm < 2×10⁻⁴).
- Ni environment (GFN2 S=0): Ni–Cl 2.04/2.30 Å, Ni–N 1.80/2.16 Å, Ni–C49 1.95 Å, Ni–C59 2.64 Å, Ni 0.39 Å out of the equatorial-donor plane.

**DFT (B3LYP-D4/def2-SVP) optimized states:**

| quantity | singlet (S=0) | triplet (S=1) |
|---|---|---|
| E (Eh) | −5967.375015 | **−5967.385688** |
| Ni–Cl (Å) | 2.247 / 2.270 | 2.491 / 2.270 |
| Ni–N7 / N9 (Å) | 2.499 / 1.831 | 2.149 / 1.959 |
| Ni–C49 / C59 (Å) | 1.895 / 2.876 | 1.980 / 2.835 |
| Ni out-of-plane (Å) | 0.571 | 0.423 |

**State energy matrix (Eh, B3LYP-D4):** at the singlet geometry — RKS −5967.375015, BS-UKS −5967.375739, triplet −5967.357909; at the triplet geometry — RKS −5967.351120, BS-UKS −5967.371196 (<S²>=0.915), triplet −5967.385688. Single points at the xtb geometry (def2-TZVP): RKS −5971.640426, triplet −5971.616152.

**Final def2-TZVP analysis (singlet geometry):** E = −5971.651653 Eh; HOMO −5.364 eV, LUMO −3.126 eV (gap 2.24 eV — a normal closed-shell gap); Mulliken Ni −0.102; Ni–Cl Mayer 0.568/0.700, Ni–N 0.136/0.723, Ni–C49 1.158; C91=O75 1.62. Triplet-optimized: Mulliken Ni +0.469 (Loewdin +0.175), Ni 3d population 8.28, Ni spin 1.64, <S²>=2.012; Mayer Ni–Cl 0.32/0.73, Ni–N 0.37/0.53, Ni–C49 0.88.

**Arithmetic for the headline gaps** (1 Eh = 627.509 kcal/mol):
- B3LYP-D4 adiabatic: (−5967.385688 − (−5967.375739)) × 627.509 = **−6.2 kcal/mol** (triplet lower, BS singlet as the singlet reference).
- GFN2: (−247.196612 − (−247.221183)) × 627.509 = **+15.4 kcal/mol** (singlet lower).
- GFN2 quintet: (−247.142363 − (−247.221183)) × 627.509 = **+49.5 kcal/mol**.

## Report and artifacts

- `report/results.json` — structured results (objects, methods, hypotheses, decisions, calculation records, quantities, claims, artifacts, conclusion, resources, limitations, failure report)
- `outputs/final/energy_summary.json` — consolidated energies, geometries, bond orders, populations
- `outputs/final/complex4_2d.mol` — 2D structure with Kekulé bond orders
- `outputs/final/kekule_assignment.json` — formal valence assignment (33 double bonds)
- `outputs/final/complex4_gfn2_optB_{s0,s1,s2}.xyz` — GFN2 optimized S=0/1/2 geometries
- `outputs/final/complex4_b3lyp_opt2_{singlet,triplet}.xyz` — B3LYP-D4/def2-SVP optimized geometries
- `outputs/final/orca_opt2_singlet.out`, `outputs/final/orca_opt2_triplet.out` — full ORCA optimization logs (native evidence)
- `outputs/final/orca_final_sp_singlet_tzvp.out` — ORCA def2-TZVP single point with Mulliken/Loewdin/Mayer analysis
- Raw managed-job outputs remain under `outputs/execution_jobs/job_*/` (job IDs are recorded in `report/results.json`)

## Limitations and unresolved questions

1. **Spin-state ordering is method-dependent.** The adiabatic S–T gap spans −10.6 to +3.3 kcal/mol across B3LYP-D4/TPSSh/PBE0/BP86 (plus +15.4 at GFN2). Spin-state energetics of 3d metals are known to be functional-sensitive; a definitive assignment would require multireference treatment (CASSCF/NEVPT2 on a Ni-3d + frontier-macrocycle active space), which was not feasible here.
2. **Single PES basin.** Only the basin reached from the template-based GFN2 geometry was optimized per spin state; the optimized models are distorted (Ni 0.42–0.57 Å out of the equatorial plane, Ni–C59 at 2.84–2.88 Å). A more symmetric planar N2C2 + 2 Cl minimum may exist elsewhere. No frequency calculations were run, so "converged stationary point" (gradient criteria) is the strongest structural claim.
3. **Population schemes.** Mulliken/Loewdin/Mayer analyses are partition-dependent; Bader/QTAIM analysis of the TZVP density was not run and could refine the oxidation-state discussion.
4. **Scope boundary.** Thermal (ZPE, entropy), solvation, spectroscopy and water-reactivity pathways are outside the task scope and were not computed. All energies are 0 K gas-phase electronic energies of the isolated neutral molecule.
5. Withdrawn/failed exploratory steps (recorded honestly in `results.json` `failure_report`): the first ETKDG-based geometry (SCC non-convergence, axial-Cl clashes); the first collapsed optimization basin; two ORCA jobs cancelled by a server host restart (both completed afterwards by continuation/resubmission).
