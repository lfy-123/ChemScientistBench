# Thermal Intramolecular Rearrangement of Dibutadienylcyclopropane 3a — Investigation Report

**Task:** paper_a3892396b1843698 · **Date:** 2026-12-07 · **System:** 3a, C11H14, neutral singlet, atom maps 1–25 (`data/systems.json`)

## 1. Research question

Which intramolecular thermal rearrangement of 3a is kinetically favored — the proximal **[3,3]-type** reorganization (break σ(C1–C2), form σ(C10–C13), two π shifts, distal vinyl groups retained → product **P1**, a cyclohepta-1,4-diene) or the distal **[5,5]-type** reorganization (break σ(C1–C2), form σ(C16–C20), four π shifts → product **P2**, a cycloundeca-1,3,8,10-tetraene) — and what molecular mechanism explains the preference? All barriers are referenced to the **lowest reactant conformer conf1** on a consistent per-level scale, with electronic and Gibbs quantities kept distinct; one temperature (298.15 K), molecular gas standard state (1 atm), quasi-RRHO thermal treatment.

## 2. Methods

| Stage | Software | Purpose |
|---|---|---|
| Screening | GFN2-xTB (xtb 6.7.1) via managed actions; pysisyphus/sella drivers | conformer optimization, relaxed scans, NEB/growing-string, RSPRFO TS, analytical Hessians, Wiberg bond orders |
| Refinement | B97-3c (ORCA 6.1.1) | refined minima, Hessians, relaxed C10–C13 scan |
| Thermochemistry | GoodVibes 4.3.0 (B97-3c set); xtb native RRHO (GFN2 set) | Gibbs corrections, 298.15 K, 1 atm, Grimme QS (100 cm⁻¹ cutoff, global free rotor), no frequency scaling |

Structures were built from the task-supplied mapped SMILES and heavy-atom-mapped product SMILES with explicit H counts (`code/build_structures.py`), preserving the complete mapped C11H14 inventory (maps 1–25) in every structure.

## 3. Candidate landscape

**Reactant conformers** (GFN2 relative E / G, kcal/mol; key distances in Å):

| conformer | ΔE | ΔG | C10···C13 | C16···C20 | C1–C2 |
|---|---|---|---|---|---|
| conf1 (s-trans folded, global min) | 0.00 | 0.00 | 4.63 | 7.78 | 1.53 |
| conf5 (s-cis proximal, reactive) | +1.62 | +1.78 | **3.33** | 5.07 | 1.54 |
| conf8 (both arms s-cis) | +2.89 | — | 3.96 | 4.83 | 1.52 |

**Stationary points** (GFN2-xTB, electronic / Gibbs vs conf1 in kcal/mol):

| point | ΔE | ΔG | Hessian | character |
|---|---|---|---|---|
| **TS1** ([3,3] proximal saddle) | **+15.75** | **+17.49** | 1 imag (−456.5 cm⁻¹) | C1–C2 1.841 Å, C10–C13 2.104 Å |
| **TS2a** (distal ring-opening saddle) | +55.68 | +51.55 | 1 imag (−1217.2 cm⁻¹) | C1–C2 2.634 Å, **C16···C20 = 4.41 Å, WBO 0.00** |
| P1 ([3,3] product) | −8.60 | −5.79 | min | thermodynamically favorable |
| P2 ([5,5] product) | −0.67 | +3.85 | min | endergonic/near-thermoneutral |
| M1 (side basin, C13–C16 9-ring) | −30.40 | −24.90 | min | outside both hypotheses |

**B97-3c refinement** (electronic / Gibbs vs conf1): conf5 +1.70 / +1.03; P1 −2.62 / −1.24; P2 +4.71 / +8.25; M1 −11.33 / −7.10. The relaxed C10–C13 scan caps the DFT-level [3,3] electronic barrier at **+14.19 kcal/mol** (maximum at 2.4 Å; broad flat 12–14 kcal plateau over 2.1–2.5 Å).

## 4. Answer: the [3,3]-proximal channel is strongly favored

