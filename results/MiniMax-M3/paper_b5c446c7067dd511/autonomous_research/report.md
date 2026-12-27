# Triplet-to-singlet connection in four aryl-substituted phenanthrimidazoles

**Paper id:** `paper_b5c446c7067dd511`
**Question:** How can triplet excitation connect to the lowest singlet excited state S1 in the four supplied molecules at the level of molecular electronic evidence, and how does aromatic substitution affect that account?
**Scope actually computed:** isolated neutral molecules, gas phase, vertical states at each molecule's own S0 reference geometry. No rates, no spin–orbit coupling, no trajectories, no device or quantum-yield quantities.

---

## 1. Direct answer

In the isolated-molecule limit the lowest triplet of **all four** mP molecules lies below the lowest singlet at the molecule's own S0 reference geometry, so an S1 ← T1 connection is energetically downhill but spin-forbidden. The vertical S1–T1 gaps are 0.681 eV (Na-mP), 0.742 eV (Ph-mP), 0.869 eV (Py-mP) and 1.070 eV (An-mP); the S1 energies are 3.098–3.604 eV with oscillator strengths 0.204–0.755.

The electronic content of that connection, however, differs from molecule to molecule and **cannot be read off the energy alignment alone**:

- **Ph-mP and An-mP** — the S1 and T1 are a *character-matched* pair (fragment hole/electron population distance 0.116 and 0.059). Both states describe the same kind of excitation on the same part of the molecule; the account is one of a matched core↔appended-aryl excitation.
- **Na-mP and Py-mP** — the distance is much larger (0.523 and 0.406). The T1 hole has already moved onto the appended aryl while the S1 hole is still largely on the core, so the two states are *character-separated* even though they remain within an eV of each other.

In **every** molecule the triplet lying closest in energy to S1 is a **different state** from the character-matched triplet, and its character distance from S1 is large (0.65–1.17), dominated by the electron channel. The clearest case is Ph-mP: the S1-adjacent T4 lies 3 meV below S1 but is a core-local π–π* state (leading-NTO overlap index C_s = 0.926), whereas S1 is a core→linker charge transfer (C_s = 0.328). Energy proximity and character similarity select different states, so the account must use both criteria and must name the states it actually uses.

**Aromatic substitution** changes the picture by moving the hole of the lowest triplet monotonically from the phenanthrimidazole core onto the appended aryl (core 0.791 → 0.615 → 0.427 → 0.418; appended aryl 0.048 → 0.249 → 0.485 → 0.491 for Ph-mP, Na-mP, An-mP, Py-mP). These two series are the **only two monotonic ones among twenty computed**. No fine ordering of the energies follows: the S1 energy, T1 energy, S1–T1 gap, HOMO–LUMO gap and S1 oscillator strength are all non-monotonic across the four compounds, so only the general relationship is claimed.

Nothing here is promoted to a rate, a kinetic dominance or a quantum yield; see §7 and §8.

---

## 2. Molecules and reference geometry

The four neutral molecules were taken unchanged from the supplied identity graphs (`data/Ph-mP_identity.json`, `data/Na-mP_identity.json`, `data/An-mP_identity.json`, `data/Py-mP_identity.json`): no atom, charge or bond was added, removed or reordered, and the atom order of every built geometry was verified to equal the atom order of the identity file.

| Molecule | Substituent | Formula | Atoms | Electrons | core | linker | methylphenyl | appended aryl |
|---|---|---|---|---|---|---|---|---|
| Ph-mP | phenyl | C34H24N2 | 60 | 242 | 25 | 10 | 14 | 11 |
| Na-mP | naphthyl | C38H26N2 | 66 | 268 | 25 | 10 | 14 | 17 |
| An-mP | anthracenyl | C42H28N2 | 72 | 294 | 25 | 10 | 14 | 23 |
| Py-mP | pyrenyl | C44H28N2 | 74 | 306 | 25 | 10 | 14 | 25 |

Every molecule resolves into exactly four fused-ring systems, and each atom is assigned to exactly one of four fragments: **core_phenanthrimidazole** (25 atoms, the fused core carrying both nitrogens), **central_linker_aryl** (10 atoms), **methylphenyl** (14 atoms) and **appended_aryl** (11/17/23/25 atoms, the aromatic group that is varied).

**Reference geometry.** One S0 geometry per molecule, optimised with xTB 6.7.1 GFN2 (charge 0, multiplicity 1, tight level; all four optimisations reported `converged=true`). All vertical states of a molecule are evaluated at that molecule's own reference geometry, so the comparison across the series is at a common S0 within each molecule but not at a common geometry across molecules.

```
outputs/execution_jobs/job_518ae04dbced4c919daf7d568e66fa98/outputs/optimize_geometry/xtb/efa7b1973d80/xtbopt.xyz   (Ph-mP)
outputs/execution_jobs/job_2f7464293bf941269bbf732df255be0e/outputs/optimize_geometry/xtb/a0f434c5ce33/xtbopt.xyz   (Na-mP)
outputs/execution_jobs/job_831842b6e03b47e4ac722a18bf07333e/outputs/optimize_geometry/xtb/7caa95792a90/xtbopt.xyz   (An-mP)
outputs/execution_jobs/job_4e54437b72984395a91b7f8ab175bfa9/outputs/optimize_geometry/xtb/444aa23483fc/xtbopt.xyz   (Py-mP)
```

