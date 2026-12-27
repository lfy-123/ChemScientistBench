# Triplet-to-S1 electronic accounts in four phenanthrimidazole–PAH derivatives

**Molecules.** Ph-mP (C34H24N2), Na-mP (C38H26N2), An-mP (C42H28N2), Py-mP (C44H28N2) — the complete neutral
molecules defined by `data/*_identity.json`. Each is a phenanthro[9,10-d]imidazole core carrying an
N-(4-methylphenyl) group and a 4-substituted-phenyl (bridge) group whose para position bears the variable
appended aromatic: phenyl (Ph), naphthalen-1-yl (Na), anthracen-9-yl (An), pyren-1-yl (Py).

**Question.** How can triplet excitation connect to the lowest singlet excited state S1 in these molecules at the
level of molecular electronic evidence, and how does aromatic substitution affect that account?

---

## 1. Direct answer

**Triplet excitation can reach S1 through the higher triplet states, and the account is set by the appended
aromatic group.** In every molecule the vertical triplet spectrum contains states within 0.01–0.29 eV of S1
(Ph-mP: T6–T8; Na-mP: T7–T10; An-mP: T4–T8; Py-mP: T4–T12) that are localized on the *same* π system as S1 —
the appended aromatic + phenylene-bridge region. Small energy gaps combined with matching spatial character make
internal conversion Tn→S1 electronically feasible. In contrast, T1 itself always lies far below S1
(ΔE(S1−T1) = 1.367, 1.483, 1.863 and 1.790 eV for Ph, Na, An, Py respectively), so direct thermal T1→S1
upconversion is energetically unfavorable: the higher near-degenerate triplets, not T1, are the electronically
plausible gateway from the triplet manifold to the emitting S1 state.

Aromatic substitution controls this account in three ways (all four molecules treated with an identical
protocol at their own S0 minima):

1. **Localization.** The excitation stays on the appended aromatic region in all four molecules; the
   phenanthrimidazole core and the N-methylphenyl group are spectators (LE fraction 1.000 on the appended
   region for Na/An/Py). Only the smallest appendage, Ph-mP, mixes with the core: its S1 is 61% local
   (biphenyl) + 39% charge-transfer character (hole on the core, electron on the biphenyl). The
   "mixed local/CT" picture is therefore specific to Ph-mP, not general.
2. **Energies.** S1 follows the appended chromophore: 3.859 eV (Ph) ≈ 3.880 eV (Na) > 3.600 eV (Py) >
   3.369 eV (An). T1 falls faster (2.492 → 2.397 → 1.506 → 1.810 eV), so the S1–T1 gap *grows* along the
   series (1.367 → 1.483 → 1.863 → 1.790 eV) — the gap is set by the appended PAH's own singlet–triplet
   splitting, not by charge transfer.
3. **Triplet density near S1.** The number of same-character triplet states within ±0.30 eV of S1 grows from
   3 (Ph) → 4 (Na) → 5 (An) → 9 (Py), so larger appended aromatics provide a much denser relaxation manifold
   connecting the triplet system to S1.

These are statements of **electronic feasibility**. Rates, kinetic dominance and device efficiencies require
spin–orbit and nonadiabatic coupling evaluations and are outside this task's scope (see §7).

---

## 2. Computational protocol (action sequence, software, parameters)

All work ran as managed jobs (typed Actions, native jobs, or authored Python in a declared runtime). 34 engine
starts are recorded; every failure was diagnosed from retained logs and repaired.

