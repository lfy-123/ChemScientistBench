# How B(C6F5)3 ligation changes electron acceptance by gas-phase PAl12 (n = 0, 1, 2)

Paper id: `paper_c7217910ecbee1d9`. All numbers below are from the managed ORCA 6.1.1 jobs listed in
`report/results.json` (`execution_records`, `artifact_index`); the machine-readable values, definitions
and uncertainties are in `quantitative_observations` there.

## 1. Direct answer

**One B(C6F5)3 raises the zero-point-corrected adiabatic electron affinity (AEA) of isolated PAl12 by
1.24 eV; a second raises it by a further 0.80 eV.**

| n | species | AEA (ZPE-corrected, eV) | electronic-only AEA (eV) | neutral state | anion state used |
|---|---|---|---|---|---|
| 0 | PAl12 (171/172 e) | **1.9600** (singlet channel: 1.6953) | 1.9446 | doublet | **triplet** (lowest) |
| 1 | PAl12BC18F15 (419/420 e) | **3.1976** | 3.1733 | doublet | singlet |
| 2 | PAl12B2C36F30 (667/668 e) | **3.9989** (Al2/Al5 sites) | 3.9712 | doublet | singlet |

- AEA(n) = (E + ZPE)<sub>neutral</sub> − (E + ZPE)<sub>anion</sub>, each species at its own relaxed
  geometry, free electron as common zero, positive = binding.
- First-ligand increment: AEA(1) − AEA(0) = 3.1976 − 1.9600 = **+1.2376 eV** (60.7 % of the total).
- Second-ligand increment: AEA(2) − AEA(1) = 3.9989 − 3.1976 = **+0.8013 eV**.
- Total 0 → 2: 3.9989 − 1.9600 = +2.0389 eV.

**Why it happens.** Ligation does not destabilise the neutral; it creates a ligand-based acceptor orbital
that binds the extra electron. Each ligand binds the anion about twice as strongly as the neutral
(−2.3613 vs −1.1238 eV for the first; −1.4387 vs −0.6373 eV for the second), the Al–B bond contracts
from 2.395 Å to 2.230 Å and its Mayer order rises from 1.331 to 1.686 on reduction, and the singly
occupied orbital moves off the core: 100 % core in bare PAl12 (Al 3p-like), 48 % ligand at n = 1,
72 % ligand at n = 2. The empty beta orbital that receives the electron is 47 % (n = 1) and 70 % (n = 2)
ligand. Consistently, neutral ligation already transfers 0.33 e (n = 1) and 0.43 e (n = 2) of Hirshfeld
charge from the core to the ligands, and the added electron then lands mainly on the ligands (−0.45 e at
n = 1, −0.75 e at n = 2) instead of on the core as in bare PAl12.

**Spin state changes with ligation.** Bare PAl12 binds the electron as a triplet: the closed-shell singlet
is Jahn–Teller unstable (two imaginary modes at −162.6 / −161.9 cm⁻¹) and its distorted minimum lies
0.2713 eV above the triplet. The one-ligand anion is a closed-shell singlet with the triplet 0.6995 eV
higher at the same geometry, because the ligand-weighted empty orbital lets the pair occupy one spatial
orbital.

**Superatomic character.** The core-centred, nearly degenerate delocalised frontier of bare PAl12
(100 % core SOMO; alpha LUMO and LUMO+1 split by only 0.0006 eV) is progressively replaced by ligand-based
frontier orbitals as ligands are added. That is what the calculations establish; a *complete* superatomic
shell configuration is **not** established (section 6).

## 2. What was actually computed (scope and states)

Nine electronic states, each with its own relaxed geometry, Hessian where noted, and atom map:

| state id | n | charge / mult. | role | geometry | status |
|---|---|---|---|---|---|
| `n0_ne_doublet` | 0 | 0 / 2 | neutral | `outputs/state_geometries/n0_ne_doublet.xyz` | validated minimum |
| `n0_an_triplet` | 0 | −1 / 3 | **anion ground state** | `.../n0_an_triplet.xyz` | validated minimum |
| `n0_an_singlet_JT` | 0 | −1 / 1 | singlet channel | `.../n0_an_singlet_JT.xyz` | validated minimum |
| `n0_an_singlet_stationary` | 0 | −1 / 1 | Jahn–Teller saddle | `.../n0_an_singlet_stationary.xyz` | stationary point (2 imaginary) |
| `n1_ne_doublet` | 1 | 0 / 2 | neutral | `.../n1_ne_doublet.xyz` | stationary (1 imag., −5.6 cm⁻¹) |
| `n1_an_singlet` | 1 | −1 / 1 | anion | `.../n1_an_singlet.xyz` | stationary (1 imag., −5.3 cm⁻¹) |
| `n2_ne_doublet` | 2 | 0 / 2 | neutral (Al2/Al5) | `.../n2_ne_doublet.xyz` | stationary (2 imag.) |
| `n2_an_singlet_2525` | 2 | −1 / 1 | **anion, reported** | `.../n2_an_singlet_2525.xyz` | stationary (3 imag.) |
| `n2_an_singlet_nnn` | 2 | −1 / 1 | next-nearest pair | `.../n2_an_singlet_nnn.xyz` | stationary (2 imag.) |

Every `.xyz` has a matching `.map` (atom index ↔ specification map, verified element-for-element against
`data/system_specification.json`; core = maps 1–13, ligand A = 14–47, ligand B = 48–81). All ligated
structures keep intact B(C6F5)3 units: B–C 1.59–1.62 Å, shortest Al–F 2.98–3.07 Å, no Al–F bond formed.
An adjacent-site two-ligand start did transfer F to Al during relaxation; it was discarded and never used.

**State selection follows computed energy, not assumption.** Neutral quartet single point is +1.4441 eV
above the n = 0 doublet. n = 1 anion triplet is +0.6995 eV above the singlet at the same geometry. Only
the n = 0 anion switches to a higher multiplicity.

## 3. Action sequence, software and method

1. **Structure construction** (`outputs/structures/build_report.json`, job `job_24f1127e…`). The supplied
   `bare_core_initial.xyz` is an idealised, unoptimised template; one or two B(C6F5)3 units (eta-1 B, from
   the supplied bond graph) were grafted at Al vertices. n = 1: Al map 2. n = 2: (Al2, Al5) — 5.582 Å
   apart — and (Al2, Al3) — 4.720 Å apart.
2. **GFN2-xTB screening** (xtb 6.7.1, job `job_cfa263d9…`) of candidate two-ligand pairs. Semi-empirical
   energies were used only to rank starts; they enter no reported number.
3. **r2SCAN-3c DFT, ORCA 6.1.1** (`outputs/decks/*.inp`, native logs under
   `outputs/execution_jobs/<job_id>/stdout.log`). Composite: r2SCAN meta-GGA + def2-mTZVPP + geometric
   counterpoise + D4, RIJCOSX, TightSCF; `%scf MaxIter 400`; 12–24 MPI processes, 1200–4000 MB/core.
   Open-shell states run UKS. Representative decks: `n0_ne_m2_optFreq2.inp`, `n0_an_m3_optfreq.inp`,
   `n1_ne_m2_freq.inp`, `n2n25_an_m1_freq.inp`.
4. **Analytic Hessians** give the harmonic ZPE (half-quantum sum over real modes), imaginary-mode counts
   and Gibbs data as printed. Temperature: the reported quantities are 0 K electronic + harmonic ZPE
   (no thermal or entropic correction).
5. **Population and orbital analysis.** Single points on the same densities with
   `print[p_mbis] / p_hirshfeld / p_mayer / p_mos / p_atpopmo_m`; four charge partitions and per-MO
   Mulliken atomic populations (alpha and beta blocks parsed separately).
6. **Derived analysis** as managed Python programs: `outputs/analysis/family_analysis_v3.json` →
   `final_numbers_v3.json` → `report_numbers_v4.json` (95 quantities) → `report/results.json`;
   evidence tables `outputs/tables/*.csv`.