---

## 3. Methods

| Layer | Software | Settings |
|---|---|---|
| Structure building | RDKit (analysis runtime `core`) | ETKDGv3 embedding (seed 20260903) + MMFF94 relaxation, return code 0 |
| S0 optimisation | xTB 6.7.1 (native) | GFN2, charge 0, multiplicity 1, tight level |
| **Primary states** | **PySCF 2.13.1** (runtime `quantum`) | B3LYP/def2-SVP, RKS closed-shell reference, Tamm-Dancoff response, SCF conv_tol 1e-8, TD conv_tol 1e-6, max 100 cycles, 12 singlet + 8 triplet roots per molecule, density fitting with def2-universal-jkfit, grid level 3, NTO analysis for the four lowest singlets and four lowest triplets (3 pairs each) |
| Program cross-check | ORCA 6.1.1 (native) | B3LYP/def2-SVP, TightSCF, MaxIter 200, VeryTight, `%tddft NRoots 12, triplets true, TDA true`, ETol/RTol 1e-7, `%pal nprocs 4`, `%maxcore 2000` (30000 for the An-mP rerun) |
| Functional cross-check | PySCF 2.13.1 | PBE0/def2-SVP, same treatment and geometries, **states matched by excitation character, never by root index or energy proximity** |
| Spatial analysis | PySCF amplitudes | see below |
| Assembly / tables | Python stdlib (runtime `core`) | copying only; no re-fitting |

**Spatial definitions (all explicitly normalized).** With CI-like amplitudes `c_ia = √2·X_ia` normalised so `Σ|c_ia|² = 1`, and `p_k(F)` the normalized gross Mulliken population of MO *k* on fragment *F*:

```
H_s(F) = Σ_ia |c_ia|² p_i(F)          (hole population of state s on fragment F)
E_s(F) = Σ_ia |c_ia|² p_a(F)          (electron population of state s on fragment F)
C_s    = Σ_F H_s(F)·E_s(F)            (spatial overlap index)
CT_s   = 1 − C_s                      (charge-transfer character)
```

The four fragment populations of a state sum to 1. These are **normalized excitation-amplitude shares**, not calibrated state-character percentages. The same metric is used to compare two states:

```
character_distance(a, b) = Σ_F |H_a(F) − H_b(F)| + Σ_F |E_a(F) − E_b(F)|
```

Zero means identical spatial character, two means no fragment in common. It is a metric of the chosen four-fragment partition, not a coupling constant.

Two reporting conventions are used and are labelled as such throughout: an **energy-comparability threshold of 0.10 eV** (two states of the same molecule are called energetically comparable below this) and a **low-energy window half-width of 0.15 eV** ("adjacent" means inside this window). Neither carries kinetic meaning.

---

## 4. Result 1 — state-energy and spatial-excitation evidence

### 4.1 Vertical energies, oscillator strengths and overlap indices

Primary values are PySCF/B3LYP/def2-SVP at the xTB S0 geometry. The dispersion band quoted for each energy is the half-range over the three independent calculations actually performed for that molecule (PySCF/B3LYP, ORCA/B3LYP, PySCF/PBE0) — a dispersion band, not a converged error estimate.

| Molecule | S1 (eV) | S1 (cm⁻¹) | f(S1) | T1 (eV) | S1–T1 gap (eV) | gap (cm⁻¹) | C_s(S1) | CT(S1) | C_s(T1) | Kohn–Sham HOMO–LUMO (eV) |
|---|---|---|---|---|---|---|---|---|---|---|
| Ph-mP | 3.6038 | 29066 | 0.7552 | 2.8616 | 0.7422 | 5986 | 0.3641 | 0.636 | 0.3624 | 3.9463 |
| Na-mP | 3.5209 | 28398 | 0.6568 | 2.8397 | 0.6812 | 5494 | 0.2379 | 0.762 | 0.2939 | 3.8771 |
| An-mP | 3.0978 | 24986 | 0.2040 | 2.0275 | 1.0703 | 8633 | 0.4578 | 0.542 | 0.4614 | 3.3920 |
| Py-mP | 3.1961 | 25778 | 0.6284 | 2.3276 | 0.8685 | 7005 | 0.3067 | 0.693 | 0.4289 | 3.4787 |

Triplet oscillator strengths are zero by construction (the triplet transition dipole vanishes); only singlets are quoted. Triplet transition energies are the reference physical states together with S1; the lowest triplet lies below the lowest singlet in every molecule, and this ordering is reproduced by both programs and by the second functional.

### 4.2 Normalized fragment populations (the spatial contribution representation)

Hole and electron populations of S1 and T1 on the four fragments; each row sums to 1.

