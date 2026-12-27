# Triplet excitation and the lowest singlet state in Ph-mP, Na-mP, An-mP and Py-mP

Isolated-molecule vertical electronic response of four complete neutral phenanthrimidazole
derivatives, analysed with a three-fragment transition-density normalization, at two
functionals.

---

## 1. What was asked and what this report can answer

The question is how triplet excitation can connect to the lowest singlet excited state S1 in the
four supplied molecules at the level of molecular electronic evidence, and how aromatic
substitution affects that account.

This study therefore addresses **electronic feasibility and physical character**, not kinetics.
It contains:

* vertical singlet and triplet state energies and singlet oscillator strengths, computed at each
  molecule's own optimized S0 geometry;
* a normalized, explicitly defined fragment-resolved description of every state's spatial
  character (local versus charge transfer), computed from the actual TDDFT transition density;
* an identification, per molecule and per method, of the higher-triplet states that lie close to
  S1 in energy, together with the neighbouring triplets needed to establish their identity and
  energy placement;
* an explicit separation of the two independent criteria (energy proximity versus spatial
  character) that a triplet-to-Singlet account needs.

It contains **no** spin-orbit coupling, no RISC/ISC rate, no statement of kinetic dominance, no
excited-state trajectory, no device efficiency and no quantum-yield prediction. The THF
1e-5 mol/L condition supplied with the task is treated as measurement context only; the
computed baseline is the isolated molecule, so the reported energies are vertical and are not
directly comparable with solution absorption data.

---

## 2. Molecular objects and the fragment partition

| Molecule | Formula | Atoms | core | mePh | app (aromatic rings) |
|---|---|---|---|---|---|
| Ph-mP | C34H24N2 | 60 | 25 (C15H8N2, 4 aromatic rings 5/6/6/6) | 14 (C7H7, 1 ring + CH3) | 21 (2 rings) |
| Na-mP | C38H26N2 | 66 | 25 | 14 | 27 (3 rings) |
| An-mP | C42H28N2 | 72 | 25 | 14 | 33 (4 rings) |
| Py-mP | C44H28N2 | 74 | 25 | 14 | 35 (5 rings) |

All four molecules are neutral and closed-shell; the appended aromatic group is the only part
that changes across the series. The phenanthrimidazole core and the methylphenyl substituent
are common to all four.

Every atom of every molecule is mapped **exactly once** onto one of three chemical fragments:

* **core** — the fused ring system containing both nitrogen atoms (phenanthrimidazole core);
* **mePh** — the aromatic ring system carrying the methyl substituent plus the methyl carbon;
* **app** — the appended aromatic system together with the benzene unit bridging it to the core.

Ring heavy atoms take the fragment of their ring system; every other atom (hydrogen or non-ring
heavy atom) inherits the fragment of its unique heavy-atom parent. Because the ORCA geometries
were written in fragment-grouped atom order, the fragments occupy contiguous ranges in every
calculation — core = atoms 1–25, mePh = 26–39, app = 40–N — and the same ranges are used as the
TheoDORE fragment lists, so the fragment analysis and the electronic calculation refer to
identical atoms.

**One stated normalization** is used for all spatial statements in this report. The
fragment Omega matrix is

```
OmNorm[A,B] = sum over mu in A, nu in B of [ (S^(1/2) D S^(1/2))_mu_nu ]^2 / Om
```

with A and B running over core, mePh and app. The nine entries sum to one. The three diagonal
entries are **fragment-local (LE)**; the six off-diagonal entries are **inter-fragment charge
transfer (CT)**, and `CT = sum over A<B of OmNorm[A,B] + OmNorm[B,A]`. The hole and electron
populations quoted below are TheoDORE's fragment populations `H_i = sum_B OmFrag[i,B]` and
`E_i = sum_A OmFrag[A,i]`.

The two states are compared by a **character distance**

```
chi(T, S1) = sum over the nine fragment pairs of | OmNorm_T - OmNorm_S1 |
```

which is twice the total-variation distance between the two normalized fragment distributions:
chi = 0 means identical fragment character, chi = 2 means disjoint character.

---

## 3. Methods

