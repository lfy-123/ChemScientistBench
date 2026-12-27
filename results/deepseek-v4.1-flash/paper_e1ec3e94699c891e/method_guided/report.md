# What connects the luminescence and light-driven ROS behaviour of YBL-OH, YBL and YOL

## Direct answer

The three dyes are the same chromophore with three different decorations. All three are
D–π–A cations: a triarylamine donor, a thiophene–vinyl bridge, and an N-alkylated cationic
heteroaryl acceptor. Their lowest excited singlet is the same kind of state in every
molecule — a strongly allowed donor→acceptor charge-transfer π–π* state — and it lies in the
same energy window:

| Quantity (vertical, at each relaxed S0 geometry, CPCM ethanol) | YBL-OH | YBL | YOL |
|---|---|---|---|
| E_vert(S1) / eV | 2.348 | 2.293 | 2.545 |
| E_vert(S1) equivalent wavelength / nm | 528.0 | 540.7 | 487.2 |
| E_vert(T1) / eV | 1.625 | 1.545 | 1.709 |
| E_vert(T2) / eV | 2.506 | 2.464 | 2.703 |
| E_vert(S2) / eV | 3.363 | 3.323 | 3.616 |
| oscillator strength f(S1) | 1.89 | 1.97 | 2.09 |
| S1 − T1 separation / eV | 0.723 | 0.748 | 0.836 |
| HOMO–LUMO **orbital** gap / eV | 4.355 | 4.296 | 4.638 |
| adiabatic S1–S0 gap / eV | 1.864 | 1.835 | 2.075 |
| vertical S1→S0 at the relaxed S1 geometry / eV | 1.871 | 1.875 | 2.019 |

Reading of the chemistry:

1. **Luminescence.** Because E_vert(S1) = 2.29–2.55 eV lies below the 470 nm (2.638 eV)
   excitation used in the ROS experiment, S1 is directly populated in all three dyes, and
   its very large oscillator strength (1.9–2.1) means the absorbing transition is strongly
   allowed. The long-wavelength fluorescence observation therefore has a single common
   electronic origin. It does **not** by itself explain aggregation sensitivity, which is a
   property of an assembly, not of an isolated cation.
2. **What distinguishes the dyes.** The only genuine electronic discrimination is YBL vs
   YOL: the extra fused benzo ring (pyridinium → quinolinium) raises S1 by 0.25 eV and T1 by
   0.16 eV. The YBL-OH vs YBL difference — a terminal –OH instead of –CH3 — shifts S1 by
   0.055 eV and T1 by 0.080 eV and has no contact with the chromophore. So YBL-OH and YBL
   are electronically almost the same molecule, and YOL is the outlier.
3. **Energetic propensity versus rate.** In all three dyes T1 sits 0.72–0.84 eV below S1 and
   1.55–1.71 eV above S0: a triplet channel is energetically open everywhere, and the
   variation across the set (0.11 eV) is smaller than the variation in S1 itself. That is a
   statement about a potential-energy landscape. No intersystem-crossing rate, spin–orbit
   coupling element, triplet yield, oxygen reaction or ROS yield was computed or is claimed.
   In particular, an energetic argument alone cannot generate a dye-to-dye ranking of ROS
   indicator response, and the observed indicator differences cannot be turned into a
   molecular rate constant from these calculations.

The three energy scales are kept separate throughout and must not be interconverted:
the **orbital gap** is a Kohn–Sham eigenvalue difference (≈4.3–4.6 eV), the **vertical
excitation energy** is a state energy difference at one geometry (2.29–2.55 eV for S1), and
the **adiabatic gap** uses two separately relaxed geometries (1.84–2.08 eV). The orbital gap
is about 2.0 eV larger than E_vert(S1) in every molecule, so using it to rank the dyes would
misstate both the energies and the differences. **No emission energy was computed**: the
1.871/1.875/2.019 eV numbers are vertical de-excitation energies at the relaxed S1
geometry, not measured or predicted fluorescence maxima.

## Species and conditions modelled

| Dye | Cation formula | Acceptor ring | N-substituent | Atoms |
|---|---|---|---|---|
| YBL-OH | C41H41N2OS+ | quinolinium (fused benzo) | –(CH2)8OH | 86 |
| YBL | C42H43N2S+ | quinolinium (fused benzo) | –(CH2)8CH3 | 88 |
| YOL | C38H41N2S+ | pyridinium | –(CH2)8CH3 | 82 |

All calculations are on the isolated singly charged cation, charge +1, singlet ground state.
The bromide counterion was not modelled, so ion pairing is outside the model. Solvent is
implicit CPCM(ethanol) throughout; no explicit solvent molecules, no aggregates, no
concentration dependence, and no temperature other than the 0 K of a static calculation.
The observations refer to DMSO/ethanol mixtures and to PBS with DCFH — those environments
are not represented beyond the ethanol continuum.

## How the numbers were produced

