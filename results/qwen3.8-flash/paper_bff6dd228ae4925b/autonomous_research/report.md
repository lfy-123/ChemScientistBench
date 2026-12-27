# Charge-separation destinations in cages C_P and C_T — final report

**Question.** Which ligand or metal charge-separation destinations are energetically
plausible in cages C_P = cis-[Pd₂(P)₂(F)₂]⁴⁺ and C_T = cis-[Pd₂(T)₂(F)₂]⁴⁺ under explicit
physical references, and how robust are their relative driving tendencies to the supplied
inputs and remaining model uncertainty?

All calculations were run as observable managed jobs (native `xtb`/`orca` submissions,
typed Action batches, and `submit_analysis_program` programs in the `core` runtime) under
the 48-CPU / 204 800 MiB envelope, 0 GPU. `data/` was not modified.

---

## 1. Structural accommodation of the cis-M₂L₄ topology

**Method.** RDKit ETKDGv3 + MMFF94 conformer ensembles (120/conf, seed 20261130) for free
P/T/F; N-pinned placement (terminal pyridyl N held by position constraints, maxDispl
0.02 Å, k = 500) on a rigid lantern template (R_Pd–N = 2.05 Å, square twist φ = 45°,
lateral offset w = 1.569 Å, shared N···N chord, donor at sites k = 0,1 and F at k = 2,3);
clash-aware greedy roll selection per instance; best over a chord scan. Definitive relaxations:
GFN2-xTB + ALPB(acetonitrile) with `$constraint distance` on all eight Pd–N pairs
(2.05 Å target), native xtb jobs, 6 cores each.

**Result (jobs `job_abe0c23da4cc4dbea67aa3a8ee733fd6`, `job_acfaf05cf6544e9da708360731c60173`,
`job_4630a452d30542df85bb986da42658da`, `job_198715086d234d3a9d3b2ea066bc35f3`,
`job_bdf7bf9d567144e2b02b2c6b9c861981`).**

- Free **P** is a stiff rod: terminal-N chord 18.67 Å (GFN2 relaxed), accessible pinned window only
  ≈19.0–19.5 Å. Free **T** is flexible (window 16.5–20.5 Å, relaxed chord 17.95 Å). Free **F**
  is short/bent (window 13.5–14.5 Å, native 14.25 Å).
- A single shared-chord topology therefore forces the **donors to fold**: in the final
  constrained GFN2 minima the donor chords compress to 15.38/15.41 Å (P in C_P) and
  15.73/15.82 Å (T in C_T) against free-rod values of 18.67 Å (P) and 17.95 Å (T), while F
  chords contract only slightly from their native 14.25 Å to 13.29–13.35 Å. Pd···Pd in the
  relaxed lanterns is 14.40/14.54 Å (twist ≈43–45°; the earlier v6-based metric file lists
  chords 13.94–16.08 Å from its own geometry).
- **All eight Pd–N bonds remain 1.94–2.00 Å** in both constrained GFN2 minima
  (C_P −297.5030 Eₕ, C_T −407.6546 Eₕ); PdN₄ planarity RMSD ≈0.06 Å. An unconstrained
  relaxation of the raw C_T docking detached the arms (3.3–4.7 Å) — a docking-start artifact,
  corrected by the constrained protocol (declared in the method).
- Assembly strain (MMFF94, force-field level, relative): C_P ≈17.7 vs C_T ≈5.1 kcal/mol —
  the rigid phenothiazine rod pays ~3.5× the accommodation cost of the triarylamine; close
  donor–F π contacts (2.7–3.9 Å) form an interlocked heterojunction in both cages.

Artifacts: `outputs/cages/constr/C_P_q4_constr.xyz`, `outputs/cages/constr/C_T_q4_constr.xyz`,
`outputs/analysis/{assembly_report_v8,strain_curves,structural_metrics}.json`,
`outputs/analysis/ligand_chord_table.csv`.

## 2. Ground-state donation / acceptance and chemical origin

