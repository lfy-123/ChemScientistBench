# Initial oxidation of N,N-dimethylaniline by the side-on [FeIII(O2)(12-TMC)]+ complex

## 1. Direct answer

**On the balanced reference of one complete Fe(III)-peroxo oxidant plus one
complete DMA (67 atoms, total charge +1, sextet throughout), the energetically
supported initial mechanism is direct hydrogen-atom abstraction of an N-methyl
C-H bond by the intact side-on peroxo unit.** The hydrogen-transferred state
reached that way lies **+10.25 kcal/mol** (TPSSh/def2-SVP/CPCM(TFE)) and
**+8.27 kcal/mol** (matched TPSSh/def2-TZVPP/CPCM(TFE)) above the common RC2
reference. The *same* hydrogen-transferred state reached after O-O cleavage
lies **+19.45 kcal/mol** (SVP) and **+13.99 kcal/mol** (TZVPP), i.e. the
cleavage-first route costs an additional **+9.20 kcal/mol** (SVP) and
**+5.72 kcal/mol** (TZVPP) for the same chemical event.

The direct abstraction step has a **validated first-order transition state**:
the climbing-image NEB-TS search converged to a minimum-energy path (all four
CI-NEB convergence criteria satisfied) whose climbing image carries exactly
**one** imaginary vibrational mode (-1658.27 cm-1). The electronic activation
energy from the preceding minimum (the optimised encounter reference optRC2) is
**+28.69 kcal/mol** (SVP) and **+30.31 kcal/mol** (TZVPP); the ORCA
thermochemistry at 298.15 K gives **+26.93 kcal/mol** of activation free energy
from the same reference. No barrier is quoted for the O-O cleavage route,
because no saddle was converged there.

The oxidant's reactive behaviour is that of a **high-spin hydrogen-atom
abstractor**: the Mulliken spin of the DMA fragment grows from 0.0015 at the
encounter reference to 0.9555 in the H-transfer product while the peroxo spin
falls from 0.8595 to 0.1903, and the DMA fragment acquires a positive charge
(+0.2757). O-O cleavage itself produces an **Fe(III)/oxo-oxyl-type** state
(O1 spin 1.1129, O2 0.5924, Fe 3.0721 at O1-O2 = 3.00 A), not a dioxyl, and it
does **not** oxidise DMA (DMA fragment spin stays 0.0264).

The initial oxidised-substrate outcome is a **local oxygenated adduct, not the
released fragments**: the distal oxygen O2 is bonded to the DMA N-methyl carbon
(1.408 A, Mayer bond order 1.0909) and carries the transferred hydrogen
(O2-H 1.012 A, Mayer 0.7862), the proximal oxygen O1 remains a terminal
Fe-bound oxo (Fe-O1 1.719 A, Mayer 1.6188) with Fe-O2 opened to 3.729 A
(Mayer 0.1409), and the N-C bond of DMA is intact (Mayer 0.9941, tetrahedral
N-methyl carbon). This adduct is strongly downhill: **-60.38 kcal/mol** (SVP)
and **-61.06 kcal/mol** (TZVPP) relative to RC2, and **-66.44 kcal/mol** in
Gibbs free energy relative to the H-transfer product (298.15 K).

## 2. Action sequence, software backend, method and conditions

### 2.1 Software backends

| Layer | Software | Use |
|---|---|---|
| Native scientific layer | ORCA 6.1.1 (`submit_native_job`, executable `orca`, `arguments: ["input.inp"]`) | all geometry optimisations, constrained scans, frequency jobs, single points and the NEB-TS path search |
| Programmable analysis layer | Python, managed runtime `core` (`submit_analysis_program`) | geometry assembly, log parsing, energy bookkeeping, fragment/spin analysis, thermochemistry summary, SHA-256 manifest, report assembly |

No numerical fitting, statistics or plotting was done outside the managed
analysis layer.

### 2.2 Chemical model and states