| Stage | Software / backend | Method and key settings | Output |
|---|---|---|---|
| Structure build | RDKit (core runtime), `code/build_structures.py` | ETKDGv3 embedding (randomSeed = 12648430) + MMFF94s relaxation; atoms kept in identity-JSON order | `outputs/structures/*_etkdg.xyz`, `fragment_map.json` |
| Conformer search | CREST (xtb-bleed), GFN2-xTB, 8 cores each | `generate_conformer_ensemble` Action; lowest conformer selected per molecule (`code/extract_conformers.py`) | `outputs/structures/*_xtbmin.xyz`, `conformer_summary.json` |
| S0 geometry optimization | Gaussian 16 C.01 (`optimize_geometry`, 12 cores each) | B3LYP/Def2SVP, `EmpiricalDispersion=GD3BJ`, SCF Tight, opt Tight, ≤200 steps, charge 0 / multiplicity 1 | optimized AtomicStructure artifacts (`art_…`) |
| Vertical state maps | Gaussian 16 C.01 (`calculate_excited_states`, 12 cores each) | CAM-B3LYP/Def2TZVP, TD-SCF, 12 singlet + 12 triplet roots, SCF Tight, at each molecule's own S0 minimum | 8 `ExcitedStateResult` artifacts |
| Fragment/CT/NTO analysis | PySCF 2.13.1 (quantum runtime), `code/fragment_analysis_single.py`, 12 cores each | CAM-B3LYP/def2-SVP TDDFT (TDA fallback per block), 12 roots/manifold; normalized Mulliken fragment decomposition ω_AB + NTOs from SVD of X+Y | `outputs/analysis/fragment_{ph,na,an,py}.json` |
| Consolidation | Python/numpy, `code/consolidate.py` | merges the maps, derives gaps, near-S1 candidates (window ±0.30 eV), torsions | `outputs/analysis/consolidated_states.json`, `state_table.csv` |

Electronic structure is computed at 0 K (no thermal corrections, no finite-temperature sampling). The THF,
1×10⁻⁵ mol/L conditions quoted in the task context are experimental context and were **not** modeled: all
calculations are isolated-molecule (gas-phase) calculations.