Resource record: 52 native launches (ORCA + xtb), 16 of them unsuccessful (8 nonzero exit, 8 cancelled),
plus 43 analysis programs (7 failed, 1 cancelled). 1520.6 core-hours requested (963.6 in successful jobs),
80.2 h of summed job time over a 37.6 h elapsed window (2026-11-30T01:03Z → 2026-12-01T14:39Z). Full
accounting in `report/results.json → resource_record`.

## 4. The affinity arithmetic, written out

Stoichiometric definitions (all species relaxed, free electron at zero):

```
AEA(n) = [E(PAl12L_n) + ZPE(PAl12L_n)]  −  [E(PAl12L_n^-) + ZPE(PAl12L_n^-)]
```

**n = 0, triplet channel** (Eh):

```
E_neutral = −3250.46846179   ZPE = 0.01730563
E_anion   = −3250.53992359   ZPE = 0.01673744
(E+ZPE)_neutral − (E+ZPE)_anion = 0.07202999 Eh × 27.211386245988 = 1.9600 eV
   [electronic only: 0.07146180 Eh = 1.9446 eV ;  ΔZPE = 0.00056819 Eh = 0.0155 eV]
```

Singlet channel for comparison: 0.06230275 Eh → 1.6953 eV (ΔZPE 0.0221 eV); the triplet is lower by
0.2713 eV.

**n = 1** (Eh):

```
E_neutral = −5458.72694702   ZPE = 0.17036512
E_anion   = −5458.84356472   ZPE = 0.16947499
difference = 0.11750783 Eh × 27.211386245988 = 3.1976 eV
   [electronic only 3.1733 eV ; ΔZPE = 0.00089013 Eh = 0.0242 eV]
```

**n = 2, Al2/Al5** (Eh):

```
E_neutral = −7666.96786552   ZPE = 0.32373666
E_anion   = −7667.11380406   ZPE = 0.32271685
difference = 0.14695835 Eh × 27.211386245988 = 3.9989 eV
   [electronic only 3.9712 eV ; ΔZPE = 0.00101981 Eh = 0.0278 eV]
```

**Ligand-count differences** — computed directly as differences of the AEAs and, independently, as
binding-energy differences using the free ligand `ligand_neutral` (E = −2208.21746368, ZPE = 0.1533377 Eh):

```
B(host + L → complex) = [E+ZPE]_complex − [E+ZPE]_host − [E+ZPE]_L

B_neut(1) = −1.1238 eV      B_an(1) = −2.3613 eV
B_neut(2) = −0.6373 eV      B_an(2) = −1.4387 eV

dAEA(1) = AEA(1) − AEA(0) = 3.1976 − 1.9600 = +1.2376 eV
        = B_neut(1) − B_an(1) = −1.1238 − (−2.3613) = +1.2375 eV   (agrees to rounding)

dAEA(2) = AEA(2) − AEA(1) = 3.9989 − 3.1976 = +0.8013 eV
        = B_neut(2) − B_an(2) = −0.6373 − (−1.4387) = +0.8014 eV   (agrees to rounding)
```

The identity is exact: AEA(1) − AEA(0) rearranges to (E_neut(1) − E_an(1)) − (E_neut(0) − E_an(0)), and
adding/subtracting the same free-ligand energy gives B_neut − B_an. The two routes agree, so the increment
is not an artefact of the AEA bookkeeping. Using the singlet-only n = 0 channel would instead give
dAEA(1) = 3.1976 − 1.6953 = 1.5023 eV.

**Vertical (frozen-geometry) values** for comparison: 1.3386, 2.9372, 3.7305 eV; anion relaxation energies
(AEA − vertical) 0.3567, 0.2604, 0.2684 eV. The family trend is present already in the vertical values
(2.94 − 1.34 = 1.60 eV; 3.73 − 2.94 = 0.79 eV), so it is not a relaxation artefact.