| Purpose | Method | Software |
|---|---|---|
| S0 geometry | `! wB97X def2-SVP TightOpt`, `%pal nprocs 12`, `%maxcore 2000`, charge 0, multiplicity 1 | ORCA 6.1.1 |
| Vertical response (primary) | `! wB97X def2-SVP SP`, `%tddft nroots 20 / triplets true / tda true / etol 1e-7 / rtol 1e-7`, `PrintLevel huge` | ORCA 6.1.1 |
| Vertical response (check) | `! B3LYP D3BJ def2-SVP SP`, same TDDFT block, **identical coordinates** | ORCA 6.1.1 |
| Transition density | `analyze_tden -f dens_ana.in`, `Om_formula = 2`, three `at_lists`, `print_OmFrag` | TheoDORE 2.5.0 (theodore-reader-1 adapter) |
| Parsing / consolidation | authored programs under `code/` | Python 3.11, managed `core` runtime |

All four optimizations converged. Final S0 single-point energies are
−1418.265842875 Eh (Ph-mP), −1571.756590499 Eh (Na-mP), −1725.241458796 Eh (An-mP) and
−1801.414168290 Eh (Py-mP).

Both functionals are evaluated at the **same** wB97X-optimized geometries, so the comparison
isolates the electronic-structure treatment rather than mixing in a geometry change.

**State identity is established by energy rank, not by root number.** The ORCA `.cis` file stores
the singlet CI vectors first and the triplet vectors second, each block in ascending excitation
energy, and the printed ORCA state energies match those blocks exactly for every molecule and
method. TheoDORE names its rows `<k>(<mult>)A`, where k is the index of the CI vector inside its
multiplicity block, so row `k(1)A` is the k-th lowest singlet and `k(3)A` the k-th lowest
triplet. Every state energy reported here is taken from the **printed ORCA block**; the `dE`
column of `ana_summ.txt` was found to be a globally sorted list and is therefore not used as a
state energy.

**Internal consistency checks** (all eight molecule/method cases): the nine normalized Omega
entries sum to one to within 2e-05; the CT recomputed from the Omega matrix reproduces the
independent TheoDORE CT column to 5e-04; the fragment hole and electron populations sum to one
to within 1e-03; every one of the 40 printed states has a matching TheoDORE row; and all 40
states match an absorption row on the wavenumber column, so no singlet oscillator strength is
missing.

---

## 4. State-energy and spatial-excitation evidence

### 4.1 S1 and T1 as physical references (wB97X/def2-SVP, vertical)

| Molecule | S1 (eV) | S1 (cm^-1) | f(S1) | CT(S1) | LE(S1) | hole → electron | T1 (eV) | S1−T1 (eV) | triplets below S1 |
|---|---|---|---|---|---|---|---|---|---|
| Ph-mP | 4.407 | 35543.3 | 0.633 | 0.147 | 0.853 | core → core | 3.234 | 1.173 | 7 |
| Na-mP | 4.420 | 35651.0 | 0.567 | 0.124 | 0.876 | core → core | 3.128 | 1.292 | 9 |
| An-mP | 4.044 | 32618.0 | 0.470 | 0.012 | 0.988 | app → app | 2.285 | 1.759 | 7 |
| Py-mP | 4.183 | 33736.6 | 0.240 | 0.019 | 0.981 | app → app | 2.604 | 1.579 | 11 |

The leading fragment transfers of S1 make the spatial picture explicit:

| Molecule | core→core | app→app | core→app | app→core | core→mePh / mePh→core |
|---|---|---|---|---|---|
| Ph-mP | 0.776 | 0.077 | 0.090 | 0.049 | 0.003 / 0.002 |
| Na-mP | 0.801 | 0.074 | 0.075 | 0.043 | 0.003 / 0.002 |
| An-mP | 0.015 | 0.972 | 0.008 | 0.004 | 0.000 / 0.000 |
| Py-mP | 0.019 | 0.962 | 0.013 | 0.006 | 0.000 / 0.000 |

So at wB97X the lowest singlet excitation of Ph-mP and Na-mP is a **core-local** excitation with
a small admixture of core→appended transfer (CT 0.147 and 0.124), whereas for An-mP and Py-mP
it is an **appended-region-local** excitation (app→app 0.972 and 0.962) with essentially no
inter-fragment transfer at all (CT 0.012 and 0.019). The methylphenyl group participates
negligibly in S1 in all four compounds (core→mePh and mePh→core together below 0.006).