* **Oxidant**: the supplied 47-atom side-on Fe(III)-peroxo complex
  (C12H28FeN4O2+) with the complete 1,4,7,10-tetramethyl-1,4,7,10-
  tetraazacyclododecane ligand. `data/iron_peroxo.xyz`.
* **Substrate**: the supplied 20-atom N,N-dimethylaniline (CN(C)c1ccccc1),
  neutral singlet. `data/dma.xyz`.
* **Combined system**: 67 atoms, **total charge +1**, all nuclei retained in
  every structure.
* **Electronic state**: unrestricted sextet (multiplicity 6, UKS) everywhere,
  consistent with the experimental S = 5/2 starting oxidant. Every analysed
  structure has total Mulliken charge +1 and total Mulliken spin 5; `<S**2>`
  lies between 8.7603 and 9.7593 against the ideal sextet value 8.75, the
  larger deviations occurring only in the rigid O-O-stretched single points
  (see §6).
* **Encounter geometry**: the oxidant and DMA were assembled by the agent
  (`code/build_encounter_v2.py`) into a linear Fe-O1···H-C(methyl) arrangement
  (O1-H = 1.93 A, O1-H-C = 180 deg). Its rigid single point is the common
  reference **RC2** of every branch comparison in this report, so that each
  compared entry contains exactly one oxidant and one DMA. Activation energies
  are quoted from the *preceding minimum* of the same branch (the optimised
  encounter reference optRC2), as required by the method guide; the two
  references are distinguished explicitly wherever a number is given.

### 2.3 Method and key parameters

| Stage | Method |
|---|---|
| Geometries, scans, paths, frequencies | Unrestricted TPSSh/def2-SVP with RIJCOSX, TightSCF, CPCM(trifluoroethanol), charge +1, multiplicity 6 |
| Matched single points | TPSSh/def2-TZVPP with the same CPCM solvent, on each computed geometry |
| Path search | ORCA `NEB-TS` with 9 images (7 interpolated), linear interpolation, climbing image, between the optimised encounter reference and the optimised H-transfer product |
| Continuum | CPCM, epsilon = 26.726, refractive index 1.29070 (pure TFE) |
| SCF control | `%scf MaxIter 600`, `%pal nprocs 3` (2 for some TZVPP jobs, 7 for the NEB and TS jobs, 12 for the TZVPP/frequency jobs of the saddle), `%maxcore 2000-3000` |
| Post-processing | Mulliken charges and spin populations (`%output Print[P_Mulliken]`), Mayer bond orders (`Print[P_BondOrder_M]`, `Print[P_Mayer]`) |
| Energies | **Electronic energies including the continuum contribution; no D3, no ZPE and no thermal term** are added to the profile. Thermal quantities are reported separately in §5. |

### 2.4 Solvent and temperature: experimental facts versus modelling assumptions

* **Experimental context (fact)**: 0.50 mM oxidant, 10 mM DMA in
  trifluoroethanol/methanol (1:1 v/v) at 213 K; N-methylaniline and
  formaldehyde are the eventual observed products.
* **Modelling assumption**: a *pure* TFE CPCM continuum is used as a model of
  that 1:1 mixture. It is not an explicit mixture and it is not an
  experimental fact.
* **Modelling assumption**: the profile is electronic. The only thermal
  numbers are the ORCA thermochemistry at 298.15 K (1 atm ideal gas), which is
  **not** the 213 K experimental temperature. No rate law or experimental
  timescale is derived.

## 3. Intermediate tool results and the computed evidence

### 3.1 The two competing initiation branches on one reference

Relaxed (bond-constrained) profiles, electronic energy relative to RC2 in
kcal/mol. "A" is direct C-H abstraction by the intact peroxo (constraint
O1-H), "B" is O-O activation/cleavage (constraint O1-O2).