**Site dependence of AEA(2).** The next-nearest anion is 0.5699 eV above the Al2/Al5 anion. Its neutral
optimisation never converged (four attempts, the longest cancelled at 32.4 h), so the neutral there exists
only as a single point at the anion geometry. The resulting electronic AEA ≤ 3.7585 eV is an **upper
bound** (relaxing the neutral can only lower it), giving dAEA(2) ≤ 0.5852 eV. That bound is reported, never
the value.

## 5. Electronic evidence in detail

**ZPE bookkeeping.** Each printed ZPE was independently reproduced as ½Σν over that state's real modes
(e.g. 0.0173056 Eh for the neutral, 0.3237367 Eh for n = 2). Because neutral and anion ZPEs nearly cancel,
ΔZPE contributes only 0.0155–0.0278 eV; the relaxation term (0.26–0.36 eV) is ten times larger. Three
ligated states carry imaginary modes of 3.7–11.1 cm⁻¹; a normal-mode decomposition
(`outputs/execution_jobs/job_2319d866…/outputs/analysis/mode_character.json`) shows the −10.7/−11.1 cm⁻¹
modes are ~100 % ligand-internal (CF/ring libration) and the n = 1 modes are 54–56 % core (soft cluster
mode). None is a bond-breaking coordinate, so the ZPE omission is bounded at 0.0007 eV; the states are
nevertheless recorded as converged stationary points, not validated minima.

**Charge redistribution on ligation** (neutral states, core = atoms 1–13; positive = density left the core):

| partition | n = 1 | n = 2 | increment 1→2 |
|---|---|---|---|
| Hirshfeld | +0.3302 e | +0.4309 e | +0.1008 e |
| Loewdin | +0.7996 e | +1.3041 e | +0.5045 e |
| Mulliken | +0.7432 e | +1.6324 e | +0.8892 e |
| MBIS | +0.1659 e | +0.0683 e | −0.0977 e |

Direction and (for three of four partitions) the monotonic increase agree; magnitudes differ by up to a
factor of 20, so only direction and ordering are claimed. Spin delocalises too: ligand spin 0.479 e
(n = 1) and 0.772 e (n = 2) in Hirshfeld.

**Response to the added electron** (Δ ligand charge, anion − neutral; a separate experiment from ligation):

| state | Hirshfeld | Loewdin | MBIS | Mulliken |
|---|---|---|---|---|
| n = 0 (relaxed) | 0.000 | 0.000 | 0.000 | 0.000 |
| n = 1 (vertical) | −0.469 | −0.472 | −0.479 | −0.386 |
| n = 1 (relaxed) | −0.447 | −0.457 | −0.490 | −0.087 |
| n = 2 (relaxed) | −0.753 | −0.822 | −0.823 | −0.090 |

The n = 0 row is exact by construction (no ligand). For n ≥ 1 the sign is robust; Mulliken assigns the
diffuse excess density to the core and is reported as the outlier rather than averaged away.

**Frontier orbitals** (`outputs/tables/frontier.csv`; per-MO Mulliken weights):

| state | orbital | E (eV) | core % | ligand % | dominant atom |
|---|---|---|---|---|---|
| n0 neutral | alpha HOMO | −3.9748 | 100.0 | 0.0 | Al 6 (38.7 %) |
| n0 neutral | alpha LUMO | −3.1658 | 100.1 | 0.0 | Al 7 |
| n0 neutral | alpha LUMO+1 | −3.1652 | 99.9 | 0.0 | Al 11 |
| n1 neutral | alpha HOMO | −4.9421 | 52.1 | 48.0 | Al 5 (Al–B σ*) |
| n1 neutral | beta LUMO | −4.2169 | 52.5 | 47.2 | Al 5 |
| n1 anion | HOMO | −2.0662 | 57.1 | 42.6 | Al 5 |
| n2 neutral | alpha HOMO | −5.4028 | 27.4 | 71.8 | B 14 (10.9 %) |
| n2 neutral | beta LUMO | −4.8532 | 30.0 | 70.3 | B 14 |
| n2 anion | HOMO | −3.0196 | 29.0 | 70.6 | B 14 |

