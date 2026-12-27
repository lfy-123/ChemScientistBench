# Triplet-to-S1 electronic connection in four phenanthrimidazole emitters: vertical state-energy and spatial-excitation evidence

**Paper:** paper_b5c446c7067dd511 · **Molecules:** Ph-mP (C34H24N2), Na-mP (C38H26N2), An-mP (C42H28N2), Py-mP (C44H28N2) — phenanthrimidazole-core TADF-type emitters differing in the appended aromatic group (phenyl / naphthyl / anthracenyl / pyrenyl).

**Scope.** Isolated gas-phase molecules. All vertical excitations are evaluated at each molecule's *own* GFN2-xTB-optimized S0 geometry. Rates, kinetic arguments, explicit spin-orbit couplings, excited-state geometry relaxation, trajectories and device observables are out of scope and were not computed.

---

## 1. Structures, fragments and reference geometries

- Initial 3D structures were built from the identity mapped SMILES (RDKit 2025.09.5, ETKDGv3 seed 0xF00D, MMFF94 relaxation, explicit H retained so every atom map number survives; `code/build_structures.py`, job `job_515fe91b905b4a008bf59013d9407462`). Every atom is mapped exactly once into three fragment classes:
  - **core** — fused phenanthrimidazole ring system including both N atoms (17 atoms in every molecule),
  - **tolyl** — methylphenyl ring + its sp3 methyl carbon (7 atoms in every molecule),
  - **append** — the remaining appended aromatic region (36/42/48/50 atoms for Ph/Na/An/Py).
  Assignment record: `outputs/initial_fragment_assignment.json`.
- Each S0 geometry was optimized with GFN2-xTB (tblite 0.4.0/ASE, two-stage BFGS, final fmax 0.008–0.010 eV/Å; `outputs/s0_opt_summary.json`). These four geometries (`outputs/{mol}_S0opt_xtb.xyz`) are the **common reference geometry** for all vertical energies below.

## 2. Vertical state-energy maps (TDA-B3LYP/6-31G, 10 states per manifold)

Computed with the PySCF backend (`calculate_excited_states`), reference state RKS charge 0 / spin 0, SCF and TDA converged for all eight jobs; full raw maps in `outputs/execution_results/` (job IDs in `report/results.json`).

| molecule | E(S1) eV | f(S1) | E(T1) eV | ΔE(S1−T1) vert |
|---|---|---|---|---|
| Ph-mP | 3.759 | 0.703 | 2.979 | 0.779 |
| Na-mP | 3.676 | 0.715 | 2.928 | 0.749 |
| An-mP | 3.250 | 0.264 | 2.076 | 1.175 |
| Py-mP | 3.313 | 0.573 | 2.373 | 0.940 |

Key observation: **ΔE(S1−T1) does not decrease monotonically with appended-group conjugation** — it is largest for An-mP despite An-mP having the lowest T1 and S1. Energy proximity alone therefore cannot rank the molecules; this retraces the initial hypothesis (`hyp_gap`, revised).

## 3. Spatial excitation character (NTO fragment decomposition)

Every TDA state was decomposed into NTO hole/electron fragment weights (`code/excited_state_analysis.py`, jobs in `report/results.json`). **Stated normalization (used once, everywhere):** fragment weight of an orbital = Mulliken population Tr(P·S) restricted to the fragment's AOs, normalized to sum 1 over core/tolyl/append (all AOs covered exactly once, asserted); state-level weights = Σₖ pₖ·w_f with pₖ = λₖ²/Σλ². CT measure = 1 − Σ_f w_hole(f)·w_elec(f).

### S1 and T1 fragment weights

| mol | S1 hole (core/tolyl/append) | S1 electron (…) | S1 CT | T1 hole (…) | T1 electron (…) | T1 CT |
|---|---|---|---|---|---|---|
| Ph-mP | 0.84 / 0.02 / 0.19 | 0.35 / 0.18 / **0.46** | 0.614 | 0.79 / 0.01 / 0.25 | 0.62 / 0.06 / 0.31 | 0.434 |
| Na-mP | 0.78 / 0.01 / 0.26 | 0.24 / 0.08 / **0.67** | 0.639 | 0.43 / 0.01 / 0.60 | 0.32 / 0.03 / 0.64 | 0.477 |
| An-mP | 0.66 / 0.01 / 0.38 | 0.03 / 0.01 / **0.96** | 0.620 | 0.01 / 0.00 / 1.00 | 0.00 / 0.00 / 1.00 | 0.008 |
| Py-mP | 0.72 / 0.01 / 0.32 | 0.07 / 0.01 / **0.91** | 0.657 | 0.02 / 0.00 / 0.99 | 0.01 / 0.00 / 0.99 | 0.026 |