| Branch A, O1-H (A) | DeltaE vs RC2 (SVP) | DeltaE vs RC2 (TZVPP) | Branch B, O1-O2 (A) | DeltaE vs RC2 (SVP) | DeltaE vs RC2 (TZVPP) |
|---|---|---|---|---|---|
| 1.95 | -11.20 | -12.63 | 1.60 | -8.01 | -10.86 |
| 1.85 | -10.07 | -11.37 | 1.90 | -6.54 | -10.96 |
| 1.75 | -8.70 | -9.88 | 2.20 | -14.42 | -17.67 |
| 1.65 | -6.28 | -7.39 | 2.50 | -11.01 | -13.94 |
| 1.55 | -2.95 | -4.18 | 3.00 | +7.86 | +4.93 |
| 1.45 | +1.61 | +0.28 | 3.30 | +22.25 | +19.24 |
| 1.35 | +6.98 | +6.30 | 3.60 | +19.45 | +13.99 |
| 1.25 | +11.86 | +11.52 | | | |
| 1.15 | +13.51 | +12.61 | | | |
| 1.10 | +12.39 | +11.09 | | | |
| 1.05 | +10.96 | +9.33 | | | |

Local increments `DeltaE_local = E(i) - E(preceding point of the same branch)`
(SVP): branch A rises monotonically to +5.37 kcal/mol in the 1.45 -> 1.35 A
step and then falls again (-1.12, -1.43 kcal/mol) as the O-H bond completes;
branch B has its largest step at 2.50 -> 3.00 A (+18.87 kcal/mol), i.e. the
cost of fully separating the two oxygens. Both branches are reproduced at the
matched higher level with the same ordering and nearly the same numbers.

Endpoint products (unconstrained optimisations, DeltaE vs the reference of the
same level):

| Species | SVP | TZVPP |
|---|---|---|
| optimised encounter reference (optRC2) | -13.23 | -15.19 |
| H-transfer product, intact peroxo (optP1b) | +10.25 | +8.27 |
| post-cleavage hydrogen-transferred state (relaxB_3p60) | +19.45 | +13.99 |
| oxygen-rebound product (optP2b) | -60.38 | -61.06 |

Arithmetic of the route penalty (SVP, Hartree differences converted with
1 hartree = 627.5094740631 kcal/mol):

```
E(optP1b)       = -2472.422904494268 Eh   (outputs/logs/optP1b.log)
E(relaxB_3p60)  = -2472.408247207237 Eh   (outputs/logs/relaxB_3p60.log)
E_RC2(SVP)      = -2472.439241731716 Eh   (outputs/logs/v2_rc2.log)
DeltaE(optP1b)      = (-2472.422904494268 + 2472.439241731716) x 627.5094740631 = +10.25 kcal/mol
DeltaE(relaxB_3p60) = (-2472.408247207237 + 2472.439241731716) x 627.5094740631 = +19.45 kcal/mol
route penalty      = +19.45 - (+10.25) = +9.20 kcal/mol (SVP)
                    = +13.99 - (+8.27)  = +5.72 kcal/mol (TZVPP)
```

### 3.2 The validated transition state of the direct H-abstraction step

The climbing-image NEB-TS run (job `job_67f560b444d84fc587edeb53191b9c13`,
9 images between `relaxed_optRC2.xyz` and `relaxed_optP1b.xyz`) **converged**
to a minimum-energy path after 49 iterations; the printed convergence table is

```
RMS(Fp)    0.0008123456   tol 0.0100000000   YES
MAX(|Fp|)  0.0187647105   tol 0.0200000000   YES
RMS(FCI)   0.0003863340   tol 0.0010000000   YES
MAX(|FCI|) 0.0019417217   tol 0.0020000000   YES
```

and ORCA printed "THE NEB OPTIMIZATION HAS CONVERGED". The converged path
summary (energies relative to the reactant endpoint of the path) is