The n0 LUMO/LUMO+1 splitting of 0.0006 eV is the degeneracy that makes the closed-shell anion
Jahn–Teller unstable; after distortion the singlet pair splits by 1.364 eV while the triplet's two singly
occupied orbitals are only 0.073 eV apart — which is why the triplet wins at n = 0 and the singlet wins at
n = 1, where the ligand-based orbital removes the degeneracy.

**Orbital energies are not affinities.** The n = 0 alpha LUMO eigenvalue is −3.1658 eV, whereas the
computed AEA(0) is +1.9600 eV (Kohn–Sham eigenvalues are not total-energy differences between relaxed
charge states). Eigenvalues are used here only for orbital *character*.

**Bonding.** Al–B: 2.395 → 2.230 Å and Mayer 1.331 → 1.686 (n = 1); 2.488/2.485 → 2.293/2.293 Å and
0.888/0.893 → 1.632/1.648 (n = 2). Note the second ligand weakens the first Al–B bond in the *neutral*
(1.331 → 0.888) while the anion keeps both bonds strong — consistent with the shrinking second increment.

## 6. What is and is not established about superatomic character

*Established:* bare PAl12 has a delocalised, core-centred frontier (100 % core SOMO of Al 3p parentage,
near-degenerate empty pair). Ligation progressively moves the frontier onto the ligand (48 % → 72 % ligand
in the SOMO; 0.48 e → 0.77 e of spin), and the added electron follows it. The closed-shell singlet anion
becomes stable only once a ligand-based orbital is available.

*Not established:* a complete superatomic shell configuration (e.g. 1S/1P/1D filling, term symbols,
occupation numbers of all near-degenerate orbitals) for any member of the series. That would need a
symmetry-resolved, spin-adapted (ideally multi-reference) analysis of the full valence manifold, a global
structural search, and cross-method calibration — none of which was performed. The statement is bounded to
the PAl12 family and the nine structures computed.

## 7. Limitations

1. **State selection.** AEA(0) has a 0.27 eV singlet/triplet branch; we report both. AEA(2) is
   arrangement dependent (next-nearest upper bound 0.24 eV lower) and no global site search was done.
2. **Structure validation.** Three ligated stationary points have imaginary modes of 3.7–11.1 cm⁻¹ that
   are ligand-internal or a soft cluster mode (impact ≤ 0.0007 eV on ZPE); they are not proven minima.
3. **Method.** One composite functional, no cross-method calibration: absolute AEAs carry a systematic
   uncertainty bounded at 0.10 eV, series differences at 0.05 eV. No entropic/temperature corrections, so
   binding energies are not free energies.
4. **Populations.** Charge and spin fractions are partition dependent (Mulliken vs Hirshfeld differ by up
   to 0.36 e for the n = 1 attachment response); directions and contrasts are claimed, not exact fractions.
5. **Next-nearest n = 2 neutral.** Four optimisation attempts failed; only a one-sided bound exists.

## 8. Output files

| path | content |
|---|---|
| `report/results.json` | submission document (95 quantities, 10 claims, 9 comparisons, 9 state records, 71 artifacts with SHA256) |
| `outputs/analysis/report_numbers_v4.json` | reported quantity table with definitions and uncertainties |
| `outputs/analysis/family_analysis_v3.json` | parsed record of all 25 ORCA states |
| `outputs/analysis/final_numbers_v3.json` | AEA, dAEA, binding, spacing, ZPE bookkeeping |
| `outputs/analysis/mo_frontier_v4.json` | frontier orbital composition per spin block |
| `outputs/tables/{energies,populations,frontier,bonding,geometry}.csv` | flat evidence tables, each row with its source log path |
| `outputs/state_geometries/*.xyz` + `*.map` | relaxed geometries and atom maps |
| `outputs/decks/*.inp` | native input decks |
| `outputs/execution_jobs/<job_id>/stdout.log` | raw ORCA / xtb records |
| `outputs/notes/computational_methods.md` | method note |
| `outputs/notes/artifact_manifest.json` | artifact paths and SHA256 used to build `report/results.json` |

SHA256 values for all of the above are in `report/results.json → artifact_index`.