**Vertical electron addition** to the relaxed +4 cages (GFN2/ALPB q3 single points
`job_43a2dd70ded44ceaa388c991eec77675`, `job_c6b0aa6a5f614ff987bd0efd91a9a13f`; ORCA
wB97X-D3/def2-SVP def2/J CPCM(MeCN) UKS q3 `job_f09a8fce7c9841a18c913e4c0be48cae`,
`job_e16635540b0541908c3d3b40bdf19d4a` on RKS q4 `job_be111493ae8e4752b2e67842628748b0`,
`job_1095451e5fdf473f9d4136471b42f259`), fragment-resolved Mulliken analysis
(`outputs/analysis/destination_intact_v1.json`):

- **Acceptor = fluorenone carbonyl π\* on F.** GFN2 added-electron charge: F pair −0.848 e
  (C_P), −0.897 e (C_T); Pd core −0.038/−0.042 e. ORCA spin population: F3 0.947 (C_P),
  0.995 (C_T); Pd pair ≤0.0007; the cis-F adjacent to the folded donor dominates.
- **Donor (hole) = the donor arms.** Vertical ionization q5 (GFN2,
  `job_9f5bf3bcc36843b8977e54f1d089a142`, `job_83c52eab9f22440aa0124f71ac9400e0`): P pair
  +0.982 e hole (C_P, max atom = phenothiazine S, 0.148 e), T pair +0.983 e (C_T).
  Cage VIPs 10.03/9.73 eV (GFN2, vertical).
- **Pd(II) is electronically shielded**: RKS q4 Mulliken charges put −0.58 e (ORCA) /
  −0.21 e (GFN2) net on the Pd pair while each ligand carries +1.03…+1.20 e of the +4 —
  redox chemistry is delegated to the π systems. This is the chemical origin of the
  donor→F acceptor preference: dPd-based acceptor orbitals lie far above the F π* in the
  anion manifold of an intact, N₄-wrapped, charge-shielded Pd(II) lantern.

TD-DFT on free donors (corroboration of state character, `job_910b6ccb8726458d98d8a56880a79f9d`,
`job_68062b1006b24b4bbfba32b923ec50da`): lowest bright singlets 3.81 eV (P, f = 0.13) and
3.75 eV (T, f = 1.33), ππ\*/ICT on the donor scaffold — donor-localized as assumed; vertical
absorption energies exceed the emission-based E₀₀ and were **not** substituted for it.

## 3. The four PET channels under the shared balance

ΔG = E_ox(D) − E_red(A) − E_00(D) − E_C (V and eV inputs → eV), E_C = 0.04 eV nominal.

**Pd reference construction (required computed, justified, distinct from the F-assigned
experimental wave).** F0 cages — the two F carbonyls mutated to sp³ CMe₂ (isosteric with T's
fluorene bridges), which annihilates the carbonyl π* acceptor (deck builder
`job_c3aa83364d1f4bf5b0b0441518c52876`; constrained GFN2 opt + q3 vertical SP
`job_09beb7df93e1420fafbcfb65077525e7`, `job_ba4da3dbb1d6428ca5aae9e8de202912`,
`job_0361f46bcc1c40179d002771f3be8d1e`, `job_cd31e6ece26e4c178591dc0e306de069`; ORCA q4/q3
`job_eedb3488f1964a9e9d0f9788cf051dac`, `job_1910d551dfc046c38b30246e4a5226b6`,
`job_da87b9a8b1b84f18a6ffca016cd151af`, `job_89aaa6f8bf884634b7827c7a3f519827`):

δ = VEA(F0) − VEA(intact) at fixed level = the vertical penalty for capture **without** the
carbonyl trap, i.e. a metal/σ-framework-flavored destination proxy. Even in F0 the Pd pair
takes ≤0.061 e (GFN2) / ≤0.008 spin units (ORCA) — the F backbone and donors absorb the rest.
Since the cage CV wave is assigned to the F π* state (Section 2),
**E_red_eff(Pd) = E_red_exp(cage) + δ**:

| cage | E_red_exp (V vs Fc) | δ GFN2 (eV) | E_red_eff GFN2 | δ ORCA (eV) | E_red_eff ORCA |
|---|---|---|---|---|---|
| C_P | −1.60 | −0.411 | **−2.011 V** | −1.122 | **−2.722 V** |
| C_T | −1.49 | −0.439 | **−1.929 V** | −0.999 | **−2.490 V** |

Nominal channel energies (managed analysis `job_99d37ce8e4694fb28c226c1107074f0f` →
`outputs/analysis/pet_channels_final.json`):

| channel | E_ox (V) | E_red (V) | E₀₀ (eV) | E_C (eV) | **ΔG (eV)** |
|---|---|---|---|---|---|
| P\*→F | +0.47 | −1.600 | 2.737 | 0.04 | **−0.707** |
| T\*→F | +0.34 | −1.490 | 2.880 | 0.04 | **−1.090** |
| P\*→Pd (GFN2 anchor) | +0.47 | −2.011 | 2.737 | 0.04 | **−0.296** |
| P\*→Pd (ORCA anchor) | +0.47 | −2.722 | 2.737 | 0.04 | **+0.415** |
| T\*→Pd (GFN2 anchor) | +0.34 | −1.929 | 2.880 | 0.04 | **−0.651** |
| T\*→Pd (ORCA anchor) | +0.34 | −2.490 | 2.880 | 0.04 | **−0.091** |

Consistency anchor: free-F adiabatic EA at GFN2 (gas phase, typed batch) = 6.553 eV vs cage
vertical EAs 8.73/8.63 eV (GFN2) — the +2.1/2.2 eV shift is the expected +4-cage-potential
stabilization (e/4πε₀εr_eff ≈ 2 eV), tying the computed ladder to the experimental wave.

## 4. Plausibility vs kinetics; sensitivity and robustness

**Thermodynamic plausibility (conditional, this work):**
- **P\*→F and T\*→F are plausible**: ΔG stays negative over the full supplied E₀₀ envelopes
  (−0.825…−0.651; −1.100…−1.079 eV) and over the additional ±0.1 V potential probe
  (worst case −0.451; −0.879 eV), and under every E_C scan (0.031–1.04 eV; low-dielectric
  bound makes them *more* favorable, not less: −1.71/−1.85 eV at ε = 2 — the sign cannot flip).
- **Pd channels are marginal and level-dependent**: GFN2-anchored P\*→Pd ΔG ∈ [−0.614, −0.040]
  eV; ORCA-anchored [ +0.097, +0.671 ] eV — the *sign itself* is not robust for C_P.
  T\*→Pd: GFN2 [−0.861, −0.440] (robustly negative within the probe), ORCA [−0.301, +0.121].
- **Destination ordering F ≻ Pd within each cage** (0.41 eV C_P; 0.44 eV C_T GFN2; ≥0.99 eV
  ORCA) is robust in every scanned combination.
- **Cage ordering (T more favorable than P)** by 0.383/0.355 eV: robust to the supplied E₀₀
  envelopes alone (max shrink 0.098 eV); **not** robust to a simultaneous ±0.1 V probe on the
  experimental potentials (allowed shrink 0.498 eV) — a difference of this size could be
  inverted by unquantified potential/transfer-solvent systematics.
- **E_C alternatives, justified from the actual geometries:** the relaxed donor-center→acceptor
  separations are 6.93/10.41 Å (C_P, F/Pd) and 9.00/12.65 Å (C_T). Using the model implicit in
  the supplied 0.04 eV (ε_r = 36.1, E_C = 14.399645/(εr)) gives E_C = 0.058/0.038/0.044/0.032 eV
  — |ΔΔG| ≤ 0.02 eV vs nominal. A low-dielectric interfacial bound (ε_eff = 2) raises E_C to
  0.57–1.04 eV; it strengthens the driving force for all four channels (excluded from the
  nominal table as a bound, not a correction). No total error bar was invented anywhere.

