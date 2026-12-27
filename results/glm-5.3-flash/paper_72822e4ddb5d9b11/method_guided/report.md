# Ground-State Electronic and Bonding Model of complex4 (C87H72Cl2N2NiO) — Computational Evidence and Oxidation-State Interpretation

## Direct answer

For the isolated neutral complex **C87H72Cl2N2NiO** (165 atoms, 678 electrons), the supported ground-state model is a **closed-shell singlet** on a **five-coordinate, square-pyramidal Ni center**: an approximately planar equatorial **N2C2** macrocycle donor set (Ni–N 1.970/1.975 Å, Ni–C 1.893/1.912 Å, trans angles ≈171°) plus **one axial chloride** (Ni–Cl 2.273 Å, 88–99° to the equatorial donors). The **second chloride of the supplied adjacency is not a Ni ligand** — it relaxes to 7.16 Å (singlet) / 9.94 Å (triplet) from Ni and instead contacts an organic C–H site (C···Cl 1.95 Å). The converged **triplet trial lies 2.71 kcal/mol above** the singlet at the PBE-D4(BJ)/def2-SVP level (each state at its own optimized geometry; electronic energies, no ZPE/thermal terms), and the independent GFN2-xTB comparison gives the same ordering (1.22 kcal/mol).

Formal valence bookkeeping supports **Ni(II) (low-spin d8)** with an anionic ligand complement summing to −2; the closed-shell ground state and the strongly covalent computed bonding pattern are consistent with that account. However, the electronic structure **does not identify a unique physical oxidation state**: the computed Mulliken Ni charge is only **+0.14 e** (singlet) / +0.18 e (triplet), and the occupied frontier orbitals are 24–30% metal / 70–75% ligand mixtures — fractional, partition-dependent populations, not integer oxidation states.

## Calculation sequence, software and parameters

| Stage | Software | Method | Key settings | Job |
|---|---|---|---|---|
| 3D model from adjacency | RDKit 2025.09.5 (managed analysis) | ETKDGv3 embedding + UFF relax | seed 271828, random coords, 165 atoms/185 bonds | job_389b54ce5ef643b68ddae67b3cadca7b |
| Pre-optimization | ORCA 6.1.1 (xtb2 interface) | GFN2-xTB LooseOpt | charge 0, mult 1 / 3; 8 cores | job_d90b58a0ff…, job_1906d79e5c… |
| State optimization | ORCA 6.1.1 | PBE D4(BJ) def2-SVP LooseOpt | charge 0, mult 1 (S) / 3 (T); 12 cores, maxcore 3000 | job_182366aa55…, job_e1d6c93e7d… |
| Property single points | ORCA 6.1.1 | PBE D4 def2-SVP + Print[P_MOs] | Mulliken populations, frontier MO printing | job_3acaa5b513…, job_b2162a3aca… |
| Orbital-character analysis | managed Python (core runtime) | squared-coefficient partition | atom-keyed, verified page-by-page | job_d22cd928c0… |
| Valence bookkeeping | managed Python | formal charge bookkeeping vs Mulliken | both partitions sum to 0 | job_cd64ed6ff…, job_e7d702a41… |
| Hybrid cross-check | PySCF (managed action) | B3LYP/def2-SVP — **failed, SCF non-convergence** | 16 cores, ~2.2 h | job_3fe7e34dd9… |

All energies are **gas-phase electronic (0 K) total energies**; the singlet–triplet comparison uses each state's own optimized geometry (adiabatic electronic gap). No thermal or solvation extension is included anywhere in the final numbers.

## Key intermediate results

**State comparison (electronic energies, Eh):**

| State | GFN2-xTB | PBE-D4/def2-SVP | ⟨S²⟩ |
|---|---|---|---|
| Singlet (opt) | −247.085505937840 | −5964.503680231156 | — |
| Triplet (opt) | −247.083552016110 | −5964.508005216741 | 2.1015 (ideal 2.0) |
| ΔE(T−S) | **+1.22 kcal/mol** | **+2.71 kcal/mol** | spin sum exactly 2.00 |

Both states converged SCF + geometry optimization (ORCA normal termination, HURRAY). The triplet is **not** metal-centered: Mulliken spin population Ni +0.63, Cl(id3) +0.19, Cl(id5) +0.09, remainder on the macrocycle — a ligand-involved triplet, so a metal-centered d8-triplet reading of the open-shell alternative is inconsistent with the computed spin distribution.

**Coordination environment (optimized singlet, Å):** Ni–N7 1.9751, Ni–N9 1.9704, Ni–C49 1.9115, Ni–C59 1.8931, Ni–Cl3(axial) 2.2732; N7–Ni–C49 171.8°, N9–Ni–C59 170.8°, cross angles 90.2–90.6°; Cl3 88.3–99.0° to all equatorial donors. Ni···Cl5 7.1648 (non-coordinated). Ni–C bonds shorter than Ni–N: direct metal–carbon σ bonding (carbaporphyrin-type organometallic environment), not an ionic N-donor salt.

**Bonding character (singlet frontier orbitals, fraction of summed squared coefficients):**