The lowest singlets are bright at wB97X (f = 0.24 to 0.63) except that the An-mP and Py-mP
states, being almost purely local to the appended aromatic system, carry only 0.470 and 0.240.
The second singlets are comparably bright for Ph-mP (S2 at 4.611 eV, f = 0.527) and Na-mP
(4.622 eV, f = 0.589), so the low-lying absorption of the two smaller molecules is distributed
over at least two core-local states.

### 4.2 The same picture at a second functional (B3LYP-D3BJ/def2-SVP)

| Molecule | S1 (eV) | f(S1) | CT(S1) | LE(S1) | core→app | hole → electron | T1 (eV) | S1−T1 (eV) | triplets below S1 |
|---|---|---|---|---|---|---|---|---|---|
| Ph-mP | 3.664 | 0.873 | 0.531 | 0.469 | 0.426 | core → app | 2.904 | 0.760 | 4 |
| Na-mP | 3.610 | 0.656 | 0.631 | 0.369 | 0.568 | core → app | 2.904 | 0.706 | 4 |
| An-mP | 3.238 | 0.009 | 0.796 | 0.204 | 0.792 | core → app | 2.117 | 1.121 | 3 |
| Py-mP | 3.277 | 0.550 | 0.681 | 0.319 | 0.658 | core → app | 2.394 | 0.883 | 2 |

At B3LYP-D3BJ **all four** S1 states become strongly core→appended charge-transfer states
(CT 0.53–0.80). The An-mP S1 is then almost purely charge-transfer and correspondingly dark
(f = 0.0095, RMSeh = 9.82, PRNTO = 1.00), while at wB97X it is a bright, almost purely local
appended-region excitation (f = 0.470, RMSeh = 3.63, PRNTO = 1.28). This reversal is the most
important method-dependence in the study and is reported rather than averaged away.

What does **not** change between the two functionals: every molecule has several triplets below
S1, and every molecule has at least one triplet above S1 inside a 0.5 eV window.

---

## 5. The electronic pathway account, molecule by molecule

A triplet-to-singlet relaxation account needs two things that are easy to confuse: a **triplet
that is close in energy to S1**, and a **triplet whose physical excitation character matches
S1** so that the two can mix. These two criteria were applied independently, and the states
they select are reported separately.

For every case the window is ±0.5 eV around S1, and every triplet inside the window is retained
in the account tables (8 to 14 states per case) so that the neighbours of each candidate remain
visible.

### Ph-mP

* wB97X: S1 = 4.407 eV (f = 0.633), core-local (CT 0.147). T1 = 3.234 eV, itself core-local,
  chi(T1, S1) = 0.210 — the lowest triplet already has almost the same fragment character as
  S1.
  * The **best-character triplet in the window is T6** at 4.117 eV (0.290 eV *below* S1),
    chi = 0.227, CT 0.034, hole and electron both on the core.
  * The **closest-in-energy triplet above S1 is T8** at 4.477 eV (+0.070 eV), chi = 0.395,
    also core-local.
  * These are **different states**. The energy criterion and the character criterion do not
    agree.
  * A methylphenyl-local triplet (T5, 4.054 eV) sits close in energy to S1 (chi = 1.971) and
    would have been selected by energy alone in a coarse scan.
* B3LYP: S1 = 3.664 eV (f = 0.873), core→app charge transfer (CT 0.531). Here the best-character
  match in the window (T5, 3.779 eV, +0.115 eV, chi = 0.723, CT 0.244) **is** also the
  closest-in-energy triplet above S1; but the best character among all triplets above S1 is a
  different state (T12, 4.218 eV, chi = 0.379, CT 0.364, core→app).

### Na-mP

* wB97X: S1 = 4.420 eV (f = 0.567), core-local (CT 0.124). T1 = 3.128 eV is **not**
  core-like — it is appended-local (app→app 0.956, chi(T1, S1) = 1.764) — so the lowest
  triplet and the lowest singlet have different physical character in this compound.
  * Best character in window: **T7** at 4.156 eV (−0.264 eV), chi = 0.200, core-local.
  * Closest in energy above S1: **T10** at 4.479 eV (+0.059 eV), chi = 0.346, core-local.
  * Again different states. A appended-local triplet (T9) lies 0.004 eV below S1 with
    chi = 1.761, so proximity alone would have selected a state with the wrong character.