| Image | path distance (A) | E (Eh) | dE (kcal/mol) |
|---|---|---|---|
| 0 | 0.000 | -2472.46033 | 0.00 |
| 1 | 1.308 | -2472.46016 | 0.11 |
| 2 | 2.809 | -2472.45985 | 0.30 |
| 3 | 4.618 | -2472.45914 | 0.74 |
| 4 | 6.507 | -2472.45781 | 1.58 |
| 5 | 7.968 | -2472.42361 | 23.04 |
| **6 (CI)** | **8.147** | **-2472.41461** | **28.69** |
| 7 | 8.471 | -2472.42138 | 24.44 |
| 8 | 9.623 | -2472.42289 | 23.49 |

The climbing image was re-analysed with an **independent analytic frequency
job** (`outputs/logs/freq_neb_ci.log`): it has exactly **one** imaginary
vibrational mode (-1658.27 cm-1) and all other modes are real, which is the
criterion for a first-order saddle. Its geometry is the expected linear
three-centre H-transfer arrangement: O1-H 1.202 A, C-H 1.394 A, O1-H-C
166.7 deg, Fe-O1 2.544 A, O1-O2 1.434 A. The Mayer bond orders at the saddle
show the bond being broken and the bond being formed in the same structure
(C-H 0.4522, O1-H 0.5247, Fe-O1 0.1577, O1-O2 0.9330).

Arithmetic of the activation energy (SVP; the reference is the *preceding
minimum* optRC2, not the rigid RC2):

```
E(TS, CI-NEB) = -2472.414609628098 Eh   (outputs/logs/freq_neb_ci.log)
E(optRC2)     = -2472.460331255181 Eh   (outputs/logs/optRC2.log)
DeltaE‡_local = (-2472.414609628098 + 2472.460331255181) x 627.5094740631
              = +28.69 kcal/mol            (electronic, TPSSh/def2-SVP/CPCM(TFE))

E(TZVPP on the same saddle) = -2473.880411671459 Eh  (outputs/logs/v2_tzvpp_neb_ci.log)
E(TZVPP optRC2)             = -2473.928715663369 Eh  (outputs/logs/v2_tzvpp_optRC2.log)
DeltaE‡_local (TZVPP)       = +30.31 kcal/mol
```

With the ORCA thermochemistry at 298.15 K the same quantity is **+26.93
kcal/mol** of activation free energy from optRC2 and **+2.83 kcal/mol**
relative to the H-transfer product (298.15 K, 1 atm ideal gas standard state);
this is not the 213 K experimental quantity and no rate constant is derived.

Two earlier eigenvector-following (`OptTS`) runs of the same step (jobs
`job_bcd6c5db0206431c850203fa6391964e`, `job_258b0fa96152470eb907b1d12b4cd489`)
did not converge and were cancelled; the CI-NEB search replaced them. An
eigenvector-following search on the *O-O cleavage* coordinate (job
`job_223cf589a0d5455b8d359c2685427d92`) was stopped after 100 geometry cycles
without converging (its last printed TS-mode eigenvalue is +0.00032788
Eh/bohr^2, i.e. positive), so **no barrier is quoted for branch B**.

### 3.3 Why the oxidant can oxidise DMA: computed electronic evidence

Spin and charge transfer along branch A (Mulliken, DMA fragment = atoms
47-66):

| Structure | DMA spin | peroxo O1+O2 spin | DMA fragment charge | Fe spin |
|---|---|---|---|---|
| optRC2 (encounter) | 0.0015 | 0.8595 | -0.0138 | 3.9402 |
| relaxA_1p45 | 0.0215 | 0.7585 | -0.0487 | 3.9922 |
| relaxA_1p35 | 0.1898 | 0.7203 | +0.0476 | 3.9081 |
| relaxA_1p25 | 0.4196 | 0.6124 | +0.1845 | 3.8246 |
| relaxA_1p15 | 0.7608 | 0.3856 | +0.3411 | 3.7377 |
| TS (CI-NEB climbing image) | 0.6520 | 0.4892 | +0.2975 | 3.7406 |
| optP1b (H-transfer product) | 0.9555 | 0.1903 | +0.2757 | 3.7348 |