**Ground-state geometries (R0).** ORCA 6.1.1, r2SCAN-3c (def2-mTZVPP) + CPCM(ethanol),
TightOpt. All three converged (`HURRAY`, normal termination), with final energies
−2169.411539369792 / −2133.498304683723 / −1979.887674925444 hartree for YBL-OH / YBL /
YOL. These coordinates define the single reference geometry R0 for every vertical energy,
so vertical energies are like-for-like across molecules. The earlier batch-geometry attempt
failed on a workspace path-resolution defect and was resubmitted; both the failure and the
successful runs are retained.

**Tuned range separation (per molecule).** wB97X/def2-SVP/def2/J RIJCOSX with three-segment
ΔSCF decks (cation; dication for IP; anion for EA), objective
J(γ) = |ε_HOMO + IP| + |ε_LUMO + EA|, scanned 0.050–0.450 bohr⁻¹ with a 0.100–0.200
refinement and a three-point quadratic fit.

* Gas phase: interior minimum for all three —
  γ* = **0.1276** (YBL-OH, J_min 0.032 eV), **0.1266** (YBL, 0.019 eV),
  **0.1347** (YOL, 0.117 eV) bohr⁻¹.
* CPCM(ethanol): **no interior minimum.** J rises monotonically from 1.29–1.31 eV at
  0.050 bohr⁻¹ to 4.47 eV at 0.450 bohr⁻¹ for every molecule, so a solvent-specific
  optimally tuned parameter cannot be defined from ΔSCF IP/EA in implicit solvent.

Production used the gas-phase values (rounded to 0.128 / 0.127 / 0.135 bohr⁻¹). This is
defensible because the tuned γ is a property of the functional/basis combination, and
because the alternative — a γ defined by a divergent objective — is worse. It remains an
approximation: the effect of the solvent on the optimal γ was not quantified.

**Vertical excitation energies.** wB97X/def2-TZVP/def2/J RIJCOSX, CPCM(ethanol),
TightSCF, TDA, 6 singlet and 6 triplet roots, DoNTO, Mulliken analysis of the unrelaxed CIS
densities, at the fixed R0. Definition: E_vert(X) = E_X(R0) − E_S0(R0).
S1 is dominated by HOMO→LUMO (0.80–0.83 weight) with 0.10–0.12 from HOMO−1→LUMO.

**Basis cross-check.** The same calculation with def2-SVP (the level used for the S1
relaxation) gives E_vert(S1) = 2.369 / 2.316 / 2.572 eV and E_vert(T1) = 1.642 / 1.563 /
1.729 eV — 0.021–0.027 eV above TZVP — and S1−T1 within 0.007 eV of TZVP. The basis
component of the error is therefore ≈0.03 eV, smaller than every cross-molecule difference
discussed. This also licenses combining the SVP S1 relaxation with the SVP S0 energy.

**Adiabatic S1 gap.** wB97X/def2-SVP/def2/J RIJCOSX CPCM(ethanol), TDA state 1 relaxation.
All three converged (9, 22 and 9 geometry cycles; YBL was the slow one). E_adia(S1) =
E_S1(R1) − E_S0(R0) = 1.864 / 1.835 / 2.075 eV, using the def2-SVP S0 energy at R0 so that
both terms come from the same Hamiltonian. Never mixed with the r2SCAN-3c S0 energies,
which serve only to define the geometry. Geometric relaxation contributes −0.505 / −0.481 /
−0.497 eV — essentially constant (spread 0.024 eV), so the ordering of the dyes is not a
relaxation artefact.

**Spatial state character.** Two independent pieces of evidence, deliberately not merged:

* *Orbital level* — Loewdin reduced orbital populations per MO (wB97X/def2-SVP, ReducedPop,
  0.1 % print threshold), integrated over the donor / bridge / acceptor fragments.
  HOMO is donor-centred (0.668 / 0.658 / 0.676 donor; only 0.085 / 0.092 / 0.072 acceptor).
  LUMO is acceptor-centred but strongly bridge-delocalised (acceptor 0.606 / 0.564 / 0.497;
  bridge 0.305 / 0.336 / 0.388).
* *State level* — Mulliken fragment charge changes on excitation. S1 transfers
  0.329 / 0.290 / 0.246 e from donor to acceptor (donor +0.329 / +0.337 / +0.336 e).
  T1 transfers much less: 0.200 / 0.179 / 0.153 e, with the bridge gaining
  +0.076 / +0.057 / +0.043 e. The S1/T1 charge-transfer ratio is 1.64 / 1.62 / 1.61.

So S1 is the strongly polar state and T1 is markedly less polar, consistently in all three
molecules. This is why a dye-class label ("CT dye") or a single orbital gap is not an
adequate description: the two manifolds have different spatial character, and the orbital
composition orders the acceptor participation (YBL-OH > YBL > YOL) differently from the
acceptor's chemical size.