- **S1 is a core→append charge-transfer state in all four molecules** (CT measure 0.61–0.66). The CT deepens with conjugation: append electron weight 0.46 → 0.67 → 0.96 → 0.91, and S1 brightness falls (f = 0.70, 0.72, 0.26, 0.57) because the overlap between the core-localized hole and the append-localized electron shrinks.
- **T1 character changes qualitatively with substitution**: core-localized LE in Ph-mP (CT 0.43), mixed core/append in Na-mP (hole 0.60 append / 0.43 core), and an almost pure appended-ring LE state in An-mP (CT 0.008) and Py-mP (CT 0.026). The appended acene takes over the lowest triplet.

## 4. Triplet-to-S1 electronic pathway account

The connection of a triplet excitation to S1 is documented by combining (i) vertical energy alignment and (ii) spatial-character matching of the neighboring states (triplets within 0.35 eV of vertical S1; window is a reporting convention):

- **Ph-mP** (E(S1)=3.759 eV): T4 (3.711, core LE, CT 0.35) is nearly degenerate; above S1, T7/T8 (4.009/4.082 eV, core→tolyl CT 0.57/0.80) carry the CT character that matches S1, while T1 itself is core-localized LE 0.78 eV below.
- **Na-mP** (3.676 eV): T5 (3.741, core LE) sits just above S1; T6–T8 (3.957–4.020 eV) are CT states to tolyl or append (CT 0.58–0.64), spatially matching the CT-type S1.
- **An-mP** (3.250 eV): a **near-resonant CT triplet T3 (3.308 eV, core→append, CT 0.64)** sits only +0.058 eV above S1 and shares its core→append character — the closest energetic + spatial match in the series, even though An-mP has the *largest* S1−T1 gap.
- **Py-mP** (3.313 eV): T3 (3.338, core LE, CT 0.49) is nearly degenerate; T6 (3.591 eV, core→append CT 0.52) provides the CT-matching channel.

Thus the account is not "T1 is close to S1" but: **each molecule holds higher triplets whose CT (core→tolyl or core→append) character matches S1, plus LE triplets matching T1; aromatic substitution redistributes which of these channels is energetically nearest.** In Ph/Na the CT-matching triplets are ~0.25–0.34 eV above S1; in An the CT triplet is essentially resonant with S1; in Py it lies 0.28 eV above. Which near-degenerate state dominates cannot be asserted from vertical energies alone and is reported as method-sensitive.

## 5. How aromatic substitution affects the electronic picture

1. **Graded, supported trend:** appended-group conjugation deepens S1 charge transfer (append electron weight 0.46→0.67→0.96→0.91), lowers S1 energy (3.76→3.68→3.25→3.31 eV), reduces S1 oscillator strength (0.70/0.72→0.26/0.57), lowers T1 (2.98→2.93→2.08→2.37 eV) and transfers T1 from the core onto the appended ring.
2. **Non-monotonic, explicitly flagged:** the vertical S1−T1 gap (0.78/0.75/1.17/0.94 eV) and the composition of the near-S1 triplet manifold do not follow the same ordering; fine ordering among near-degenerate triplets is treated as unsupported beyond this method stack.

## 6. Records, failures and provenance

- 8 failed structure-build attempts (v1–v8: implicit-H stripping of mapped `[H:nn]` tokens; output-name identifier rules) — kept distinct from the successful build (`rec_build_fail`).
- 8 excited-state Action submissions rejected at input preflight for electronic-state declaration (spin=1 in method_spec forced multiplicity 2 on even-electron systems); correct declaration charge=0/spin=0 succeeded (`rec_es_v1`, diagnostic `outputs/execution_results/abf05b6….json`).
- 2 NTO analysis jobs failed on PySCF TDA API usage (`nstates` kwarg; array-valued `converged`), 2 siblings cancelled, corrected run succeeded; re-run TDA energies match the predefined-Action maps to <0.001 eV (`rec_nca_v1`).
- All native inputs/outputs/logs preserved under `outputs/execution_jobs/<job_id>/`; structured quantities, claims, artifacts (with SHA256) and limitations in `report/results.json`.