The bond change is the mirror image: the Mayer bond order of the transferred
C-H bond collapses from 0.9598 (optRC2) to 0.1193 (optP1b) while the O1-H
bond order grows from 0.0900 to 0.8543 and the N-C bond order rises from 0.9915
to 1.2496 (sp2 radical cation). The Fe-O1 bond is simultaneously broken
(Mayer 0.8551 -> 0.1497, 1.942 -> 2.502 A) and the peroxo unit becomes an
Fe-bound hydroperoxide. **This is the physical origin of the reactivity:** the
terminal oxygen of the high-spin Fe(III)-peroxo unit is a sufficiently strong
H-atom acceptor that a single N-methyl C-H bond of DMA can be cleaved
homolytically, with the spin and the positive charge following the hydrogen
onto the substrate.

Along branch B the same story does *not* happen: the DMA fragment spin stays
between 0.0009 and 0.0431 for every O-O separation from 1.60 to 3.30 A.

### 3.4 What O-O cleavage does to the oxidant (oxo/oxyl tested, not assumed)

| O1-O2 (A) | DeltaE vs RC2 (SVP) | Fe spin | O1 spin | O2 spin | DMA spin | Mayer Fe-O2 | Mayer Fe-O1 |
|---|---|---|---|---|---|---|---|
| 1.60 | -8.01 | 4.0592 | 0.3343 | 0.3433 | 0.0014 | 0.9527 | 0.9082 |
| 1.90 | -6.54 | 3.1145 | 0.8354 | 0.8444 | -0.0029 | 1.4523 | 1.3996 |
| 2.20 | -14.42 | 3.0270 | 0.8795 | 0.8806 | 0.0009 | 1.4605 | 1.4659 |
| 2.50 | -11.01 | 2.9926 | 0.8814 | 0.8667 | 0.0431 | 1.4746 | 1.4140 |
| 3.00 | +7.86 | 3.0721 | 1.1129 | 0.5924 | 0.0264 | 1.7682 | 0.9368 |
| 3.30 | +22.25 | 3.0819 | 1.1635 | 0.5577 | 0.0171 | 1.7918 | 0.7742 |

At full separation the spin is concentrated on **one** oxygen (O1 1.11) while
the other stays strongly Fe-bound (Fe-O2 Mayer 1.77, i.e. a terminal Fe(III)-oxo
and an oxyl): the cleaved state is an **oxo/oxyl** pair, not a dioxyl and not a
closed-shell dioxo. Crucially, in this state the substrate is untouched
(DMA spin ~0.03): O-O cleavage by itself does not oxidise DMA.

Two further optimisations of the cleaved branch were completed and confirm
this. A constrained H transfer at O1-H = 1.95 A started from the separated
O-O state (`cleaved_hat_1p95`, converged) stays an **unreacted** encounter of
the oxo/oxyl pair with the DMA methyl group: O1-O2 2.230 A, C-H 1.109 A,
Mayer C-H 0.9393, O1-H 0.0874, DMA fragment spin -0.0079 and charge -0.0292,
at -12.56 kcal/mol relative to RC2. The unconstrained optimisation of the same
cleaved branch (`cleaved_uncon`, converged) relaxes further to O1-O2 2.238 A
with Fe-O1 1.701 A (Mayer 1.4602), Fe-O2 1.703 A (Mayer 1.4708), the DMA
methyl group completely untouched (C-H 1.106 A, Mayer 0.9594, DMA spin 0.002)
at -14.33 kcal/mol relative to RC2. In other words, **on the O-O-cleaved
surface the hydrogen does not transfer to the substrate**: the oxo/oxyl pair
is a spectator of the substrate, and the H-transfer state reached after
cleavage (+19.45 kcal/mol) is a separate, higher-energy structure rather than
a continuation of the cleaved minimum.

