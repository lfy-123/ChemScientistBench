# Triplet-to-S1 electronic accounts of the four Ph/Na/An/Py-mP phenanthroimidazole dyes

**Research question.** *How can triplet excitation connect to the lowest singlet excited state S1 in the four supplied molecules at the level of molecular electronic evidence, and how does aromatic substitution affect that account?*

**Direct answer.** In all four isolated molecules the bright S1 state is the dominant HOMO→LUMO ππ\* excitation localized on the phenanthro[9,10-d]imidazole core (PI), with the excited electron spilling onto the phenylene linker and the appended aryl. The lowest triplet T1 does **not** provide a thermally accessible bridge to S1 anywhere in the series: E(S1)−E(T1) = **0.86 eV (Ph), 0.85 eV (Na), 1.29 eV (An), 1.06 eV (Py)** at the S0 geometry — 33–50 × kT(298 K) = 0.026 eV. Instead, every molecule possesses a **higher, dark, PI-localized ππ\* triplet (T3–T5) that is vertically near-degenerate with S1 (gap 0.003–0.088 eV) and matches its spatial character** (fragment-overlap Ω ≥ 0.92). That near-degenerate pair is the molecular electronic doorway for triplet→S1 conversion. Aromatic substitution of the appended aryl (phenyl → naphthyl → anthracenyl → pyrenyl) **moves T1 off the core onto the aryl** (T1 = 2.63 / 2.58 / 1.76 / 2.04 eV; aryl hole population 0.04 / 0.64 / 0.97 / 0.94, tracking the free-aryl triplet energies), **increases the charge-transfer character of S1** (electron-on-aryl 0.17 / 0.44 / 0.91 / 0.75; Ω 0.78 / 0.57 / 0.70 / 0.40) and red-shifts it (3.49 / 3.43 / 3.05 / 3.10 eV), while leaving the S1-adjacent doorway triplet essentially in place. All vertical energies were reproduced by two independent codes to ≤ 0.003 eV (singlets) and ≤ 0.01 eV (triplets).

---

## 1. Molecules, notation and fragments

The four supplied identities (data/\*-mP_identity.json) share the 1-(4-methylphenyl)-2-aryl-1H-phenanthro[9,10-d]imidazole skeleton and differ only in the terminal appended aryl:

| id | formula | appended aryl (AR) | heavy atoms |
|---|---|---|---|
| Ph-mP | C34H24N2 | biphenyl-4-yl (phenylene + phenyl) | 36 |
| Na-mP | C38H26N2 | 4-(naphthalen-1-yl)phenyl | 40 |
| An-mP | C42H28N2 | 4-(anthracen-9-yl)phenyl | 44 |
| Py-mP | C44H28N2 | 4-(pyren-1-yl)phenyl | 46 |

For spatial analysis each molecule is partitioned into four fragments derived from the supplied bond graph (`outputs/structures/fragment_map.json`): **PI** = phenanthroimidazole core (17 heavy atoms + 8 H), **mP** = N-tolyl group (7 C + 7 H), **LNK** = phenylene linker (6 C + 4 H), **AR** = terminal aryl (6/10/14/16 C). Atom order in every geometry file equals the identity `atom_id` order (verified programmatically).

## 2. Computational protocol (all steps managed jobs)

| stage | software / backend | method and key settings | result |
|---|---|---|---|
| 3D structure | RDKit (core runtime) | ETKDGv3, 25 conformers, seed 42; MMFF94 optimization; atoms ordered by identity atom_id | `outputs/structures/*-mP_rdkit.xyz` |
| pre-optimization | xTB (GFN2-xTB) | `--gfn 2 --opt tight`, charge 0 | converged ×4 |
| S0 reference geometry | ORCA 6.1.1 (r²SCAN-3c) | Opt Tight, max 250 steps, charge 0, multiplicity 1; energies −1419.315137 / −1572.923233 / −1726.526728 / −1802.758840 Eh | `outputs/structures/*-mP_s0.xyz` |
| vertical states + character | PySCF 2.13.1 (quantum runtime) | full TDDFT; **B3LYP/def2-SVP (8 roots), CAM-B3LYP/def2-SVP (8 roots), B3LYP/def2-TZVP (6 roots)**; density-fitted RKS, SCF conv 1e-9; NTOs via SVD of X+Y; Mulliken fragment populations of hole/electron; 12 threads, 48 GB per job | `outputs/tddft/*_tddft_results.json` |
| independent cross-check (singlets) | ORCA 6.1.1 via `calculate_excited_states` Action | TDDFT B3LYP/def2-SVP, 8 singlet roots, tolerances 1e-6 | `outputs/orca_singlets/*_singlets.json` |
| independent cross-check (triplets) | ORCA 6.1.1 native decks (`code/orca_triplet_*.inp`) | TDDFT B3LYP/def2-SVP, 8 triplet roots, TDA false, DoNTO true; TightSCF; 8 cores | `outputs/orca_triplets/*_tddft_triplets.log` |
| secondary check | ORCA 6.1.1 TDA | same, TDA true | `outputs/orca_triplets/*_tda_triplets.log` |
| assembly | Python (core runtime) | Ω descriptor, cross-code deltas | `outputs/analysis/master_comparison.json`, `summary_table.csv` |