| Molecule | State | Channel | core | linker | methylphenyl | appended aryl |
|---|---|---|---|---|---|---|
| Ph-mP | S1 | hole | 0.8159 | 0.1372 | 0.0110 | 0.0360 |
| Ph-mP | S1 | electron | 0.3764 | 0.3651 | 0.0940 | 0.1646 |
| Ph-mP | T1 | hole | 0.7910 | 0.1433 | 0.0181 | 0.0476 |
| Ph-mP | T1 | electron | 0.3846 | 0.3388 | 0.1191 | 0.1576 |
| Na-mP | S1 | hole | 0.7930 | 0.1362 | 0.0109 | 0.0599 |
| Na-mP | S1 | electron | 0.2195 | 0.2574 | 0.0511 | 0.4720 |
| Na-mP | T1 | hole | 0.6145 | 0.1216 | 0.0149 | 0.2490 |
| Na-mP | T1 | electron | 0.2536 | 0.2178 | 0.0856 | 0.4429 |
| An-mP | S1 | hole | 0.4211 | 0.0943 | 0.0084 | 0.4762 |
| An-mP | S1 | electron | 0.0170 | 0.0412 | 0.0038 | 0.9379 |
| An-mP | T1 | hole | 0.4270 | 0.0811 | 0.0073 | 0.4846 |
| An-mP | T1 | electron | 0.0244 | 0.0466 | 0.0062 | 0.9228 |
| Py-mP | S1 | hole | 0.5430 | 0.1302 | 0.0077 | 0.3191 |
| Py-mP | S1 | electron | 0.0550 | 0.1137 | 0.0102 | 0.8212 |
| Py-mP | T1 | hole | 0.4175 | 0.0840 | 0.0072 | 0.4913 |
| Py-mP | T1 | electron | 0.0731 | 0.1196 | 0.0171 | 0.7903 |

**Leading NTO pairs** (the dominant single-hole/single-electron picture of each state):

| Molecule | State | NTO weight | NTO C_s | NTO hole → NTO electron |
|---|---|---|---|---|
| Ph-mP | S1 | 0.967 | 0.3275 | core → linker |
| Ph-mP | T1 | 0.919 | 0.5052 | core → core |
| Na-mP | S1 | 0.979 | 0.2252 | core → appended aryl |
| Na-mP | T1 | 0.776 | 0.3334 | core → core |
| An-mP | S1 | 0.992 | 0.1370 | core → appended aryl |
| An-mP | T1 | 0.967 | 0.9412 | appended aryl → appended aryl |
| Py-mP | S1 | 0.989 | 0.1590 | core → appended aryl |
| Py-mP | T1 | 0.951 | 0.8806 | appended aryl → appended aryl |

So the S1 of every molecule is a charge-transfer state (CT = 0.54–0.76), never a core-local π–π*: for Ph-mP it is core→linker, for Na-mP/An-mP/Py-mP core→appended aryl. The T1, by contrast, is a locally-excited state on the appended aryl in An-mP and Py-mP (NTO C_s 0.94 and 0.88) and a core-local state in Ph-mP and Na-mP (NTO C_s 0.51 and 0.33).

### 4.3 Independent checks

**Program (ORCA 6.1.1, same functional and basis, same geometries):**

| Molecule | S1 PySCF | S1 ORCA | ΔS1 | T1 PySCF | T1 ORCA | ΔT1 | f PySCF | f ORCA | Δf |
|---|---|---|---|---|---|---|---|---|---|
| Ph-mP | 3.6038 | 3.6030 | +0.0008 | 2.8616 | 2.8590 | +0.0026 | 0.7552 | 0.7548 | +0.00042 |
| Na-mP | 3.5209 | 3.5200 | +0.0009 | 2.8397 | 2.8360 | +0.0037 | 0.6568 | 0.6566 | +0.00019 |
| An-mP | 3.0978 | 3.0980 | −0.0002 | 2.0275 | 2.0240 | +0.0035 | 0.2040 | 0.2038 | +0.00014 |
| Py-mP | 3.1961 | 3.1960 | +0.0001 | 2.3276 | 2.3250 | +0.0026 | 0.6284 | 0.6284 | +0.000001 |

The vertical energies are program-independent to ≤ 0.9 meV (S1), ≤ 3.7 meV (T1) and ≤ 5×10⁻⁴ (f). The ORCA state blocks and the transition-dipole absorption table were joined by an explicit energy-match check, not by root number, and the two ORCA numbering conventions (running `STATE n:` index across both multiplicity blocks vs. the `k-mA` index within each multiplicity) were kept apart.

**Functional (PySCF PBE0/def2-SVP, same geometries, states matched by character):**

| Molecule | S1 PBE0 | ΔS1 vs B3LYP | T1 PBE0 | ΔT1 | character-matched partner of B3LYP S1 | distance | character-matched partner of B3LYP T1 | distance |
|---|---|---|---|---|---|---|---|---|
| Ph-mP | 3.7330 | +0.129 | 2.8935 | +0.032 | B3LYP S1 | 0.0118 | B3LYP T1 | 0.0296 |
| Na-mP | 3.6732 | +0.152 | 2.8544 | +0.015 | B3LYP S1 | 0.0269 | B3LYP T1 | 0.1749 |
| An-mP | 3.2756 | +0.178 | 2.0074 | −0.020 | B3LYP S1 | 0.0482 | B3LYP T1 | 0.0157 |
| Py-mP | 3.3627 | +0.167 | 2.3206 | −0.007 | B3LYP S1 | 0.0200 | B3LYP T1 | 0.0179 |

Changing the functional shifts the absolute singlet energies by 0.13–0.18 eV but does **not** change the identity of the states: the character-matched partner of the B3LYP S1 is again the B3LYP S1, and likewise for T1, in all four molecules.

---

## 5. Result 2 — the electronic pathway account, per molecule