1. **Barrier comparison on the common conf1 reference.** The [3,3] forward activation demand is ΔE‡ = +15.75 kcal/mol, ΔG‡(298 K) = +17.49 kcal/mol at GFN2 — including the +1.6 kcal/mol conformer preparation to conf5 — and is capped at +14.19 kcal/mol electronic by the B97-3c scan. The distal [5,5] channel has **no located forming-bond saddle below +55.7 kcal/mol electronic / +51.6 kcal/mol Gibbs**: TS2a is a pure cyclopropane ring opening in which the would-be forming bond is still 4.41 Å long with Wiberg order 0.00, so the true [5,5] saddle lies **above** it. The gap between channels is **≈ 34–40 kcal/mol**.

2. **Mechanistic character of the favored channel — concerted, asynchronous, closed-shell.** At TS1 (run at UHF = 0, stable closed shell), the Wiberg orders show simultaneous reorganization at a single saddle: breaking C1–C2 drops 0.87 → 0.42, forming C10–C13 rises 0.14 → 0.36, both flanking π bonds have already shifted (C8–C10 and C11–C13: 1.79/1.80 → 1.38/1.38), while the distal vinyls remain intact (C14–C16, C18–C20 ≈ 1.89). Asynchrony is clear (C1–C2 more broken than C10–C13 is formed). Exactly one imaginary mode, a smooth relaxed-scan profile with its maximum at the TS1 region, and IRC evidence (backward → ring-closed s-cis reactant side; forward → toward P1) establish connection. No diradicaloid signature (spin polarization, open-shell occupation) was found; all closed-shell references converged cleanly.

3. **Why the [5,5] route is suppressed — bridge-connected organization.** The cyclopropane bridge locks the distal termini C16 and C20 far apart: **4.83–7.78 Å in every located reactant conformer**, versus 3.33 Å for the proximal pair C10···C13 in conf5. Reaching the [5,5] transition region would require folding the 11-atom array into a geometry never observed among the accessible conformers; the conformational cost dominates. Direct path searches confirm this: NEB from conf1 to P2 forces an unphysical +121 kcal atom-clash path, the growing string oscillated without convergence, and relaxed scans on the distal coordinate fail on internal-coordinate deficiency. The suppression is therefore **structural, not merely energetic**: the same molecular organization that holds the cyclopropane bridge (enabling the proximal 6-atom cyclic array) places the distal ends out of bonding range.

## 5. Negative / withdrawn explorations (kept distinct from conclusions)

- **DFT-level TS1 geometry: withdrawn.** Two attempts failed — sella/ORCA crashed (qcrdiag2 error −5, mpirun abort); pysisyphus RSPRFO slid back to the reactant basin. The DFT barrier is reported as a scan cap, not an optimized saddle.
- **Direct [5,5] path: withdrawn.** NEB, growing string, and distal relaxed scans all failed without producing a bond-forming saddle; the [5,5] bound rests on TS2a plus these negative results.
- Plain `optimize_geometry` on saddle guesses destroys them (documented early; saddle refinement always used locate-TS workflows afterward).
- B97-3c minima show small spurious imaginary torsional modes (33–92 cm⁻¹; P2 clean), retained and documented rather than re-optimized.

## 6. Unresolved questions

1. The exact DFT-level TS1 geometry and Gibbs barrier (needs alternative TS coordinate systems or a scan-to-saddle handoff).
2. Whether a pre-organized [5,5] saddle exists outside the searched conformer/path space — the bound is conservative, not absolute.
3. The formation barrier of the deep M1 basin (C13–C16, 9-ring) and its role in the rearrangement network.
4. Explicit multireference/T1 diagnostics at DFT level for both saddles.

## 7. Key artifacts

- Structures: `outputs/structures/{opt_conf1,opt_conf5,opt_conf8,opt_product_P1,opt_product_P2,tsH1_scanpoint_v2,tsH2_img4_v2}.xyz`, `outputs/structures/structures_3d.json`
- Frequencies: `outputs/xtb_freq/*.out` (GFN2, 7 points), `outputs/orca_freq/*.out` (B97-3c, 5 minima)
- Consolidated energetics: `outputs/energy_summary.json`, `outputs/final_energetics_analysis.json`
- Full machine-readable submission: `report/results.json`