Charge 0 / multiplicity 1 was declared on every job (strict electronic-state policy). The THF 1e-5 mol/L measurements mentioned in the context are solution conditions and were deliberately **not** modelled (isolated-molecule scope).

## 3. Vertical state evidence at the common S0 geometry

Reference method: PySCF TDDFT B3LYP/def2-SVP (energies in eV; f = oscillator strength; Ω = cosine between the fragment-resolved hole and electron population vectors over [PI, mP, LNK, AR]; 1 ≈ locally excited, 0 ≈ full charge separation).

| molecule | S1 (f, character) | T1 (character) | T2 | T3 | T4 | T5 | ΔE(S1−T1) | nearest triplet to S1 (gap) |
|---|---|---|---|---|---|---|---|---|
| Ph-mP | 3.492 (0.765; PI ππ\*, Ω 0.78) | 2.633 (LE-PI, Ω 0.99) | 3.005 | 3.300 | 3.427 | — | 0.860 | **T4, 0.065 eV** (LE-PI) |
| Na-mP | 3.432 (0.647; PI→AR, Ω 0.57) | 2.578 (LE-naphthyl, Ω 1.00) | 2.732 | 3.086 | 3.308 | 3.511 | 0.855 | **T5, 0.079 eV** (LE-PI) |
| An-mP | 3.053 (0.243; PI→AR CT, Ω 0.70) | 1.759 (LE-anthracenyl, Ω 1.00) | 2.696 | 3.055 | 3.220 | — | 1.294 | **T3, 0.0027 eV** (LE-PI) |
| Py-mP | 3.103 (0.632; PI→AR CT, Ω 0.40) | 2.038 (LE-pyrenyl, Ω 1.00) | 2.655 | 3.015 | 3.304 | — | 1.065 | **T3, 0.088 eV** (LE-PI) |

Full state tables (8 roots per spin, all three method blocks, per-state NTO weights, hole/electron fragment populations, Ω): `outputs/analysis/master_comparison.json` and `outputs/analysis/summary_table.csv`.

**Independent-code validation.** ORCA 6.1.1 TDDFT at the same geometries reproduces every PySCF singlet within **0.003 eV** (e.g. Ph S1 3.4919 vs 3.4924 eV; f 0.765 vs 0.765) and every triplet within **0.01 eV** (Ph T1 2.626 vs 2.633 eV; An T1 1.752 vs 1.759 eV), including the dominant-transition weights (ORCA HOMO→LUMO weight 0.961 vs PySCF NTO weight 0.959 for Ph S1). The TDA variant upshifts triplets by ~0.1–0.2 eV without changing ordering or character. Method spread over {B3LYP/SVP, CAM-B3LYP/SVP, B3LYP/TZVP, ORCA B3LYP/SVP}: T1 ≤ 0.24 eV; S1 ≤ 0.64 eV (the spread is dominated by the CAM-B3LYP CT correction, reported openly).

## 4. The triplet-to-S1 account

1. **Direct T1→S1 is not the channel.** T1 lies 0.85–1.29 eV below S1 in all four molecules. Even granting the largest CAM-B3LYP correction, the gap never approaches kT; for Na/An/Py T1 is localized on the appended aryl while S1 is core-centered, so the two states also differ spatially.
2. **The doorway is a near-degenerate PI-localized triplet.** In each molecule the triplet manifold contains a state with the same PI-centered ππ\* character as S1 (Ω 0.92–1.00, leading NTO weight 0.47–0.90) placed at the S1 energy within 0.0027 eV (An), 0.065 eV (Ph), 0.079 eV (Na) and 0.088 eV (Py). Energy degeneracy plus character matching is exactly the electronic prerequisite for efficient triplet→singlet conversion of the "hot" triplet; the small gaps for An and Py are comparable to kT·few at device temperatures. This is an electronic-structure statement — no rate, spin–orbit coupling or kinetic dominance is claimed (out of scope).
3. **Why S1 and T3/T4 can mix while T1 cannot:** S1 and the PI-localized triplets share the same spatial hole/electron distribution (both on PI, Ω ≥ 0.92), so their coupling is symmetry- and spacing-allowed; T1 (aryl-localized for Na/An/Py) is separated by >1 eV and, for An/Py, by fragment identity.