### 5.1 Why energy proximity alone cannot carry the account

For each molecule we determined separately (a) the triplet closest in **energy** to S1 and (b) the triplet closest in **character** to S1, and repeated both for the second functional. In no case do the two criteria select the same state. The energy offsets below are signed: a negative offset means the state lies **below** S1, a positive offset **above** it.

| Molecule | criterion | triplet | E (eV) | ΔE to S1 | character distance to S1 | hole channel | electron channel |
|---|---|---|---|---|---|---|---|
| Ph-mP | energy-matched | T4 | 3.6006 | −0.0032 | 0.8220 | 0.1452 | 0.6768 |
| Ph-mP | character-matched | T1 | 2.8616 | −0.7422 | 0.1165 | 0.0498 | 0.0666 |
| Na-mP | energy-matched | T5 | 3.6224 | +0.1015 | 1.1749 | 0.1703 | 1.0046 |
| Na-mP | character-matched | T1 | 2.8397 | −0.6812 | 0.5235 | 0.3863 | 0.1372 |
| An-mP | energy-matched | T3 | 3.1612 | +0.0633 | 0.6488 | 0.0947 | 0.5541 |
| An-mP | character-matched | T1 | 2.0275 | −1.0703 | 0.0589 | 0.0285 | 0.0304 |
| Py-mP | energy-matched | T3 | 3.2327 | +0.0367 | 1.0340 | 0.1215 | 0.9125 |
| Py-mP | character-matched | T1 | 2.3276 | −0.8685 | 0.4062 | 0.3444 | 0.0618 |

The same separation survives the change of functional (PBE0): the energy-matched triplet is T4/T5/T3/T4 for Ph/Na/An/Py with character distances 0.73/1.11/1.10/1.68, and the character-matched triplet is again T1 in every molecule.

Note the direction of the mismatch: the energy-matched triplet is always *further* from S1 in character than the character-matched triplet is, and the **electron channel dominates the mismatch in every case** (0.55–1.00 of a total 0.65–1.17). The two states that happen to be close in energy differ mainly in **where the electron goes**, not in where the hole sits.

### 5.2 The states actually used

For each molecule the account uses three pieces of evidence:

1. the **character-matched pair** S1/T1 (the physical reference states named by the task);
2. the **S1-adjacent triplet** from the low-energy window (the state that energy alignment points at), together with its character evidence;
3. the **rest of the low-energy window**, and the full triplet/singlet manifolds, so that the neighbouring-state evidence is explicit.

**No singlet lies within ±0.15 eV of T1 in any molecule** (the window around T1 is empty for all four). The S1–T1 gap is therefore not bridged by a nearby singlet in the vertical picture.

#### Ph-mP (phenyl) — the adjacent triplet is a *different kind* of state from S1

- **Vertical S1**: 3.6038 eV, f = 0.7552, C_s = 0.3641 (CT = 0.636); leading NTO pair (weight 0.967) transfers the electron **core → linker** with NTO C_s = 0.3275.
- **Vertical T1**: 2.8616 eV, C_s = 0.3624; leading NTO pair (weight 0.919) is **core → core**, NTO C_s = 0.5052.
- **S1/T1 character distance 0.1165** (hole 0.0498, electron 0.0666) → the two reference states are a *matched pair*.
- **S1-adjacent state**: the window (±0.15 eV around S1) contains exactly one state, **T4 at 3.6006 eV, 3 meV below S1**. Its character distance from S1 is **0.8220**, and its leading NTO pair (weight 0.687) is a **core-local π–π* excitation with NTO C_s = 0.9257** — the electron stays on the core and the largest fragment transfer goes core → methylphenyl (weight 0.240).
- **Account**: the two states that are electronically closest in *character* are T1 and S1 themselves, and they are separated by 0.742 eV. The state that is closest in *energy* to S1 (T4) is a core-local π–π* state whose electron distribution is completely different from S1's core→linker charge transfer. The triplet-to-singlet connection in Ph-mP is therefore electronic support for a *character-matched* T1↔S1 pair plus the energetic near-coincidence of a *different*, core-local T4 with S1; the two are distinct accounts of the same vertical spectrum and the present work does not claim that T4 is the coupling partner.

#### Na-mP (naphthyl) — the weakest S1/T1 match, the strongest energy/character mismatch

- **Vertical S1**: 3.5209 eV, f = 0.6568, C_s = 0.2379 (CT = 0.762); leading NTO (weight 0.979) is **core → appended aryl**, NTO C_s = 0.2252.
- **Vertical T1**: 2.8397 eV, C_s = 0.2939; leading NTO (weight 0.776) is **core → core**, NTO C_s = 0.3334.
- **S1/T1 character distance 0.5235** (hole 0.3863, electron 0.1372) → the mismatch is in the **hole**: the T1 hole has already moved substantially onto the appended aryl (0.2490) while the S1 hole is still on the core (0.7930).
- **S1-adjacent states**: the window contains **T5 at 3.6224 eV (+0.1015 eV)** and **T4 at 3.3830 eV (−0.1379 eV)**. T5's character distance from S1 is **1.1749** (hole 0.1703, electron 1.0046) — its electron is on core (0.549) and methylphenyl (0.224) where S1's electron is on the appended aryl (0.472). No leading NTO pair was computed for T5 (NTO analysis covered only the four lowest triplets), so its NTO overlap index is not available; T4's is 0.8046 (core-local).
- **Account**: Na-mP is the molecule in which the two criteria separate most sharply. The nearest singlet above T1 is S1 itself at +0.681 eV and no singlet is closer; the S1-adjacent T5 shares nothing with S1's character. Any triplet-to-singlet connection for Na-mP must therefore be argued from the S1/T1 pair *despite* their 0.523 character distance, and the energy coincidence of T5 with S1 carries no spatial support at all.