### 3.5 The initial oxidised-substrate outcome and its bond/electronic signature

Constrained C(methyl)-O2 rebound scan from the optimised H-transfer product
(SVP, DeltaE vs RC2):

| C(methyl)-O2 (A) | DeltaE vs RC2 | Fe-O1 (A) | O1-H60 (A) | C54-H60 (A) | DMA spin | O1-O2 Mayer |
|---|---|---|---|---|---|---|
| 3.70 | +10.25 | 2.502 | 0.999 | 1.977 | 0.9555 | 0.9093 |
| 3.10 | +12.07 | 2.560 | 1.005 | 1.835 | 0.9449 | 0.9167 |
| 2.50 | -5.30 | 1.944 | 2.446 | 1.095 | 0.0086 | 0.9746 |
| 1.90 | -34.28 | 1.735 | 1.904 | 2.310 | 0.0681 | -0.0689 |
| optP2b (unconstrained) | -60.38 | 1.719 | 1.589 | 1.983 | 0.0036 | -0.0714 |

The unconstrained endpoint is a **frequency-validated minimum** (0 imaginary
modes) and its bonding differs qualitatively from the H-transfer product:

| Descriptor | H-transfer product (optP1b) | oxygen-rebound product (optP2b) |
|---|---|---|
| C(methyl)-O2 | 3.699 A (no bond) | 1.408 A, Mayer 1.0909 (new bond) |
| O2-H (transferred H) | 1.947 A, Mayer -0.0562 | 1.012 A, Mayer 0.7862 |
| O1-H (transferred H) | 0.999 A, Mayer 0.8543 | 1.589 A, Mayer 0.2102 |
| Fe-O1 | 2.502 A, Mayer 0.1497 | 1.719 A, Mayer 1.6188 (terminal oxo) |
| Fe-O2 | 1.911 A, Mayer 0.7908 | 3.729 A, Mayer 0.1409 (detached) |
| O1-O2 | 1.470 A, Mayer 0.9093 | 2.601 A, Mayer -0.0714 (broken) |
| N-C(methyl) | 1.383 A, Mayer 1.2496 | 1.452 A, Mayer 0.9941 (intact) |
| sum of the three N-C-H angles at the N-methyl carbon | 350.3 deg (planar, sp2) | 322.8 deg (tetrahedral, sp3) |
| DMA fragment spin / charge | 0.9555 / +0.2757 | 0.0036 / +0.3171 |
| peroxo fragment spin | 0.1903 | 0.6744 |
| Fe spin | 3.7348 | 4.0388 |

So the computed initial outcome is an **alpha-amino-ether (N-methylol-type)
adduct in which the oxygen that was distal in the peroxo unit is now bound to
the DMA N-methyl carbon and carries the transferred hydrogen, while the
proximal oxygen is a terminal Fe-bound oxo**. The DMA N-C bond is intact and
the N-methyl carbon is tetrahedral: this is *not* separated N-methylaniline
plus formaldehyde. The spin that was on the DMA radical cation in the
H-transfer product is now back on the Fe/oxo fragment (Fe 4.04, O1 0.66,
DMA 0.004), i.e. the rebound is a genuine intramolecular termination of the
radical, not a further oxidation step.

## 4. Paths to the relevant output files