**Structure.** Convention-free plane-normal descriptors, because four-atom aryl–aryl
dihedrals are ambiguous up to ring symmetry and one earlier program mislabelled the
vinyl–acceptor torsion by measuring rotation about the C=C instead of the vinyl–aryl single
bond. The triarylamine propeller is the same in all three (mean pairwise ring-plane angle
67.6 / 67.7 / 67.5°, spread 14.6 / 15.7 / 12.7°; N–C bonds 1.412 / 1.412 / 1.413 Å). The
conjugation spine is near-planar for YBL (0.0016 Å RMSD) and YOL (0.0037 Å) but non-planar
for YBL-OH (0.0179 Å; phenyl–acceptor interplane angle 45.1° vs 3.9° and 15.0°).

That YBL-OH distortion is **not** established as a molecular preference. The starting RDKit
conformers differ: YBL-OH started at 30.9° phenyl–acceptor, YBL at 2.6°, YOL at 0.06°. The
YOL geometry *developed* its 15° twist during relaxation (+15.0°), YBL stayed planar
(+1.4°), and YBL-OH largely *retained* what it started with (+14.2°). With one conformer per
molecule, neither a conformational preference nor its absence can be claimed, and no
restricted-intramolecular-motion argument is made.

A geometric screen also rules out an intramolecular hydrogen bond in YBL-OH: the hydroxyl O
is 7.77 Å from the nearest nitrogen and 12.75 Å from sulfur, and no O–H···X angle reaches
120°. This is a geometric criterion only, not an energy decomposition.

## Key intermediate results

* γ*(gas) = 0.1276 / 0.1266 / 0.1347 bohr⁻¹ (YBL-OH / YBL / YOL); J_min = 0.032 / 0.019 /
  0.117 eV. Solvated tuning has no minimum (`outputs/tables/tuning_gamma_table.txt`,
  `outputs/analysis/gamma_fit.json`).
* Vertical energies, oscillator strengths, orbital energies
  (`outputs/analysis/excited_states.json`, `outputs/analysis/energy_ladder.json`).
* Adiabatic gap and relaxation energy (`outputs/analysis/adiabatic_s1.json`).
* Fragment orbital composition (`outputs/analysis/orbital_composition.json`) and fragment
  charge transfer (`outputs/analysis/derived_summary.json`).
* Structural descriptors and the conformer-inheritance test
  (`outputs/analysis/twists_v2.json`, `outputs/analysis/plane_twists.json`,
  `outputs/analysis/conformer_inheritance.json`, `outputs/analysis/hbond_check.json`).

## Where the outputs live

Native inputs and outputs are left at their original job paths. Reproducible summaries are
in `outputs/analysis/`; input decks are in `code/orca_inputs/`; analysis programs are in
`code/`. The full artifact list is in `report/results.json`
(`reproducibility.artifact_index`).

Principal calculations:

| Purpose | Job | Path |
|---|---|---|
| TZVP vertical TD-DFT | job_7647e443…, job_1fcebead…, job_43cc308d… | `outputs/execution_jobs/<job>/stdout.log` |
| SVP basis cross-check | job_f1409a3c…, job_fbda7ef0…, job_b20e6017… | `outputs/execution_jobs/<job>/stdout.log` |
| S1 relaxation | job_f1bdd0ca…, job_95234681…, job_a446d00a… | `outputs/execution_jobs/<job>/stdout.log` |
| S0 single points / ReducedPop | job_4df18d5e…, job_5fe063c4…, job_7012e570… | `outputs/execution_jobs/<job>/stdout.log` |
| Ground-state geometries | job_321ef788…, job_c04fb50c…, job_0e63067a… | `outputs/execution_jobs/<job>/outputs/optimize_geometry/orca/*/job.out` |

## What was not obtained, and why

* **Emission energies.** Not computed: no excited-state frequencies, no vibronic coupling,
  no Stokes shift. The vertical de-excitation numbers are labelled as such.
* **A solvent-tuned γ.** Not obtainable with this objective: the CPCM(ethanol) ΔSCF series
  is monotonic. Reported as a failure rather than replaced silently.
* **Aggregation.** Not modelled at all. The fluorescence-versus-ethanol observation is not
  reproduced; only the common strongly allowed low-energy absorption is explained.
* **Triplet adiabatic energy, ISC rate, SOC, ROS yield.** Out of scope by construction and
  not inferred.
* **Conformational populations.** One conformer per molecule, so the YBL-OH twist is
  unresolved; the change produced by relaxation is reported separately from the starting
  value so the ambiguity is visible.
* Two analysis programs failed (an atom-index `KeyError` and a variable-shadowing bug) and
  one earlier torsion descriptor was found to measure the wrong bond. All were corrected,
  rerun, and the superseded outputs are retained with their stderr logs.

## Resource use

Evaluator envelope 48 CPU cores / 204800 MiB / 0 GPU. Individual ORCA jobs requested 8–16
cores and 12–16 GB and ran at most three at a time. Roughly 35 job-hours of wall time in
total, dominated by the three S1 relaxations (2.8 h YBL-OH, 4.5 h YBL, 1.7 h YOL); the
TZVP production TD-DFT runs took ~24 min each. Analysis programs each completed in seconds.