**Fragment decomposition (stated normalization).** For each state the transition vector Ω = X + Y (full TDDFT;
X when the TDA fallback was used) is renormalized so that Σ_ia Ω_ia² = 1. Mulliken gross populations p_j^A
assign every molecular orbital to the three fragments (Σ_A p_j^A = 1; every atom mapped exactly once —
hydrogens inherit their bonded heavy atom's fragment, `outputs/structures/fragment_map.json`). The
fragment contribution is ω_AB = Σ_ia Ω_ia² p_i^A p_a^B; the 3×3 matrix Σ_AB ω_AB = 1 exactly. Diagonal blocks
are local-excitation (LE) terms; off-diagonal blocks are hole(A)→electron(B) charge-transfer (CT) terms.
Natural transition orbitals come from the SVD of Ω (NTO weights = singular values², normalized).

**Cross-validation.** The PySCF analysis (def2-SVP) reproduces the Gaussian production maps (def2-TZVP) with the
same state ordering and energies within 0.02–0.18 eV (e.g. An-mP S1 3.463 vs 3.369 eV; Py-mP T1 1.785 vs
1.810 eV), so the spatial decomposition refers to the same physical states as the reported energies. The solver
used per spin block is recorded (Ph-mP triplets used the TDA fallback after the TDDFT Davidson solver failed to
converge all 12 roots; Na/An/Py used full TDDFT in both manifolds).

---

## 3. Results

### 3.1 Vertical state maps (Gaussian CAM-B3LYP/def2-TZVP, at each molecule's S0 minimum)

| Molecule | S1 / eV (f) | S2 / eV (f) | S3 / eV (f) | T1 / eV | T2 / eV | T3 / eV | ΔE(S1−T1) / eV | core–bridge–appendage torsion |
|---|---|---|---|---|---|---|---|---|
| Ph-mP | 3.859 (0.948) | 4.072 (0.118) | 4.389 (0.149) | 2.492 | 2.813 | 3.359 | 1.367 | −117.4° |
| Na-mP | 3.880 (0.936) | 4.074 (0.121) | 4.330 (0.123) | 2.397 | 2.554 | 2.962 | 1.483 | −65.5° |
| An-mP | 3.369 (0.296) | 3.946 (0.008) | 3.953 (0.452) | 1.506 | 2.543 | 2.973 | 1.863 | −116.0° |
| Py-mP | 3.600 (1.134) | 3.836 (0.004) | 3.970 (0.220) | 1.810 | 2.532 | 2.926 | 1.790 | −62.2° |

All four S1 states are strongly allowed π–π* states (f = 0.30–1.13). The full 12+12 root tables are in
`outputs/analysis/state_table.csv` and `outputs/analysis/consolidated_states.json`.

### 3.2 Spatial character of S1 (normalized ω decomposition, PySCF CAM-B3LYP/def2-SVP)

| Molecule | LE fraction | CT fraction | Dominant CT channel | Dominant S1 NTO (weight, hole→electron) |
|---|---|---|---|---|
| Ph-mP | 0.611 | 0.389 | core→appended/biphenyl (0.308) | 0.86, core/biphenyl → biphenyl |
| Na-mP | 1.000 | 0.000 | — | 0.82, naphthyl/bridge → naphthyl/bridge |
| An-mP | 1.000 | 0.000 | — | 0.90, anthracenyl/bridge → anthracenyl/bridge |
| Py-mP | 1.000 | 0.000 | — | 0.81, pyrenyl/bridge → pyrenyl/bridge |

The mixed local/CT hypothesis is confirmed **only** for Ph-mP. In Na-, An- and Py-mP the entire low singlet and
triplet manifold (all 24 roots analyzed per molecule) is localized on the appended aromatic + bridge region with
no charge-transfer contribution: the larger PAHs host both the S1 and the whole low triplet spectrum by
themselves.

### 3.3 Higher triplets adjacent to S1 (the triplet→S1 account)

Triplet roots with |E(Tn) − E(S1)| ≤ 0.30 eV, all sharing S1's localization on the appended π system:

| Molecule | Near-S1 triplets (gap to S1 / eV) |
|---|---|
| Ph-mP | T6 (−0.204), T7 (−0.147), T8 (+0.225) — LE 0.81–0.84 with core→biphenyl CT 0.10–0.17 |
| Na-mP | T7 (−0.177), T8 (+0.075), T9 (+0.111), T10 (+0.205) — pure LE |
| An-mP | T4 (−0.207), **T5 (+0.012)**, T6 (+0.085), T7 (+0.192), T8 (+0.212) — pure LE |
| Py-mP | T4 (−0.219), T5 (−0.160), T6 (−0.138), T7 (−0.085), **T8 (−0.039)**, T9 (+0.042), T10 (+0.097), T11 (+0.133), T12 (+0.291) — pure LE |

An-mP T5 and Py-mP T8 are essentially degenerate with S1. Because these states are both near-degenerate with S1
and localized on the same π fragment (for Ph-mP, also the same mixed LE/CT family), internal conversion
Tn→S1 is symmetry-allowed and electronically facile. After intersystem crossing populates the triplet manifold
(T2–T5 region, 2.4–3.5 eV), relaxation along the dense triplet ladder can deliver population to these
near-degenerate triplets and hence to S1 — an electronic account for triplet-to-singlet conversion that does not
require bridging the large T1→S1 gap. T1 itself (pure appended-π character, 1.37–1.86 eV below S1) is not a
plausible thermal gateway.

*What the evidence does **not** establish:* rates or kinetic dominance. That would need explicit spin–orbit
coupling, nonadiabatic coupling vectors and excited-state dynamics, which are outside the task scope; the root
index of the "active" triplet differs between molecules (T6–T8 in Ph, T7–T10 in Na, T4–T8 in An, T4–T12 in Py)
and should be tracked by character, as done here, not by a shared root number.

### 3.4 Effect of aromatic substitution

* The appended group is the chromophore in every case: S1 follows the PAH's own lowest transition
  (biphenyl ≈ naphthalene-type S1 near 3.86–3.88 eV; pyrene 3.60 eV; anthracene 3.37 eV).
* Enlarging the PAH stabilizes T1 much more than S1 (T1: 2.492 → 2.397 → 1.506 → 1.810 eV), so the S1–T1 gap
  increases from 1.367 eV (Ph) to 1.483 (Na), 1.863 (An) and 1.790 eV (Py). In these donor–acceptor terms the
  gap is controlled by the PAH's own singlet–triplet splitting, not by CT (CT appears only in Ph-mP).
* The near-S1 triplet density rises steeply with PAH size (3 → 4 → 5 → 9 states within ±0.30 eV), so the
  higher-triplet-to-S1 relaxation account becomes electronically *richer* for the larger appendages, while the
  mixed LE/CT mechanism available to Ph-mP disappears for the larger, more twisted chromophores
  (torsions −62° to −117°; see `consolidated_states.json`).

---

## 4. Intermediate results and evidence trail

| Step | Record | Key output |
|---|---|---|
| Build + fragment map | `rec_build` | `outputs/structures/build_summary.json`, `outputs/structures/fragment_map.json` (coverage 60/66/72/74 atoms) |
| CREST search | `rec_crest`, `rec_extract` | `outputs/structures/conformer_summary.json` (2–10 conformers, spreads 0.07–0.87 kcal/mol), `outputs/structures/*_xtbmin.xyz` |
| Optimizations | `rec_opt_*` | E = −1418.78490912 (Ph), −1572.33491503 (Na), −1725.88021463 (An), −1802.08020127 (Py) Eh |
| Singlet/triplet maps | `rec_es_*` | 8 `ExcitedStateResult` artifacts (paths in `report/results.json`) |
| Fragment analysis | `rec_frag_*` | `outputs/execution_jobs/<job>/outputs/analysis/fragment_{ph,na,an,py}.json` |
| Consolidation | `rec_consol` | `outputs/analysis/consolidated_states.json`, `outputs/analysis/state_table.csv` |

Hashes (SHA256) for every cited artifact are recorded in `report/results.json` and
`outputs/analysis/artifact_hashes.json`.

## 5. Failed and superseded attempts (kept distinct from final claims)

* First CREST batch and first optimization batch were rejected in preflight (missing charge/spin declaration;
  dispersion keyword form `GD3BJ` vs required `EmpiricalDispersion=GD3BJ`) — repaired and re-run.
* The first structure build and conformer extraction crashed on code bugs (ETKDG attribute; ensemble parser) —
  repaired and re-run.
* An-mP optimization hit the 200-step limit (`partial_success`); restarting from that geometry converged
  immediately at Tight criteria with an unchanged energy, so the minimum is valid.
* The all-molecule PySCF fragment job was cancelled by a host restart mid-run; its incrementally saved Ph/Na
  results were superseded. The fragment map was also extended from heavy atoms only to **all atoms**
  (hydrogens inherit their bonded heavy atom's fragment; coverage 60/66/72/74 atoms) and all four analyses were
  re-run with the complete map. The correction is immaterial for these π states (e.g. Ph-mP S1 LE/CT changes by
  ≤0.003), as expected for π excitations with negligible hydrogen population.
* The first consolidation run crashed on a missing import and was re-run successfully.

## 6. Limitations

See `report/results.json` → `limitations`. In brief: single-reference TDDFT (~0.1–0.3 eV typical uncertainty);
Mulliken partitioning at def2-SVP for the spatial decomposition; TDA fallback in two spin blocks (recorded); one
conformer per molecule; gas-phase isolated-molecule limit; no SOC/NAC/rate calculations — the triplet→S1 account
is an electronic-feasibility statement, not a kinetic one.

## 7. Conclusion

Triplet excitation reaches S1 through the **higher triplet states that sit within ~0.3 eV of S1 and share its
appended-π localization** (for Ph-mP, its mixed local/CT character); T1 is too far below S1 (1.37–1.86 eV) to be
the gateway. Aromatic substitution acts by choosing the chromophore and its state density: phenyl keeps core
participation (mixed LE/CT) with 3 near-S1 triplets, while naphthalene, anthracene and pyrene confine all low
states to the appendage, lower T1 preferentially (gap grows to 1.79–1.86 eV) and multiply the near-S1 triplet
manifold (up to 9 states for pyrene). All numbers above trace to the artifacts listed in `report/results.json`.
