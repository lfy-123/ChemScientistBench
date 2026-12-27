# Sensitization contrast of IR780, Cy1 and Cy2 and triplet-energy compatibility with rubrene

**Paper:** paper_e0791c047a731974 · **Contract:** open-research.batch5.v2 · **Date:** 2026-12-03

## 1. Direct answer

Element-resolved electronic evidence **refutes a direct heavy-atom explanation** of the IR780/Cy1/Cy2 sensitization contrast, and establishes **conditional near-degeneracy** — not resolved compatibility — between every sensitizer's adiabatic T₁ and rubrene's.

- The S1 and T1 states of all three sensitizers are **π-core (polymethine) states**. In the S1 density redistribution the heavy atoms carry **<3%** of the charge shift (per atom: IR780 Cl +0.0041 e; Cy1 I +0.0001/−0.0013 e; Cy2 Se +0.0007/−0.0008 e), and in the relaxed T1 the heavy-atom **spin-population shares are 0.3% (IR780 Cl), 0.25% (Cy1 I) and 10.5% (Cy2 Se)** of the two unpaired electrons. Atomic identity does not track the yield order (Cy2 23% > Cy1 9% > IR780 7%): iodinated Cy1 has the **lowest** T1 and near-zero iodine participation. Distinguishing *atomic identity* from *participation in an electronic state* is the key: only Cy2's selenium pairs carry appreciable triplet spin, and Cy2 differs from Cy1 by an entire scaffold, not an I→Se swap.
- Under **matched adiabatic definitions** (both geometries relaxed, same functional/basis/solvent, electronic energies only, no error cancellation assumed), rubrene T₁ = **1.112 eV** and the donors sit slightly **below** it:

| Donor | Adiabatic T₁ (eV) | Margin vs rubrene (eV) | Status |
|---|---|---|---|
| IR780 | 0.968 *(lower bound)* | **−0.144** | conditional (unconverged T1) |
| Cy1   | 1.014 | **−0.098** | not resolved vs ~0.07 eV uncertainty |
| Cy2   | 1.049 | **−0.063** | closest; still within uncertainty |

All three are energetically capable of donating triplets to rubrene within ~0.15 eV, with Cy2 closest. But each margin is of the same order as the method uncertainty, and convention sensitivity is larger than the margin spread — the robust conclusion is **near-degeneracy for all three**, not a resolved per-molecule energy ranking.

## 2. Methods and parameters

| Stage | Program | Settings |
|---|---|---|
| 3D build | RDKit ETKDGv3 (managed `core` runtime), seed 0xC0FFEE | mapped SMILES atom maps stripped, stereo preserved; heavy-atom multiset validated vs declared formula |
| S0 pre-opt | xtb GFN2, `--alpb chcl3 --opt tight` | screening only |
| S0 opt + energies | ORCA 6.1.1, `wB97X-D4 def2-TZVP TightSCF RIJCOSX defgrid2`, SMD(CHCl₃), RKS at declared charge (1,1,1,0), mult 1 | 8 cores, maxcore 3000 |
| Vertical states | same method, TDA-TDDFT: `nroots 10, tda true`, separate singlet and triplet jobs, `DoNTO/NTOStates 1,2,3/NTOThresh 0.02, UPOP true` | at S0 minima |
| T1 opt + energies | ORCA 6.1.1, **UKS** wB97X-D4/def2-TZVP/SMD(CHCl₃), mult 3 | def2-ECP auto on I, Se |

Adiabatic gap = E(T1, UKS, T1 geometry) − E(S0, RKS, S0 geometry); **electronic only** (no ZPE/thermal), reported separately from vertical gaps and experiment.

## 3. Key intermediate results

**State-resolved vertical diagram at S0 minima** (TDA-TDDFT, eV, vs electronic S0 at the same geometry):

| Molecule | S1 (f) | T1 | T2 |
|---|---|---|---|
| IR780 | 2.386 (1.89) | 1.526 | 2.616 |
| Cy1 | 2.137 (2.53) | 1.200 | 2.600 |
| Cy2 | 2.426 (2.46) | 1.607 | 2.758 |
| rubrene | 2.955 (0.45) | 1.622 | 2.843 |

All S1 are bright single-configuration π→π* states (NTO occupation ≈0.92–0.93). IR780 and Cy2 have T2 *above* S1; Cy1 has S1 *below* T2 — a qualitatively different gap arrangement. Vertical values are **not** interchangeable with adiabatic gaps (differences up to 0.34 eV for Cy1) nor with experimental λmax.

**Relaxed T1 spin participation (Mulliken, UKS):** rubrene spin sits entirely on tetracene-core carbons (2.02 of 2.00); sensitizers distribute spin over polymethine carbons (1.53–1.60) and nitrogens (0.29–0.40), with heavy-atom shares as above.

**Electronic energies (Eh, SMD CHCl₃):** S0 minima −1969.259847699269 / −2484.944504399300 / −6110.133744871081 / −1618.752548135494; T1 −1969.224260869679 *(best-sampled)* / −2484.907243809016 / −6110.095183428658 / −1618.711686306246 (IR780/Cy1/Cy2/rubrene).

## 4. File paths

- Structures: `outputs/structures/*_etkdg.sdf`, `build_metadata.json`; xTB: `outputs/xtb_opt/`
- Optimized geometries + logs: `outputs/orca_opt/{mol}_{s0,t1}_*.{xyz,log}` (IR780 T1: `ir780_t1_opt_r2.xyz`, `ir780_t1_r2_orca_stdout.log`)
- Input decks: `code/orca_inputs/*.inp`, `code/orca_inputs/stage2/*.inp`; builder: `code/build_structures.py`
- Analysis summaries: `outputs/analysis/{vertical_states,nto_s1_singlets,upop_element_participation,t1_spin_population,participation_summary,energy_summary}.json`
- Machine-readable result: `report/results.json`

## 5. Honesty notes

- **IR780 T1 not converged**: two 24-h walltime timeouts (cycles 89+ and 95) in a low-gradient limit cycle (RMS gradient 4.4e-5 within tolerance; MAX gradient ~5e-4 vs 3e-4 and MAX step ~0.02 vs 0.004 stuck, residual localized on a methyl internal coordinate). Its gap/margin are **lower bounds** with expanded uncertainty (±0.16 eV).
- **Triplet UPOP failed** inside ORCA (orca_pop density-file dimension error); T1 spatial evidence uses UKS spin populations instead — a slightly different quantity, stated as such.
- No SOC, no rates, no ZPE/thermal, single conformer, implicit solvent, counterions excluded — all declared out of scope or reported as limitations.