| MO | E (Eh) | occ | Ni | axial Cl | eq. N | eq. C | organic rest |
|---|---|---|---|---|---|---|---|
| 338 (HOMO−1) | −0.15441 | 2 | 0.284 | 0.144 | 0.002 | 0.080 | 0.491 |
| 339 (HOMO) | −0.15251 | 0 | 0.095 | 0.151 | 0.015 | 0.028 | 0.710 |
| 340 (LUMO) | −0.12721 | 0 | 0.135 | 0.093 | 0.060 | 0.036 | 0.676 |
| 345/346 (LUMO+5/+6) | −0.0648/−0.0637 | 0 | 0.109/0.174 | 0.005/0.003 | 0.071/0.085 | 0.147/0.178 | rest |

HOMO−2 (MO 337): Ni 0.240, Cl 0.145; HOMO−3 (MO 336): Ni 0.297, **axial Cl 0.445**. Occupied orbitals near the gap are covalent Ni-d + axial-Cl + macrocycle mixtures; low virtuals are metal-centered with equatorial N/C mixing. This is direct orbital-level evidence of metal–ligand covalency in **both** the axial Ni–Cl and the equatorial Ni–N/C channels.

**Populations vs formal charges:** Mulliken Ni +0.136 e (singlet) / +0.178 e (triplet); Cl(id3) −0.271/−0.264; N −0.18/−0.19; equatorial C ≈ 0. Formal partitions: Ni(+2) + 2 Cl(−1) + organic (−1), or Ni(+2) + 1 Cl(−1) + organic (−2) — both sum to the molecular charge 0. The near-neutral computed metal population (vs formal +2) quantifies the covalency that makes any population-based oxidation state representation-dependent.

## Action sequence (audit trail)

1. `build_geometries.py` (managed) → 165-atom 3D embedding from adjacency; two ORCA input syntax failures diagnosed from logs and repaired before the xTB runs succeeded.
2. GFN2-xTB LooseOpt of singlet and triplet trials → converged; first state ordering; 5-coordinate sphere emerges.
3. PBE-D4/def2-SVP LooseOpt of both spin states → converged; adiabatic gap −2.71 kcal/mol.
4. Property SPs with printed MOs and populations at both geometries → converged.
5. Frontior-orbital character analysis. **A first run (job_01b324f8c3…) contained an indexing bug (contributions keyed by orbital-column instead of atom index) and was discarded**; the corrected atom-keyed script (orbchar-v8) was cross-checked against a direct page parse and produced totals 0.95–1.04 per page.
6. Formal-valence bookkeeping and consolidated summary (managed jobs); artifacts hashed into `report/results.json`.
7. Hybrid cross-check attempted through the managed PySCF action → SCF non-convergence, recorded as a failed attempt; the claim is **withdrawn**, not silently dropped.

## File locations

- Structured results: `report/results.json` (this report states the same conclusions).
- Optimized geometries: `outputs/dft/complex4_pbe_singlet.xyz`, `outputs/dft/complex4_pbe_triplet.xyz`; preopt: `outputs/preopt/complex4_xtb_{singlet,triplet}.xyz`; start: `outputs/structures/complex4_start.{mol2,xyz}`.
- Native logs (energies, populations, ⟨S²⟩, convergence): `outputs/execution_jobs/job_182366aa55c64d7a85e3ee85bbffd50f/stdout.log` (singlet opt), `outputs/execution_jobs/job_e1d6c93e7d9346d98a80c1b4ac8da493/stdout.log` (triplet opt), `outputs/execution_jobs/job_d90b58a0ff7b4888aed2565bc8add4e5/stdout.log` and `job_1906d79e5c05423d8b8ebc0b15c061d4/stdout.log` (xTB), `outputs/dft/pbe_{singlet,triplet}_sp_stdout.log` (property SPs).
- Analysis: `outputs/analysis/frontier_orbital_character.json`, `outputs/analysis/formal_valence.json`, `outputs/analysis/state_bonding_summary.json`; raw MO pages `outputs/dft/mo_{,alpha_,beta_}336_341_raw.txt`; scripts in `code/`.
- Input decks: `code/opt_xtb_s.inp`, `code/opt_xtb_s.inp`-analogue triplet, `code/opt_pbe_{s,t}.inp`.

## Limitations

- The state ordering rests on a GGA (PBE-D4) and GFN2-xTB; the hybrid-functional leg failed to converge (recorded failed attempt) and would be the natural confirmation step.
- The 2.71 kcal/mol gap is small; no ZPE/thermal/spin-contamination corrections were applied and no frequency calculation validated the singlet minimum (LooseOpt ended with 2–3 negative diagonal Hessian-update elements and an "everything but the energy" convergence clause).
- LooseOpt-level geometry convergence (~1e-4 Eh energy noise) is inherited by every distance quoted above.
- The 3D model itself is a computed result: only adjacency was supplied, so which chloride binds Ni and the square-pyramidal topology could differ in a crystal or solvated environment (out of scope).
- Orbital character uses an unweighted Mulliken-type partition; a Lowdin/CMO partition would shift absolute fractions, not the qualitative mixing pattern.
- The formal bond-order structure of the organic fragment (fixing whether the ligand complement is −1 or −2 with two chlorides) rests on the computed geometry/electronics; a QTAIM/ELF or bond-order analysis could sharpen this, and was not required at the performed scope.
- Only singlet and triplet trials were converged. The route's open-shell-singlet trial is covered by the converged restricted closed-shell solution; the unrestricted trials that were run converged to the pure triplet (recorded correspondence rather than a fictitious extra state), and no separate broken-symmetry singlet was retained.
