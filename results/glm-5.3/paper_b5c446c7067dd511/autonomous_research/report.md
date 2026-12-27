# Triplet-to-S1 electronic connectivity and the effect of aromatic substitution in four phenanthro[9,10-d]imidazole derivatives (Ph-mP, Na-mP, An-mP, Py-mP)

## 1. Direct answer

**Question:** How can triplet excitation connect to the lowest singlet excited state S1 in the four supplied molecules at the level of molecular electronic evidence, and how does aromatic substitution affect that account?

**Answer (vertical, isolated-molecule, B3LYP/def2-SVP TDA at each molecule's own GFN2-xTB-optimized S0 geometry):**

For every molecule, the triplet that connects to S1 is **not chosen by energy proximity alone but by configuration identity**: S1 in all four molecules is overwhelmingly a single orbital transition (HOMO→LUMO, weight 0.83–0.97), and the triplet state built on the *same* orbital transition is the one that carries the S1 spin-configuration counterpart. The vertical singlet–triplet splitting of that shared configuration, and the density of *other* triplet states within a few tenths of an eV of S1, are the two electronic ingredients of the triplet→S1 account, and both change systematically with the appended aromatic group:

| molecule | S1 (eV) / f | triplet on the *same* HOMO→LUMO config (eV) | ΔE(S1−T_same) | lowest T1 (eV) | T states within ±0.3 eV of S1 | S1 particle localization (core A / terminal aryl C2) |
|---|---|---|---|---|---|---|
| Ph-mP | 3.601 / 0.739 | T13 = 2.862 | 0.739 | 2.862 (=T13) | 4 (T14–T17 region) | 0.37 / 0.17 |
| Na-mP | 3.520 / 0.656 | T13 = 2.837 | 0.683 | 2.837 (=T13) | 4 | 0.21 / 0.48 |
| An-mP | 3.098 / 0.204 | T13 = 2.025 | 1.073 | 2.025 (=T13) | 4 | 0.01 / 0.94 |
| Py-mP | 3.177 / 0.509 | T15 = 3.220 | **−0.043** | 2.326 (T13, different config) | 5 | 0.04 / 0.85 |

The electronic account that the evidence supports for each molecule is:

- **Ph-mP:** S1 (HOMO→LUMO, 0.94) is a core(phenanthrimidazole)-centered hole with a delocalized particle over the core and the aryl arm; its exchange counterpart T13 = T1 lies 0.74 eV below, and a ladder of three additional core/B(p-tolyl)-particle triplets (T14–T16, 3.28–3.60 eV) fills the energy window up to S1, with **T16 only 0.004 eV below S1** (hole 0.87 core, particle 0.53 core + 0.28 p-tolyl). The triplet→S1 connection is therefore electronically two-fold: the same-configuration (HOMO→LUMO) route, and a near-resonant but *different-configuration* route through T16.
- **Na-mP:** same topology — T13 = T1 shares the S1 configuration (overlap 0.59) at 0.68 eV below S1; near-resonant core-particle triplets T15/T16 (3.32/3.38 eV) and T17 (+0.10 eV above S1) bracket S1. The S1 particle is now half relocalized onto the naphthyl-terminated arm (C2 0.48).
- **An-mP:** both S1 and T13 = T1 are an **anthracenyl-localized** excitation (particle on C2 0.94); the exchange splitting grows to 1.07 eV, but a dense set of triplets (T14 2.90, T15 3.16, T16 3.35 eV — core-, arm-, and anthracenyl-particle characters) populates the S1 window, with T15 only +0.06 eV above S1.
- **Py-mP:** the S1 configuration (HOMO 152→LUMO 153) is pyrenyl-localized (particle C2 0.85); its triplet counterpart T15 lies at 3.220 eV, **0.043 eV above S1** — i.e. at the vertical geometry the S1/T15 pair is essentially resonant (near-degenerate spin-configuration pair). The true T1 (2.326 eV, HOMO-1→LUMO) is a different, also pyrenyl-localized configuration. Five triplets lie within ±0.3 eV of S1.

**What this establishes and what it does not.** The evidence establishes state identities, energies, oscillator strengths, and a normalized spatial decomposition of hole and particle for every state used; it identifies which triplet states are *electronic* counterparts of S1 (same configuration) and which are merely energetically close (different configuration). It does **not** establish RISC or ISC rates, kinetic dominance, spin–orbit couplings, or relaxed (adiabatic) state energies — these are explicitly outside the task scope, and no such number is reported.

**Aromatic substitution effect (general, supported):** increasing the size/fusion of the terminal aryl (phenyl→naphthyl→anthracenyl/pyrenyl, each carried on the same para-phenylene spacer) (i) lowers S1 (3.60→3.10–3.18 eV) and T1 (2.86→2.03–2.33 eV) through a decreasing HOMO–LUMO gap (3.95→3.39–3.47 eV), (ii) migrates the S1/T_same particle from the phenanthrimidazole core to the terminal aryl (particle-on-C2: 0.17→0.48→0.94→0.85), and (iii) increases the number of distinct low-energy triplet configurations in the S1 energy window (fragment character, not just root count). **Unsupported fine ordering:** the *ordering between An and Py* of S1 (3.098 vs 3.177 eV), T1, and ΔE(S1−T) reverses between the two largest substituents and rests on differences (≤0.1 eV) comparable to the method's uncertainty; only the *trend across the series* (and the core→terminal-aryl migration) is claimed, not any An-vs-Py fine ordering.

## 2. Workflow, software, and parameters

| stage | tool / backend | method & settings | purpose |
|---|---|---|---|
| 3D embedding | managed analysis program (`code/embed_structures.py`, runtime `core`, RDKit 2025.09.5) | ETKDGv3, seed 20260301, MMFF94s relaxation (converged, status 0 for all four) | convert the supplied 2D identity records into full 3D structures with all atoms (60/66/72/74 atoms) |
| S0 geometry | `optimize_geometry` Action, backend xtb 6.7.1 (batch `batch_3d1414f88d6245ad9c222a32e7ebb6df`) | GFN2-xTB, optimization level *tight*, charge 0, 0 unpaired electrons; all four converged (gnorm ≤ 1.3e-4) | common S0 reference geometry per molecule for all vertical excitations |
| vertical excited states | native ORCA 6.1.1 jobs (12 cores, 32–49 GB) | `! B3LYP def2-SVP TightSCF`, `%tddft nroots 12` with `irootmult 1` (singlet deck) or `triplets true` + `irootmult 3` (triplet deck); charge 0, multiplicity 1; Davidson converged for all | 12 singlet and 12 triplet vertical roots per molecule at the S0 geometry |
| per-MO populations | native ORCA 6.1.1 jobs (fragpop decks) | same as above + `%output Print[ P_AtPopMO_M ] 1` (Mulliken atom populations per MO, all 624–772 MOs) | spatial (fragment) decomposition of every state |
| independent cross-check | `calculate_excited_states` Action, backend PySCF 2.x (`job_c586137569a9423ea04d60bc269ed31c`) | TDA-B3LYP/def2-SVP, RKS ground state, charge 0 multiplicity 1, 5 triplet roots, Ph-mP | backend-independent verification of ORCA triplet energies |
| state parsing & analysis | managed analysis programs (`code/parse_orca_states.py`, `code/fragment_atoms.py`, `code/fragment_decomposition.py`, runtime `core`) | regex parsers over the staged ORCA logs; RDKit ring/fragment assignment | state tables, character matching, fragment decomposition |

Temperature: not applicable (vertical electronic structure, 0 K formalism). All calculations are isolated-molecule (no solvent); the THF/1e-5 M context in `problem_context.json` is treated as measurement context only, per the task scope.

## 3. Key intermediate results

**Geometry chain (traceable):** identity JSON → ETKDGv3 SDF (job `job_62eeda3ca57d455397f19b9839f9c909`) → GFN2-xTB tight optimization (jobs `job_7e29441…`, `job_77235…`, `job_0d72a6…`, `job_7c91bb…`, all converged) → `outputs/geom_*.xyz`. Atom order is preserved end-to-end (identity atom_id 1..N = deck order), which is what makes the fragment decomposition well-defined.

**Fragment definition (explicit, reproducible):** from the supplied bond tables via RDKit — A = phenanthro[9,10-d]imidazole core (15 C + 2 N), B = N-p-tolyl (7 C), C1 = para-phenylene spacer (6 C), C2 = terminal aryl (phenyl 6 C / naphthyl 10 C / anthracenyl 14 C / pyrenyl 16 C). The arm C1+C2 is attached at the C2 position of the imidazole. Fragment sizes: `outputs/fragment_map.json`.

**Normalized spatial representation (definition):** for each state, hole(f) = Σ_amplitudes w_i · [Σ_{atoms∈f} Mulliken pop of MO_i]/[total pop of MO_i], summed over amplitudes with w ≥ 0.01 and normalized to 1 over fragments; particle(f) analogously over virtual MOs. Full tables: `outputs/fragment_decomposition.csv` (96 states × 8 fractions + hole–particle overlap).

**Singlet–triplet correspondence:** matched by amplitude-set overlap (character), never by root number or by proximity to a target energy; see `outputs/state_evidence.csv` columns `matching_triplet`/`amp_overlap`/`delta_ST_ev`.

**Backend cross-check (Ph-mP triplets):** PySCF TDA-B3LYP/def2-SVP: 2.865, 3.283, 3.363, 3.600, 3.793 eV; ORCA: 2.862, 3.279, 3.361, 3.597, 3.790 eV — maximum deviation 0.003 eV.

**Frontier orbital fragment populations (per-MO Mulliken, normalized):**

| molecule | HOMO (A/B/C1/C2) | LUMO (A/B/C1/C2) |
|---|---|---|
| Ph | 0.82 / 0.01 / 0.14 / 0.03 | 0.36 / 0.08 / 0.38 / 0.17 |
| Na | 0.80 / 0.01 / 0.14 / 0.06 | 0.21 / 0.04 / 0.26 / 0.48 |
| An | 0.41 / 0.01 / 0.10 / 0.47 | 0.01 / 0.00 / 0.04 / 0.94 |
| Py | 0.61 / 0.01 / 0.13 / 0.25 | 0.04 / 0.01 / 0.10 / 0.84 |

This is the mechanistic core of the substitution trend: the HOMO stays core-based in Ph/Na but becomes half terminal-aryl in An/Py, while the LUMO migrates almost completely onto the terminal aryl from Na onward.

**Triplet states in the S1 energy window (particle localization, key states):** Ph: T16 3.597 (−0.004 eV vs S1; particle A 0.53/B 0.28); Na: T16 3.380 (−0.140; A 0.64), T17 3.620 (+0.100; A 0.56); An: T15 3.160 (+0.062; C2 0.69), T16 3.347 (+0.249; A 0.71); Py: T15 3.220 (+0.043; C2 0.45 — the S1 configuration counterpart), T16 3.353 (+0.176; A 0.71), T17 3.420 (+0.243; C2 0.62).

## 4. Pathway account per molecule (states actually used)

- **Ph-mP:** S1(3.601, f=0.739, HOMO 120→LUMO 121, w=0.94) ↔ T13/T1(2.862, same transition w=0.82, amplitude overlap 0.85) — the exchange pair; plus near-resonant T16(3.597, HOMO-1→LUMO+1) 0.004 eV below S1 as a second, different-configuration triplet at S1's energy. Electronic interpretation: the HOMO→LUMO configuration is *delocalized* (hole on core, particle over core + spacer + terminal phenyl), which keeps its exchange splitting moderate (0.74 eV) and gives several same-window triplet configurations.
- **Na-mP:** S1(3.520, f=0.656, 133→134, w=0.97) ↔ T13/T1(2.837, same transition, overlap 0.59); near-resonant T15/T16 (133→136 type) below and T17 above S1. The LUMO (and hence the S1 particle) is now half on the naphthyl terminus.
- **An-mP:** S1(3.098, f=0.204, 146→147, w=0.83) ↔ T13/T1(2.025, same transition, overlap 0.71) — both are anthracenyl-localized LE states (particle C2 0.94). The larger exchange splitting (1.07 eV) reflects the localized HOMO/LUMO pair on the fused aryl; the S1 window is instead populated by *other* triplet configurations (T14–T16), including T15 (anthracenyl-particle) only +0.06 eV above S1.
- **Py-mP:** S1(3.177, f=0.509, 152→153, w=0.93) ↔ T15(3.220, same transition w=0.22 among a mixed amplitude set) — at the vertical geometry this pair is essentially **resonant** (ΔE = −0.043 eV, triplet above singlet). T1 is a different pyrenyl-localized configuration (151→153) at 2.326 eV. This is the only molecule in the set where the S1 configuration's own triplet is not the lowest triplet.

In every case the account is: (i) identify the S1 configuration; (ii) find the triplet carrying that same configuration (its exchange counterpart); (iii) inventory the other triplet configurations in the S1 energy window and their spatial character. This is an *electronic-support* account of possible triplet↔S1 connectivity; it deliberately stops short of rate or dominance statements.

## 5. Aromatic substitution relationship (comparable evidence)

Supported general relationship (evidence above, all four molecules, same method/geometry/basis):
1. **Energy lowering:** S1 3.601 → 3.520 → 3.098/3.177 eV; T1 2.862 → 2.837 → 2.025/2.326 eV; HOMO–LUMO gap 3.946 → 3.877 → 3.392/3.467 eV. (Driver: LUMO energy falls from −1.31 to −1.84/−1.77 eV while HOMO is nearly constant at −5.23/−5.26 eV.)
2. **Spatial migration:** S1/T_same particle moves from the phenanthrimidazole core (A 0.37 in Ph) to the terminal aryl (C2 0.48 Na, 0.94 An, 0.85 Py), tracking the LUMO.
3. **Triplet-manifold population near S1:** with larger terminal aryls, more *distinct fragment characters* (core-, p-tolyl-, spacer-, aryl-particle) appear among triplets within ±0.3 eV of S1 — evidenced by the particle-localization table in §3, not by counting root labels.

Not supported (explicitly): a fine ordering between An-mP and Py-mP for S1, T1, or ΔE(S1−T). The two compounds invert order on each of these quantities with differences (0.08–0.20 eV) within the expected error of TDA-B3LYP/SVP vertical energies; only the coarse series trend is claimed.

## 6. Output files

- `report/results.json` — structured submission (this report's evidence, records, claims).
- `report/report.md` — this file.
- `outputs/state_evidence.csv` / `.json` — full state tables (energies, f, amplitudes, S/T character matching).
- `outputs/fragment_decomposition.csv` / `.json` — normalized hole/particle fragment fractions per state.
- `outputs/fragment_map.json` — atom→fragment assignment (A/B/C1/C2) per molecule.
- `outputs/frontier_orbitals.json` — HOMO/LUMO energies and gaps.
- `outputs/geom_Ph.xyz`, `geom_Na.xyz`, `geom_An.xyz`, `geom_Py.xyz` — S0 reference geometries.
- `outputs/embedding_summary.json` — embedding/FF checks.
- ORCA native logs (inputs, outputs, provenance) under `outputs/execution_jobs/<job_id>/`:
  - singlet/triplet TDA: `job_90c3cb1b…` (Ph-s), `job_746895fb…` (Ph-t), `job_f8a7f2fd…` (Na-s), `job_1e7d30c6…` (Na-t), `job_67f9b8f0…` (An-s), `job_7ba695ff…` (An-t), `job_54abbed0…` (Py-s), `job_ce4af226…` (Py-t)
  - fragpop (per-MO Mulliken) decks: `job_6c4c3e62…` (Ph), `job_9ddad734…` (Na), `job_a64de36d…` (An), `job_481eefe9…` (Py)
  - PySCF cross-check: `job_c5861375…` (result artifact `art_a00af1b1…`)
  - xTB geometry jobs: `job_7e29441d…`, `job_77235762…`, `job_0d72a6ef…`, `job_7c91bb5c…`
- Input decks and analysis code: `code/orca_tda_*.inp`, `code/orca_fragpop_*.inp`, `code/embed_structures.py`, `code/parse_orca_states.py`, `code/fragment_atoms.py`, `code/fragment_decomposition.py`.

## 7. Limitations and honest uncertainty

1. **Vertical, frozen-geometry picture.** All state energies are vertical excitations at the GFN2-xTB S0 geometry. Relaxed S1/T1 energies (adiabatic gaps, Stokes shifts, T1 geometry relaxation) are not computed; the near-resonant S1/T15 pair in Py-mP in particular may reorder once geometries relax. The task scope keeps vertical response separate from relaxed energies, and so does this report.
2. **Method level.** TDA-B3LYP/def2-SVP is a workhorse but not a benchmark level: absolute vertical energies carry ~0.2–0.4 eV typical uncertainty, charge-transfer state energies are underestimated by semilocal/hybrid functionals, and TDA (vs full TDDFT) omits the response kernel. The Ph triplet ladder was verified against an independent backend (PySCF, agreement 0.003 eV), which validates the *implementation* but not the *method*. The An-vs-Py ordering issue in §5 is a direct consequence of this uncertainty.
3. **Mulliken-based spatial decomposition.** Fragment fractions use Mulliken populations, which are basis-set-sensitive; def2-SVP is modest. The decomposition is normalized and explicitly defined, but the numbers (especially small B/p-tolyl fractions) should be read as semi-quantitative. A Loewdin or NTO-based decomposition could shift fractions by a few points.
4. **Geometry from xTB, not DFT.** The S0 geometries are GFN2-xTB tight optimizations. DFT-optimized geometries would change vertical energies by ~0.05–0.15 eV (typical), which again is below the An/Py ordering margin.
5. **No SOC, no rates, no kinetics.** Spin–orbit coupling matrix elements, RISC/ISC rates, and kinetic dominance are outside the declared scope; nothing in this report should be read as a rate or as a claim that any pathway dominates.
6. **Failed/withdrawn attempts (kept distinct from final claims):** (i) `generate_3d_structure`/`standardize_structure` Actions rejected the identity JSON (ASE-format expectation) — replaced by the managed RDKit embedding job; (ii) first ORCA singlet deck used an invalid `triplet false` keyword (`job_381ac92f…`, exit 50, input error — no scientific output used); (iii) first triplet deck round used `irootmult 3` without `triplets true`, so the Na/An runs returned singlet roots (`job_95b8ab4f…`, `job_ba420ce5…` — successful runs, wrong manifold; superseded by `job_1e7d30c6…`/`job_7ba695ff…`); (iv) Py triplet job `job_34f4a5d9…` exceeded its 32 GB memory limit (resubmitted at 48 GB as `job_ce4af226…`); (v) first fragpop deck used invalid `Print[ P_Mullik ] 2` (`job_2b56a3cb…`, exit 3) and the second (`job_f6cdb382…`) lacked triplet generation (superseded by the v3 deck set); (vi) the first fragment-mapping script mis-assigned fragments (`job_92e90ca4…`, "p-tolyl identification failed") and an earlier fragment-decomposition attempt had a regex bug (`job_9dcea41a…`); both were corrected and re-run.

## 8. Reproducibility

Every number quoted above traces to: an ORCA stdout.log (hashed, in `outputs/execution_jobs/<job_id>/`), parsed by a managed analysis program (code in `code/`, staged and hashed per job), producing the CSV/JSON artifacts listed in §6 (also hashed, recorded in `report/results.json` `artifacts`). Submission keys for all native/analysis jobs are recorded in `results.json` calculation records; the frozen catalog hash for the run is `3d72824972f081e7f2bb4fcf1a6ce51e03af5b48aa07dbbcb9b181653fb08868`.