| Content | Path |
|---|---|
| Final electronic-energy profile (91 structures, two levels) | `outputs/analysis/profile_final.json`, `outputs/analysis/profile_final.csv` |
| Branch spans, local increments, arithmetic, species geometry | `outputs/analysis/mechanism_summary.json` |
| Fragment-resolved charge/spin of the 10 key structures | `outputs/analysis/fragment_analysis.json` |
| Bond/planarity analysis of RC, P1b, P2b | `outputs/analysis/rebound_bond_analysis.json` |
| Thermochemistry of RC, P1b, P2b and the TS (298.15 K) | `outputs/analysis/thermo.json` |
| Frequency tabulation of all four frequency jobs | `outputs/analysis/frequencies_all.json` |
| NEB path-search record and convergence table | `outputs/analysis/neb_profile.json`, `outputs/neb/neb_ts_hat.NEB.log`, `outputs/neb/neb_ts_hat.stdout.log`, `outputs/neb/neb_im*.xyz`, `outputs/neb/neb_CI_converged.xyz` |
| Transition-state frequency validation (one imaginary mode) | `outputs/analysis/ts_frequency.json`, `outputs/logs/freq_neb_ci.log` |
| Matched TZVPP single point on the saddle | `outputs/logs/v2_tzvpp_neb_ci.log` |
| OptTS iterate record (unconverged) | `outputs/analysis/ts_guess_summary.json`, `outputs/logs/ts_hat_from_1p35.log` |
| SHA-256 manifest of all 78 cited evidence files | `outputs/analysis/artifact_manifest.json` |
| Encounter and path geometry assembly | `code/build_encounter_v2.py`, `code/regenerate_path_geometries.py`, `outputs/analysis/encounter_v2_map.json` |
| Profile builders | `code/build_final_profile.py`, `code/merge_relaxB_2p20.py`, `code/merge_profile_extensions.py`, `code/merge_tzvpp_extensions.py`, `code/merge_cleaved_extensions.py`, `code/merge_ts_extension.py` |
| Analysis programs | `code/extract_fragment_analysis.py`, `code/analyze_rebound_bonds.py`, `code/build_mechanism_summary.py`, `code/build_thermo_summary.py`, `code/analyze_frequencies_all.py`, `code/extract_neb_profile.py`, `code/analyze_ts_frequency.py`, `code/extract_ts_guess.py`, `code/extract_extension_geometries.py` |
| ORCA input decks | `code/orca/v2/` (`relaxed/`, `tzvpp/`, `tzvpp_relaxed/`, `tzvpp_ext/`, `tzvpp_ci/`, `rebound/`, `freq/`, `freq_ci/`, `neb/`, `cleaved/`, `ts/`, `ts2/`, `ts3/`, `ts4/`) |
| Native calculation outputs | `outputs/logs/` (139 ORCA logs) |
| Computed geometries | `outputs/structures/` |
| Machine-readable report | `report/results.json` |

## 5. Electronic energies versus thermal quantities

The profile energies are **electronic energies** with the CPCM(TFE) continuum
included and **no** D3, ZPE or thermal term. The thermochemistry below comes
from the four analytic frequency jobs (ORCA default, 298.15 K, 1 atm ideal
gas) and is kept separate:

| Quantity | RC | P1b | P2b | TS (CI-NEB) |
|---|---|---|---|---|
| E(el) / Hartree | -2472.46033126 | -2472.42290449 | -2472.53547065 | -2472.41460963 |
| ZPE / kcal/mol | 370.45 | 369.30 | 372.94 | 366.88 |
| G-E(el) / kcal/mol | 331.54 | 332.16 | 336.36 | 329.78 |
| imaginary vibrational modes | 0 | 1 (numerically zero, -3.33 cm-1) | 0 | 1 (-1658.27 cm-1) |

Differences (identical thermochemical convention for all four species):

```
DeltaE_el(P1b - RC)  = +23.49 kcal/mol   DeltaH = +21.67   DeltaG = +24.10
DeltaE_el(P2b - RC)  = -47.15 kcal/mol   DeltaH = -45.72   DeltaG = -42.34
DeltaE_el(P2b - P1b) = -70.64 kcal/mol   DeltaH = -67.38   DeltaG = -66.44
DeltaE_el(TS  - RC)  = +28.69 kcal/mol   DeltaH = +24.49   DeltaG = +26.93
DeltaE_el(TS  - P1b) =  +5.21 kcal/mol   DeltaH =  +2.83   DeltaG =  +2.83
```