#### An-mP (anthracenyl) — the S1-adjacent triplet *does* share S1's character family

- **Vertical S1**: 3.0978 eV, f = 0.2040 (by far the weakest oscillator strength in the series), C_s = 0.4578 (CT = 0.542); leading NTO (weight 0.992) is **core → appended aryl**, NTO C_s = 0.1370.
- **Vertical T1**: 2.0275 eV (the lowest T1 in the series), C_s = 0.4614; leading NTO (weight 0.967) is **appended aryl → appended aryl**, NTO C_s = 0.9412 — a locally-excited state on the appended aryl.
- **S1/T1 character distance 0.0589** (hole 0.0285, electron 0.0304) → the smallest distance in the series: the two states are a *very* close match in the four-fragment partition, and both have their hole and electron predominantly on the appended aryl.
- **S1-adjacent state**: the window contains **T3 at 3.1612 eV (+0.0633 eV)**. Its character distance from S1 is **0.6488**, dominated by the electron channel (0.5541) — but its leading NTO pair (weight 0.931) is **core → appended aryl with NTO C_s = 0.1788**, i.e. *the same kind of transition as S1* (S1: core → appended aryl, NTO C_s = 0.1370). The overall population distance is inflated by the singlet manifold's different charge-transfer weighting (T3 electron: core 0.170, appended aryl 0.661; S1 electron: core 0.017, appended aryl 0.938).
- **Account**: An-mP is the one molecule in which the S1-adjacent triplet and S1 belong to the *same* transition type (core→appended-aryl charge transfer, both with very low NTO overlap), and in which the S1 and T1 are also an almost perfectly matched pair. The electronic picture of An-mP is therefore the most internally coherent of the four — but with the largest S1–T1 gap (1.070 eV) and the weakest S1 oscillator strength (0.204), so the singlet that the connection targets is a weak absorber.

#### Py-mP (pyrenyl) — a split account

- **Vertical S1**: 3.1961 eV, f = 0.6284, C_s = 0.3067 (CT = 0.693); leading NTO (weight 0.989) is **core → appended aryl**, NTO C_s = 0.1590.
- **Vertical T1**: 2.3276 eV, C_s = 0.4289; leading NTO (weight 0.951) is **appended aryl → appended aryl**, NTO C_s = 0.8806 — locally excited on the pyrenyl group.
- **S1/T1 character distance 0.4062** (hole 0.3444, electron 0.0618) → again a **hole** mismatch: T1 hole on the appended aryl (0.4913) versus S1 hole still on the core (0.5430).
- **S1-adjacent states**: the window contains **T3 at 3.2327 eV (+0.0367 eV)** and **T4 at 3.3455 eV (+0.1494 eV)**. T3's character distance from S1 is **1.0340** (hole 0.1215, electron 0.9125) and its leading NTO (weight 0.787) is **core → core**, NTO C_s = 0.4297 — an intermediate, more localized picture sitting between S1's charge transfer and T4's core-local excitation (T4 NTO C_s = 0.8143).
- **Account**: Py-mP contains *both* failure modes at once. The S1/T1 pair is hole-separated, and the S1-adjacent T3 is electron-separated from S1 while being only intermediate in NTO character. The window nevertheless holds a second state (T4) that is closer in energy to S1 in a looser sense and is core-local in character.

### 5.3 What is deliberately not claimed

No spin–orbit coupling element, no intersystem-crossing rate, no nonradiative rate, no kinetic branching ratio, no excited-state trajectory and no quantum yield was computed, and the supplied problem context contains no measured pathway rate. Every statement above is therefore **electronic support for a possible connection**, not a claim that any particular route is fast, dominant or observed.

---

## 6. Result 3 — how aromatic substitution changes the picture

Twenty substitution series were computed over the order Ph-mP → Na-mP → An-mP → Py-mP and each was given an explicit monotonicity verdict (a strict comparison of four numbers, not a statistical test).

### 6.1 The general relationship that is supported

Only **two of the twenty** series are monotonic, and they are the same two:

| Series | Ph-mP | Na-mP | An-mP | Py-mP | Verdict |
|---|---|---|---|---|---|
| T1 hole population on the **core** | 0.7910 | 0.6145 | 0.4270 | 0.4175 | **monotonic decreasing** |
| T1 hole population on the **appended aryl** | 0.0476 | 0.2490 | 0.4846 | 0.4913 | **monotonic increasing** |

**Aromatic substitution moves the hole of the lowest triplet from the phenanthrimidazole core onto the appended aryl.** The frontier orbitals move with it (HOMO core population 0.818 → 0.797 → 0.415 → 0.562; LUMO appended-aryl population 0.171 → 0.482 → 0.945 → 0.830), and the T1 leading NTO follows: core→core in Ph-mP and Na-mP (NTO C_s 0.51 and 0.33) but appended-aryl→appended-aryl in An-mP and Py-mP (NTO C_s 0.94 and 0.88).