* B3LYP: S1 = 3.610 eV (f = 0.656), core→app CT (CT 0.631). Best character: **T6** at
  3.828 eV (+0.218 eV), chi = 0.799, CT 0.775 (core→app). Closest in energy: **T5** at
  3.641 eV (+0.031 eV), chi = 1.232 (core-local). Different states again.

### An-mP

* wB97X: S1 = 4.044 eV (f = 0.470), appended-local (app→app 0.972, CT 0.012). T1 = 2.285 eV
  is also appended-local (chi = 0.055), so the lowest triplet and S1 already share their
  character.
  * Best character in window: **T11** at 4.407 eV (+0.363 eV), chi = 0.052, app→app 0.999.
  * Closest in energy above S1: **T8** at 4.049 eV (+0.005 eV), but this is a **methylphenyl-local**
    state (chi = 1.961) with completely different character.
  * This is the clearest case in the series where energy proximity and physical character
    point at different states.
* B3LYP: S1 = 3.238 eV (f = 0.0095), core→app CT (CT 0.796). The best-character partner **T3**
  at 3.237 eV is *degenerate with S1* (gap −0.001 eV) with chi = 0.032 and CT 0.787 — an
  almost exact match in both energy and character. The closest-in-energy triplet above S1 is
  T4 at 3.375 eV with chi = 1.721.

### Py-mP

* wB97X: S1 = 4.183 eV (f = 0.240), appended-local (app→app 0.962, CT 0.019). T1 = 2.604 eV is
  appended-local (chi = 0.068).
  * **T12** at 4.280 eV (+0.097 eV) is simultaneously the best-character triplet in the window
    (chi = 0.068) **and** the closest-in-energy triplet above S1, and the best-character
    triplet among all triplets above S1. This is the only case where the two criteria
    coincide.
  * A core-local triplet (T11, 4.178 eV) lies 0.005 eV below S1 with chi = 1.114.
* B3LYP: S1 = 3.277 eV (f = 0.550), core→app CT (CT 0.681). Best character: **T6** at
  3.499 eV (+0.222 eV), chi = 0.661, CT 0.395. Closest in energy: **T3** at 3.282 eV
  (+0.005 eV), chi = 1.074 (core-local). Different states.

### Summary of the selection

| Molecule | Method | best character in window | closest in energy above S1 | criteria agree? |
|---|---|---|---|---|
| Ph-mP | wB97X | T6, 4.117 eV, chi 0.227 | T8, 4.477 eV, chi 0.395 | no |
| Na-mP | wB97X | T7, 4.156 eV, chi 0.200 | T10, 4.479 eV, chi 0.346 | no |
| An-mP | wB97X | T11, 4.407 eV, chi 0.052 | T8, 4.049 eV, chi 1.961 | no |
| Py-mP | wB97X | T12, 4.280 eV, chi 0.068 | T12, 4.280 eV, chi 0.068 | **yes** |
| Ph-mP | B3LYP | T5, 3.779 eV, chi 0.723 | T5, 3.779 eV, chi 0.723 | yes (window match) |
| Na-mP | B3LYP | T6, 3.828 eV, chi 0.799 | T5, 3.641 eV, chi 1.232 | no |
| An-mP | B3LYP | T3, 3.237 eV, chi 0.032 | T4, 3.375 eV, chi 1.721 | no |
| Py-mP | B3LYP | T6, 3.499 eV, chi 0.661 | T3, 3.282 eV, chi 1.074 | no |

**Energy proximity alone does not establish the account.** In six of the eight cases the two
criteria select different states, and in An-mP at wB97X the nearest-in-energy triplet above S1
is a methylphenyl excitation that shares almost nothing with S1. A candidate is therefore named
by its character first and its energy second.

The states actually used in each account are the ones listed above; the complete triplet lists
inside the ±0.5 eV window, with gap, character distance, CT/LE fractions, hole and electron
populations and the NTO descriptors PRNTO and RMSeh for every one of them, are in
`outputs/account_all.json`.