These are 298.15 K values; the experiment is at 213 K, and no
temperature-dependent free energy is claimed. Note that the electronic and the
thermal orderings agree for all five comparisons, so no spin ordering is
taken from one quantity and applied to the other.

## 6. Stoichiometry, balance and scope

* **Atom balance**: 47 (oxidant) + 20 (DMA) = **67 atoms** in every structure;
  the transferred hydrogen (index 60) is followed explicitly through the
  encounter, the saddle, the H-transfer product and the rebound product. No
  atom is created or lost, and the same 67 atoms are present in every compared
  entry.
* **Charge balance**: total charge **+1** everywhere (Mulliken sum +1.0 in all
  analysed structures).
* **Spin balance**: sextet throughout, total Mulliken spin **5.0** everywhere;
  `<S**2>` 8.760-8.813 for the optimised, relaxed and saddle structures, up
  to 9.759 for the rigid O-O-stretched single points (the ideal sextet value
  is 8.75); the larger deviations belong to unrelaxed single points and are
  reported rather than hidden.
* **Stoichiometry of the reported reaction step**:
  `[FeIII(O2)(12-TMC)]+ + DMA -> [FeIII(O)(OH)(12-TMC)] + DMA+` (hydrogen
  transfer over the validated saddle), followed by
  `[FeIII(O)(OH)(12-TMC)] + DMA+ -> [FeIII(O)(12-TMC)] + DMA-OH`
  (intramolecular oxygen rebound with C-O bond formation), where DMA-OH
  denotes the N-methylol-type adduct of DMA. One oxidant and one DMA on both
  sides; no fragment is released in the computed chemistry.

## 7. Limitations and failures

1. **No barrier for the O-O cleavage route.** The eigenvector-following search
   on that coordinate (job `job_223cf589a0d5455b8d359c2685427d92`) was
   stopped after 100 geometry cycles (99 single points) without converging;
   its last printed TS-mode eigenvalue is positive (+0.00032788 Eh/bohr^2),
   so the iterate had already left the region of negative curvature in the
   O1-O2 coordinate. The cleavage route is therefore compared on its relaxed
   constrained profile and on the energies of its converged endpoint minima,
   not on a barrier. The direct route does have a validated barrier (one
   imaginary mode at the converged CI-NEB climbing image).
2. **Memory-limited first frequency job** of the encounter reference
   (`job_7a15e7bc13664e739f745ef415ea86f2`, 12288 MB limit exceeded); rerun
   successfully with a 32768 MB limit
   (`job_bc2fd486e6b34a7c9142e72560a073ed`, 0 imaginary perturbations).
3. **Two cancelled `OptTS` runs** of the H-transfer step
   (`job_bcd6c5db0206431c850203fa6391964e`,
   `job_258b0fa96152470eb907b1d12b4cd489`); they were replaced by the
   converged CI-NEB search. **Profile-builder failure**
   `job_effad3e5899347faaed680e5bd7df929` (missing mapping key) was repaired
   in the next submission; a first thermo-summary run failed on a `None`
   enthalpy field and was corrected by reading the printed "Total enthalpy"
   instead; two log-parsing programs initially missed the vibrational
   frequency list because the pattern was not multiline and were corrected.
4. **Solvent**: pure-TFE continuum as a model of the 1:1 TFE/MeOH mixture.
5. **Temperature**: 298.15 K thermochemistry versus the 213 K experiment.
6. **Spin surface**: sextet only; a different surface could change the state
   assignment of the cleaved and of the product species.
7. **Conformers**: one encounter family was followed; no conformational search.
8. **Scope**: the release of N-methylaniline and formaldehyde was not
   computed. The legacy `seriesA_*`/`seriesB_*` geometries and the
   first-generation `sp_A_*`/`sp_B_*` logs are **not** used as results here.