**Kinetics (explicitly out of scope):** nothing here evaluates Marcus reorganization barriers,
electronic coupling, competing relaxation, recombination or assembly kinetics. The close
donor–F π contacts (2.7–3.9 Å) suggest strong coupling for the F destination but that is a
structural observation, not a rate claim; thermodynamic plausibility ≠ observable PET yield.

## 5. Action sequence, backends, key parameters (execution summary)

1. Free-ligand ensembles + cage assembly — analysis runtime `core` (RDKit 2025.9.5,
   ETKDGv3/MMFF94, pins above) → `outputs/analysis/assembly_report_v8.json`.
2. Strain curves, structural metrics — runtime `core` → `strain_curves.json`,
   `structural_metrics.json`.
3. F0 mutation + xcontrol decks — runtime `core` (`job_c3aa83364d1f4bf5b0b0441518c52876`) →
   `outputs/cages/decks/`, `outputs/decks/`.
4. Constrained GFN2 opt q4 (native `xtb`, `--gfn 2 --chrg 4 --uhf 0 --alpb acetonitrile -n 6
   -I xcontrol_*`, 6 cores/8 GB) — intact + F0 cages.
5. Vertical SP q3 (`--chrg 3 --uhf 1`) and q5 (`--chrg 5 --uhf 1`) on the q4 geometries —
   native `xtb`.
6. ORCA single points (native `orca`, `! RKS/UKS wB97X-D3 def2-SVP def2/J
   CPCM(Acetonitrile)`, %pal 12 / %maxcore 3000, 12 cores/36 GB) — q4 and q3 for both intact
   and both F0 cages; TD-DFT (nroots 8, 4 cores/12 GB) on free P/T.
7. Free-ligand redox anchors — typed Action batches (`optimize_geometry`, xtb backend,
   charges 0/+1/−1 and the [Pd(NH₃)₄]²⁺/⁺ model pairs).
8. Destination + ladder + channel analyses — runtime `core` programs
   (`destination_analysis.py`, `destination_f0.py`, `pet_channels_final.py`; submission keys
   `analysis-dest-intact-v1`, `analysis-dest-f0-v1`, `analysis-pet-final-v3`).

Failed/cancelled predecessors (kept in `outputs/execution_jobs/` for provenance): ORCA decks
with `POPULATE` keyword (`job_1782e560…`, `job_88fca92c…`, `job_90407cf5…`, `job_d5735c93…`),
path-resolution xtb failures (`job_9ecb7cf0…`, `job_25fb6a05…`), self-cancelled C_T ORCA runs
on the wrong geometry (`job_44d5a059…`, `job_a3c6136d…` — resubmitted against the constrained
geometry as `job_1095451e…`/`job_e1663554…`), TD-DFT decks with TDDFT on the simple line
(`job_14dda0eb…`, `job_ac07ff92…` — fixed and rerun). Total successful managed compute ≈ 3.2 ×
10⁵ core-seconds; peak simultaneous reservation stayed within 48 cores / 204.8 GB (no GPU).

## 6. Bottom line

Under the shared balance and explicit physical references, **the only energetically plausible
charge-separation destination in both cages is the fluorenone carbonyl π\* of the cis F ligand**
(P\*→F −0.71 eV, T\*→F −1.09 eV nominal; sign robust across every supplied envelope and E_C
scan). A **Pd metal destination is not supported as a robust thermodynamic channel**: with the
computed F0-ladder reference it is marginal (−0.30/−0.65 eV, GFN2 anchor) or endergonic
(+0.42 eV, ORCA anchor), and the direct computed evidence (intact and F0 cages alike) shows the
reduced cage never localizes spin/charge on Pd. The **relative driving tendency C_T > C_P
(≈0.36–0.38 eV) survives the given E₀₀ digitization envelopes but not a ±0.1 V potential probe**,
and the **F-over-Pd destination ordering is robust at both anchors** (≥0.41 eV). All statements
are conditional thermodynamic plausibility for the declared cage models; kinetics are out of
scope, and the free-ligand-optics, cross-solvent, and N-hexyl/N-methyl substitutions remain
declared systematic limitations.