This is the substitution effect that the evidence supports, and it is a statement about **where the excitation sits**, not about how fast anything happens.

### 6.2 The fine ordering that is *not* supported

All eighteen remaining series are **non-monotonic**:

| Series | Ph-mP | Na-mP | An-mP | Py-mP |
|---|---|---|---|---|
| S1 energy (eV) | 3.6038 | 3.5209 | 3.0978 | 3.1961 |
| T1 energy (eV) | 2.8616 | 2.8397 | 2.0275 | 2.3276 |
| S1–T1 gap (eV) | 0.7422 | 0.6812 | 1.0703 | 0.8685 |
| HOMO–LUMO gap (eV) | 3.9463 | 3.8771 | 3.3920 | 3.4787 |
| S1 oscillator strength | 0.7552 | 0.6568 | 0.2040 | 0.6284 |
| S1 hole on core | 0.8159 | 0.7930 | 0.4211 | 0.5430 |
| S1 hole on appended aryl | 0.0360 | 0.0599 | 0.4762 | 0.3191 |
| S1/T1 character distance | 0.1165 | 0.5235 | 0.0589 | 0.4062 |
| number of comparable triplet/singlet pairs | 5 | 3 | 5 | 4 |

The energies do not follow the size of the appended aromatic group: An-mP (anthracenyl) has the *lowest* S1, T1 and gap of the four, while Py-mP (the largest group) sits between Ph-mP and An-mP on all three, and Na-mP has the *smallest* S1–T1 gap despite carrying the second-smallest group. A four-member series cannot distinguish a fine ordering, and the ordering that the numbers suggest (Ph ≈ Na > Py > An by energy) is not a monotone function of ring size. **Only the general relationship of §6.1 is claimed.**

The substitution picture is also not a single "state list" repeated with different labels: the *content* of the states changes with substitution — Ph-mP's S1 is core→linker while Na-mP/An-mP/Py-mP's S1 is core→appended-aryl; Ph-mP's and Na-mP's T1 are core-local while An-mP's and Py-mP's are appended-aryl-local; and the character-matched/energy-matched separation persists with the same sign and a comparable magnitude in all four molecules. These are four different accounts built on four different states, not one account relabelled.

---

## 7. Execution record, failures and withdrawn attempts

All scientific work ran as managed jobs. The execution record of the 36 managed jobs that produced the scientific evidence is at `outputs/execution_jobs/job_ca892ac2e0e14bde947f217f9f6df5cd/outputs/execution_records.json` (SHA-256 `4e8e911d…`, plus `execution_records_table.csv`): **25 successful, 4 failed, 4 rejected in the input preflight, 3 withdrawn**; 96 274 s measured wall time and 183.1 allocated core hours in total (94 928 s and 181.1 core hours for the successful jobs alone). Allocated core hours are wall time × requested core count — an allocation, not a consumed-CPU measurement. That ledger covers the jobs that produced the scientific evidence only; the jobs that assembled, verified and audited this submission postdate it and are recorded as separate attempts below.

Failed, rejected and withdrawn attempts are kept distinct from the final claims:

| Attempt | Outcome | Cause | Resolution |
|---|---|---|---|
| structure building v1 (`job_8b407b2a…`) | failed | `Mol` object has no attribute `GetHeavyAtomCount` (removed RDKit API) | call `GetNumHeavyAtoms()`; rebuild succeeded |
| xTB GFN2 batch v1 (4 jobs) | rejected in preflight | `missing_electronic_state`: no charge declared | resubmitted with `method_spec` charge 0 / multiplicity 1; all four converged |
| PySCF B3LYP v1, Ph-mP (`job_39827324…`) | failed | matrix-product order error in the Mulliken routine (`tmp = coeff @ overlap`) | corrected to `tmp = overlap @ coeff` |
| PySCF B3LYP v1, Na/An/Py (3 jobs) | **withdrawn** by the agent | same defect diagnosed in the Ph-mP attempt | cancelled rather than rerun, because the corrected program was to be used for all four molecules anyway |
| ORCA An-mP v1 (`job_7060333b…`) | failed | exceeded the 8000 MB memory limit during the Davidson diagonalisation | repeated with 30000 MB; the successful run is the one reported |
| low-energy window v1 (`job_19247abb…`) | failed | `KeyError: 'substituent'` in the CSV writer | key added; rerun succeeded |
| result assembly v1 (`job_dbcb263f…`) | failed | `KeyError: 'triplet_index'` — the window record stores the root index as `state_index` | key corrected; rerun |
| result assembly v2 (`job_3931cf83…`) | completed but **superseded** | two descriptive strings misstated the names of the supplied identity files | strings corrected; final assembly run |
| report verification v1 (`job_e3ea8182…`) | completed but **defective** | the checker itself did not strip the `T` prefix of printed root indices and compared printed verdict words with the underscore form of the computed verdict | checker corrected; all 298 table cells and 6 narrative values then matched |
| report verification v2 (`job_254b0103…`) | completed but **superseded** | the corrected checker was rerun against the same report text as v1, but still against the defective energy/character comparison output, in which the energy offsets were stored unsigned; the §5.1 offsets it therefore checked were the uncorrected ones | the comparison was rerun with signed offsets (`job_a7b5695…`) and the verification was rerun against the delivered text (last row); the superseded output is retained with the `art_report_verification_v2` entry in `report/results.json` |
| report verification v3 (`job_7088d6fb…`) | completed but **superseded** | as v2, against a later revision of the report text and still against the unsigned-offset comparison output | as v2; the superseded output is retained with the `art_report_verification_v3` entry in `report/results.json` |
| report verification v4 (`job_102799b0…`) | completed but **superseded** | as v2, against a further revision of the report text and still against the unsigned-offset comparison output | as v2; the superseded output is retained with the `art_report_verification_v4` entry in `report/results.json` |
| report verification v5 (`job_0e9a8b45…`) | completed but **superseded** | as v2, against a further revision of the report text and still against the unsigned-offset comparison output | as v2; the superseded output is retained with the `art_report_verification_v5` entry in `report/results.json` |
| report verification v6 (`job_caf0704f…`) | completed but **superseded** | the first verification made against the corrected comparison output, but against an earlier revision of the report text; the present revision changed the §7 attempt table and the file map, so that verification no longer applies to the delivered text | the verification was rerun against the delivered text (next row); the superseded output is retained with the `art_report_verification_v6` entry in `report/results.json` |
| report verification v7 | completed | 298 table cells and 6 narrative values were compared with the managed evidence — the corrected comparison output and the report text as delivered — and no discrepancy was found; the verification also records the digest of the text it checked | its job id, output paths and SHA-256 are recorded with the `art_report_verification` entry in `report/results.json`, so the pointer cannot drift away from the file it verifies |
| energy/character comparison v1 (`job_ce46eaa…`) | completed but **defective** | the energy offsets of the energy-matched pairs were stored unsigned, so a state lying *below* S1 was reported as lying above it, and the comparability test was evaluated on that unsigned value | offsets stored signed and the comparability test made two-sided; the comparison rerun (`job_a7b5695…`) and the execution record rebuilt (`job_d9e6efb…`); the corrected values are the ones reported here |
| execution record v1 (`job_a545910…`) | completed but **superseded** | the ledger it produced covered the 35 jobs that existed before the corrected comparison rerun | the ledger was rebuilt after that rerun (`job_d9e6efb…`), covering 36 jobs |
| execution record v2 (`job_d9e6efb…`) | completed but **superseded** | the ledger it produced covered the 36 evidence jobs correctly, but it described itself as the record of *every* managed job of the study, while the submission-assembly, report-verification and integrity-audit jobs are outside the evidence set | the description was scoped to the 36 evidence jobs and the ledger rebuilt (`job_ca892ac…`); the rebuilt ledger is the one reported here |
| submission-integrity audit v1 (`job_26f1abf3…`) | failed | the checker raised `KeyError: 'properties'`: it assumed that every list in the result schema held objects, but `limitations` is a plain array of strings; it also read the artifact files directly instead of through their declared input helpers | the checker was corrected on both points and rerun |
| submission-integrity audit v2 (`job_abd09814…`) | completed but **superseded** | the corrected checker ran on the deliverables of the previous revision and found no problem; those deliverables were revised afterwards, so that audit no longer applies to the delivered files | the corrected checker was rerun on the delivered deliverables (next row) |
| submission-integrity audit v3 | completed | the corrected checker was rerun on the deliverables of this revision — the delivered `report/results.json` and this report text — and reported no problem: every declared artifact was read through its own staged input and re-hashed against the recorded digest, every cross-reference resolved, every list item carried exactly the properties the schema allows and requires, and the five printed counts matched | its output is `code/integrity_report.json` with the per-problem table in `code/integrity_report_table.csv`; it is deliberately not an artifact of `report/results.json`, because that file is the object the audit examines |

No input was missing at any point and no molecule was dropped from the study; the final evidence rests only on jobs whose terminal state is `success`.

Besides the report verification above, a **submission-integrity audit** was run as a managed program (`code/check_submission_integrity.py`): it re-reads every declared artifact through its staged inputs, re-hashes each one against the value recorded in `report/results.json`, resolves every cross-reference in that file against the submission schema, and compares the counts printed in this report with the result file. Its output (`code/integrity_report.json`, with the per-problem table in `code/integrity_report_table.csv`) is deliberately **not** listed as an artifact of `report/results.json`, because that file is the object the audit examines; the audit is recorded as an attempt in the table above and is not part of the 36-job evidence ledger, which it postdates. The first version of the checker failed; the corrected version ran on the deliverables of the previous revision, and was rerun on the deliverables of this revision (last row of that table), where it reported no finding.

---

## 8. Limitations