---

## 6. How aromatic substitution affects the electronic picture

The series differs only in the appended aromatic region (2, 3, 4 and 5 aromatic rings). Three
observations are supported by comparable evidence across all four compounds.

**(a) The region that hosts the lowest singlet excitation changes with substitution.** At
wB97X, S1 is core-local for the two compounds with the smaller appended groups (Ph-mP,
core→core 0.776; Na-mP, core→core 0.801) and appended-region-local for the two with the
larger appended groups (An-mP, app→app 0.972; Py-mP, app→app 0.962). The transfer is not a
gradual increase of charge-transfer character with ring count.

**(b) The substitution series does not make S1 progressively more charge-transfer.** The CT
fraction of S1 at wB97X is 0.147, 0.124, 0.012, 0.019 for 2, 3, 4 and 5 appended rings — the
opposite of a monotone trend, and the two largest appended systems have the *least* charge
transfer. This proposition is rejected by the data rather than softened.

**(c) The structural prerequisites of a triplet-to-S1 account are present in all four
compounds at both functionals.** Each molecule has several triplets below S1 (7, 9, 7 and 11 at
wB97X; 4, 4, 3 and 2 at B3LYP) and at least one higher triplet within 0.5 eV of S1 whose
fragment character matches S1 (chi between 0.032 and 0.799). The relationship rests on this
shared mechanism, not on the fact that four state labels can be listed.

**What is not supported.** A fine ordering of the four compounds by triplet-to-singlet
propensity cannot be read off this evidence: the S1 description itself reverses between the two
functionals, the character measure is a coarse three-fragment quantity, and no spin-orbit or
dynamical quantity was computed that would allow such a ranking. Repeating the same per-molecule
state label four times is not a second explanation, and is not offered as one.

**Method dependence.** The size of the charge-transfer component of S1 is a property of the
electronic-structure treatment as much as of the molecule: at wB97X the series splits into
core-local and appended-local S1 states, at B3LYP-D3BJ all four become core→appended
charge-transfer states. The substitution relationship in (a) is therefore specific to the
wB97X description of the vertical response and should not be presented as functional-independent.

---

## 7. What the evidence does not establish

* No spin-orbit coupling was computed, so no coupling element, no RISC/ISC rate and no kinetic
  dominance is claimed for any molecule or state pair.
* The energies are vertical. Relaxed excitation energies, and therefore any comparison with the
  supplied solution absorption measurements, would require excited-state geometry optimization.
* The fragment partition resolves redistribution only between core, methylphenyl and appended
  region. A state called "core-local" may still involve very different parts of the 25-atom
  core, and the chi values are coarse by construction.
* The spectrum is a finite sample of 20 roots per multiplicity; the triplet counts describe the
  sampled spectrum, not the complete one.
* The B3LYP response was computed at the wB97X geometries, so it isolates the functional but is
  not a self-consistent B3LYP vertical spectrum.
* The optimized S0 geometries were not verified by an imaginary-frequency calculation; they are
  converged stationary points rather than proven minima.
* The isolated-molecule limit ignores the THF environment that the measurements refer to.

---

## 8. Reproduction and provenance

All numbers in this report are read from files written by managed jobs; nothing is entered by
hand.