## 5. Effect of aromatic substitution

With the appended aryl enlarged Ph → Na → An → Py:

* **T1 migrates onto the aryl.** T1 hole population on AR: 0.04 → 0.64 → 0.97 → 0.94; E(T1) = 2.633 → 2.578 → 1.759 → 2.038 eV, following the free-aryl triplet energies (naphthalene ≈ 2.6 eV, anthracene ≈ 1.8 eV, pyrene ≈ 2.1 eV). The S1–T1 gap consequently *grows* (0.86 → 0.85 → 1.29 → 1.06 eV): substitution does **not** bring T1 to S1.
* **S1 gains charge-transfer character and red-shifts.** S1 electron population on AR: 0.17 → 0.44 → 0.91 → 0.75; Ω 0.78 → 0.57 → 0.70 → 0.40; S1 = 3.492 → 3.432 → 3.053 → 3.103 eV; LUMO drops from −1.46 to −1.89 eV as the aryl π\* enters. The S1 oscillator strength drops most for An (0.243 vs 0.63–0.77 elsewhere), consistent with its strongest CT admixture.
* **The doorway triplet is substitution-tolerant.** A PI-localized triplet (T3–T5) remains within 0.09 eV of S1 in every molecule, so the near-degenerate triplet→S1 account survives the whole substitution series; what substitution changes is *which* triplet is the lowest one (core → aryl), not the existence of the S1-adjacent doorway.

These are state-level electronic statements supported by energies, oscillator strengths, NTO weights and fragment populations; they are not rate or efficiency predictions.

## 6. Failures, interruptions and their resolution

* Four early structure-generation runs failed on graph-analysis assertions (ring deduplication, exocyclic methyl ring, explicit-H handling) — fixed; final run `gen-structures-v5` validated formulas and fragment sizes.
* The first xTB batch was rejected at preflight (no declared charge); resubmitted with `method_spec.charge`/`unpaired_electrons`.
* The first native ORCA triplet decks failed with `INPUT ERROR` (ORCA 6.1 removed the `TDDFT` simple keyword and uses `DoNTO`); decks were rewritten (`%tddft` block, `DoNTO true`, later `TDA false`) and ran to normal termination.
* An infrastructure interruption cancelled the first PySCF TDDFT batch and left four ORCA Action results undelivered. All completed stages were preserved; the TDDFT stage was re-run with incremental per-block checkpointing and reproduced the lost run's printed values exactly (e.g. Na CAM-B3LYP S1 4.003 eV in both).
* An AO-overlap-based hole/electron overlap descriptor (Λ) was found to be identically zero by construction (NTO hole and electron spaces are orthogonal) and was replaced by the explicitly defined fragment-population cosine Ω.

## 7. Limitations

* One low-energy conformer per molecule (ETKDGv3/MMFF94 → xTB → r²SCAN-3c); no frequency verification of the minima; conformer choice can shift vertical energies by ~0.05–0.2 eV.
* Mulliken-partitioned fragment populations are basis-dependent in detail; the LE/CT contrasts (Ω) they support are large and consistent across functionals and codes.
* B3LYP understates CT excitation energies relative to range-separated hybrids; CAM-B3LYP (reported) raises S1 by ~0.3–0.6 eV and enhances CT character without changing state ordering or the doorway account.
* Vertical states only; adiabatic gaps, spin–orbit couplings, conformer ensembles, solvent/solid-state effects, rates and efficiencies are outside the requested scope and were not computed.

## 8. Evidence index

* Structures and fragments: `outputs/structures/Ph-mP_rdkit.xyz`, `Na-mP_rdkit.xyz`, `An-mP_rdkit.xyz`, `Py-mP_rdkit.xyz`, `*-mP_s0.xyz`, `fragment_map.json`, `gen_summary.json`
* PySCF TDDFT (states, f, NTO, fragment populations; 3 method blocks): `outputs/tddft/*_tddft_results.json`, `*_states_table.csv`
* ORCA cross-checks: `outputs/orca_singlets/*_singlets.json`, `outputs/orca_triplets/*_tddft_triplets.log`, `*_tda_triplets.log`; native decks `code/orca_triplet_*.inp`
* Analysis: `outputs/analysis/master_comparison.json`, `outputs/analysis/summary_table.csv`; programs `code/gen_structures.py`, `code/xyz_from_artifact.py`, `code/tddft_analysis.py`, `code/assemble_analysis.py`
* Structured record: `report/results.json` (28 quantities, 40 artifacts with SHA-256, 16 calculation records including all failed/superseded attempts)