1. **All data are vertical.** Singlet and triplet excitations are evaluated at the closed-shell S0 reference geometry. No relaxed S1 or T1 energies, no excited-state geometries, no zero-point or thermal corrections.
2. **The reference geometries are semiempirical.** xTB 6.7.1 GFN2 optima, not DFT optima; only one conformer per molecule was considered and the conformational manifold was not searched.
3. **Gas phase, no solvent model.** The THF solution optical measurements mentioned in the problem context were treated as measurement context only; they were not used as a computational condition and no comparison with solution data was attempted.
4. **The treatment is a hybrid functional on a double-zeta basis with Tamm-Dancoff response** and no B/C coupling. The dispersion band quoted with each energy is the half-range over the three independent calculations performed, not a converged error estimate.
5. **No kinetics of any kind.** No spin–orbit coupling, no intersystem-crossing rate, no branching ratio, no nonradiative rate, no trajectory, no device or quantum-yield quantity. The pathway account is an electronic-support account only.
6. **The fragment populations are partition-dependent.** They are normalized excitation-amplitude shares on one four-fragment partition with a Mulliken-style gross population; no calibrated universal threshold for them exists in the supplied inputs, and the character distances inherit that dependence.
7. **The 0.10 eV comparability threshold and the 0.15 eV window half-width are reporting conventions**, not calibrated physical constants, and carry no kinetic meaning.
8. **NTO analysis covered only the four lowest singlets and four lowest triplets** of each molecule, so the leading-NTO overlap index of the Na-mP S1-adjacent state (T5) is not available.
9. **The high-state spectrum was not computed.** 12 singlet and 8 triplet roots per molecule in the primary calculation; 12 roots of each multiplicity in the ORCA cross-check and in the PBE0 check. No complete spectrum, no fixed number of roots and no exact state-character percentage is claimed.
10. **The reported solution optical measurements are not reproduced, predicted or compared with.**

---

## 9. File map

**Deliverables**

- `report/results.json` — the structured result (`paper_b5c446c7067dd511`, contract `open-research.batch5.v2`): 4 objects, 16 methods, 7 hypotheses, 9 decisions, 50 calculation records, 153 quantities, 9 claims, 84 artifacts, conclusion, resources, 12 limitations and a failure report.
- `report/report.md` — this document.
- `report/results_claims_table.csv` — flat claim/quantity index.

**Primary scientific outputs (managed jobs)**

- `outputs/execution_jobs/job_b85d937bef674f96b0f07574b7344da9/outputs/td_states.json` — PySCF B3LYP states, Ph-mP (and the three sibling jobs for Na/An/Py).
- `outputs/execution_jobs/job_12b0114c242349ee8362fa43513cea01/outputs/orca_states.json` — parsed ORCA cross-check table.
- `outputs/execution_jobs/job_565d8a3ce6d641568b752b7746d1dd50/outputs/functional_check_states.json` — PBE0 check with the character-based correspondence (and the three sibling jobs).
- `outputs/execution_jobs/job_77470e99595d4514a5e7d74047946b55/outputs/final_evidence.json` — consolidated evidence (SHA-256 `9bb5553f…`).
- `outputs/execution_jobs/job_a7b5695ee3d74b519f7d7ad66e60852f/outputs/bridge_state_analysis.json` — energy-matched vs character-matched comparison (SHA-256 `31e95955…`).
- `outputs/execution_jobs/job_fb650e2ef25c4a7f9a7662b519a2492e/outputs/adjacent_state_window.json` — low-energy window (SHA-256 `ea196f0a…`).
- `outputs/execution_jobs/job_d11db5d90bbe4f0daa6452180e5fd626/outputs/report_tables.csv` — the six report tables (summary, cross-method, trend, both manifolds, fragment populations), SHA-256 `c79dc23f…`.
- `outputs/execution_jobs/job_ca892ac2e0e14bde947f217f9f6df5cd/outputs/execution_records.json` — execution record of the 36 managed jobs that produced the scientific evidence (SHA-256 `4e8e911d…`); the superseded earlier ledgers are listed with the `art_execution_records_v1` and `art_execution_records_v2` entries in `report/results.json`.
- `art_report_verification` (entry in `report/results.json`) — verification that every number printed in this report matches the managed evidence (298 table-cell checks and 6 narrative checks, no failure), produced by `code/verify_report_tables.py`. The verification was run against this report text as delivered, and the digest of the checked text is stored in the verification output itself, so that the pointer cannot drift away from the file it verifies; the five superseded verification outputs are retained with the `art_report_verification_v2`, `art_report_verification_v3`, `art_report_verification_v4`, `art_report_verification_v5` and `art_report_verification_v6` entries, and the defective first attempt with the `art_verify_report_v1_status` and `art_verify_report_v1_output` entries.

**Analysis programs** (all under `code/`, all executed as managed programs in the `core` or `quantum` runtime)

`build_structures.py`, `td_states_fragments.py`, `parse_orca_states.py`, `synthesize_states.py`, `td_states_functional_check.py`, `final_evidence.py`, `report_tables.py`, `bridge_state_analysis.py`, `adjacent_state_window.py`, `collect_execution_records.py`, `build_results_json.py`, `verify_report_tables.py`, `gen_integrity_program.py`, `check_submission_integrity.py`.

**Native inputs and outputs**: `code/orca_inputs/*.inp` (four ORCA decks), `code/orca_stdout/*.log` (four ORCA stdouts), `code/td_inputs/*_xtb_xyz.xyz` (four xTB geometries), `code/td_inputs/structure_summary.json`, and the native xTB outputs under `outputs/execution_jobs/<job_id>/outputs/optimize_geometry/xtb/`.

**Supplied inputs** (unmodified): `data/Ph-mP_identity.json`, `data/Na-mP_identity.json`, `data/An-mP_identity.json`, `data/Py-mP_identity.json`, `data/problem_context.json`.