| Stage | Managed job(s) | Output |
|---|---|---|
| Fragment partition, geometries, ORCA decks | `job_fe2dba280fdc4e68a394073a3669d79e`, `job_cde5d6ca3cc5426eb1991c3321dd385a` | `outputs/<mol>_fragments.json`, `outputs/orca_inputs/`, `outputs/geometry/` |
| S0 optimizations | `job_9a05ca8cc2f3469cbd0b71fff293277e` (Ph-mP), `job_842244aa9ba746d1ad33210971f7aa22` (Na-mP), `job_106d8c37dd674406ab7f1b26a3c68eac` (An-mP), `job_a43512ca6c0b4d47975182ba936b5d33` (Py-mP) | `outputs/geometry/*_S0.xyz`, `outputs/geometry/S0_energies.json` |
| Vertical TDDFT, wB97X | `job_45ab72d651bd47509b37ac8d8aeaa2cb` (Ph-mP), `job_ad4c26f2d66c4eed9e5035c34ec71eae` (Na-mP), `job_633b26ed51d34257a489e653ba3937ae` (An-mP), `job_938dc8a48485490e9d8fff37e8c272f6` (Py-mP) | `outputs/tddft_outputs/` |
| Vertical TDDFT, B3LYP-D3BJ | `job_ff5b2f41abc540b2964cf9a99f41eedc`, `job_5409bfe48da74d57b24d8637bbc2a708`, `job_62ea7190f1764d30a7c8b98655b091f8`, `job_6f85659cc8634d7091e9887714deff1a` | `outputs/tddft_outputs_b3lyp/` |
| TheoDORE fragment analysis | `job_46f74550e05a40048e637e95bffc3ae4`, `job_4b54bb6436764085ab5b6d729ac8befc`, `job_ebd8960aed9c4c13a02b3aa17cf5f304`, `job_1481b10726b3435587a1de4fa3553e3e` and the four B3LYP equivalents | `outputs/theodore/`, `outputs/theodore_b3lyp/` |
| State parsing (corrected) | `job_26fa53e7906447388e01cc5e8510ccad`, `job_2f564f40adeb401aaa5ea03bbd7fe07f`, `job_c3890274549b47af9a8c9a30fca3453b`, `job_27fe10e4951843d4995801a93c0cd93a` and the four keyed B3LYP jobs | `outputs/<mol>_states.json`, `outputs/<mol>_b3lyp_states.json` |
| Consolidation with checks | `job_c242d0b9936b4a3e910709917f79c9b5`, `job_93fec9e396a541eba2d54adc4d333d8c`, `job_cad99a51fbc44be09980b9227bac8322`, `job_ff95b3028e01457ba8df1e45e18b2541` and the four B3LYP equivalents | `outputs/<mol>[_b3lyp]_spatial.json` |
| Character partner search | `job_1a54540bbec84d09a83599af335e67d6` | `outputs/partners_all.json` |
| Account tables | `job_2ab9e9e67c2e4622ac162e835ec2a3f2` | `outputs/account_all.json` |
| Submission record | `job_c81f427d891b40519cb725b9e209734a` | `outputs/results.json` → `report/results.json` |

The authored programs are `code/make_orca_inputs.py`, `code/parse_orca_tddft_v2.py`,
`code/parse_orca_tddft_keyed.py`, `code/consolidate_spatial_v3.py`,
`code/find_triplet_partners.py`, `code/build_account_tables.py`, `code/fragment_composition.py`,
`code/make_b3lyp_decks.py`, `code/build_results_json.py` and `code/validate_results.py`.

### Failed and superseded work, kept separate from the results

* The first An-mP wB97X TDDFT run (`job_6c2f8d7caaf14a1a8884967aa2d984b5`) was killed during the
  Davidson diagonalization for lack of memory. It produced no state data; the calculation was
  repeated with reduced memory and then with `PrintLevel huge`, and the printed excitation
  energies of the two successful An-mP runs were verified to be identical.
* The TheoDORE pilot (`job_919287ddafad4617aec3efb92645e873`) failed because the input file used
  the `key value` form instead of `key = value`. After the correction, the pilot and all eight
  production analyses completed.
* The cclib-based diagnostic reader (`job_09494497e59a4881bb24485235f39299`) crashed with an
  IndexError. The CI-ordering question it was meant to answer was settled instead by direct
  inspection of the `.cis` binary format and by the successful cross-check between the printed
  ORCA energies and the TheoDORE rows.
* An earlier ORCA parser (`code/parse_orca_tddft.py`) matched states to absorption rows with a
  2e-04 eV tolerance, silently dropping the oscillator strengths of several singlets and, in
  one case, attaching the rotational-strength column of the circular-dichroism table to the
  wrong states. The parser was rewritten to match on the wavenumber column and to read only the
  electric-dipole section; all downstream files were recomputed from the corrected state lists.
* The first two consolidation programs (`code/consolidate_spatial.py`,
  `code/consolidate_spatial_v2.py`) read the fragment hole/electron populations from the wrong
  column of `ehFrag.txt`. They were replaced by `code/consolidate_spatial_v3.py`, which also
  verifies that the hole and electron populations sum to one.

No number in this report comes from any of the superseded programs or from the killed run.