# Sensitization contrast of IR780, Cy1 and Cy2 and their triplet-energy compatibility with rubrene

Paper `paper_e0791c047a731974`. All numbers below were computed in this run with
ORCA 6.1.1 and are traced to files listed in §7 and in `report/results.json`
(91 artifacts, each with a SHA-256). Experimental facts (7% / 9% / 23% triplet
yields, emission near 557 nm under 830 nm excitation, 10 µM sensitizer and
1.5 mM rubrene in argon-saturated chloroform) are input context from
`data/problem_context.json`; they are used as observations to explain, never as
targets.

---

## 1. Direct answer

**What the electronic structure shows.** At each sensitizer's S0 minimum
(PBE0/def2-TZVP TDA, CPCM chloroform, 10 roots per spin manifold) the vertical
state order is **T1 < S1 < T2** for all four molecules:

| molecule | S1 (eV) | T1 (eV) | T2 (eV) | S1-T1 | T2-T1 | fosc(S1) | λ(S1) (nm) |
|---|---|---|---|---|---|---|---|
| IR780   | 2.104 | 1.012 | 2.256 | 1.092 | 1.244 | 3.15 | 589 |
| Cy1     | 2.050 | 1.001 | 2.209 | 1.049 | 1.208 | 3.25 | 605 |
| Cy2     | 2.081 | 1.148 | 2.273 | 0.933 | 1.125 | 3.54 | 596 |
| rubrene | 2.350 | 1.234 | 2.512 | 1.116 | 1.278 | 0.30 | 528 |

All energies are referred to the electronic S0 energy at the same geometry, same
functional, same basis, same solvent model. S1 and T1 are the *same*
HOMO→LUMO excitation in all three sensitizers (configuration weight 0.945–0.980;
NTO occupation 0.96); T2 is HOMO-1→LUMO (weight 0.81–0.87) for the cyanines and
strongly mixed for rubrene. S1 is the bright state (fosc 3.1–3.5 for the
cyanines, 0.30 for rubrene).

**Electronic adiabatic T1 gaps** (requirement 2), i.e. E_T1(R_T1) - E_S0(R_S0),
electronic energy only, no ZPE or thermal term:

| level | IR780 | Cy1 | Cy2 | rubrene |
|---|---|---|---|---|
| PBE0/def2-TZVP | 0.9765 | 0.9563 | 1.1070 | 0.9766 |
| CAM-B3LYP/def2-TZVP | 0.9460 | 0.9225 | 1.1294 | 1.0385 |
| PBE0/def2-SVP (optimisation level) | 0.9717 | 0.9573 | 1.0920 | 0.9714 |

**Signed donor-minus-rubrene margins** (requirement 4), same definitions on both
sides, PBE0/def2-TZVP: **IR780 -0.0002 eV, Cy1 -0.0203 eV, Cy2 +0.1303 eV.**
The arithmetic is a plain difference of the two gaps in the table above, e.g.
IR780: 0.976459 - 0.976640 = -0.000182 eV; Cy1: 0.956306 - 0.976640 =
-0.020334 eV; Cy2: 1.106968 - 0.976640 = +0.130328 eV. A positive margin means
the donor T1 lies *above* rubrene T1, i.e. transfer to rubrene would be
endothermic by that amount.

**What explains the sensitization contrast.** Not the triplet energy. The
molecule with the largest observed yield (Cy2, 23%) is the only one whose T1
lies clearly *above* rubrene, and ranking by energy compatibility predicts
the wrong order - in fact the inverted one (hypothesis `hyp-energy`, rejected). What orders with the
observed 7% < 9% < 23% is **heavy-element participation in the S1/T1
HOMO→LUMO pair**: 0.022 (Cl in IR780) < 0.054 (I in Cy1) < 0.220 (Se in Cy2).
This is a participation ordering, not an atomic-number ordering: iodine is
heavier than selenium, but in Cy1 the iodine sits mainly in HOMO-1 (24.1% I) -
the donor orbital of T2, not of S1/T1 (2.8% I in HOMO). Cy2's selenium, by
contrast, is in both HOMO (12.9% Se) and LUMO (9.1% Se) of the state that
carries the transition.

**The energy ranking is inverted, and that is testable.** Confronting each
convention with the observed yields makes the failure concrete rather than
rhetorical. Ordering the donors by signed margin (most exergonic first) gives
**Cy1, IR780, Cy2** under every one of A, B and C - the reverse of the observed
7% < 9% < 23% yield order, whose best sensitizer is Cy2 and whose worst is
IR780. Position-by-position agreement is 0 out of 3 under all three
conventions. Triplet-energy compatibility therefore does not merely fail to
rank the yields; it ranks them backwards, and that conclusion is robust to
which rubrene reference is used.

**What the comparison establishes about transfer.** Only an energy statement,
and a weak one: whether donor→rubrene triplet transfer is exergonic,
near-thermoneutral or endergonic, by a margin that this method cannot resolve.
It cannot establish a rate, an efficiency, or that transfer occurs.

**Justification that the margins are *not* resolved.** The sign and magnitude of
every margin depend on the convention used for the rubrene reference, and the
donor and acceptor errors cannot be assumed to cancel:

| convention | IR780 | Cy1 | Cy2 | rubrene reference |
|---|---|---|---|---|
| A: same method, PBE0/def2-TZVP | -0.0002 | -0.0203 | +0.1303 | 0.9766 |
| B: same method, CAM-B3LYP/def2-TZVP | -0.0925 | -0.1160 | +0.0909 | 1.0385 |
| D: same method, PBE0/def2-SVP | +0.0003 | -0.0142 | +0.1206 | 0.9714 |
| C: emission-anchored acceptor | -0.1365 | -0.1567 | -0.0060 | 1.113 |

The emission-anchored convention C is not a calculation but a bound from the
supplied observation: triplet–triplet annihilation can only populate the
emitting rubrene S1 if 2·E_T1(rubrene) ≥ E(557 nm) = 2.2259 eV, so
E_T1(rubrene) ≥ 1.113 eV. Under C all three donors lie at or below rubrene and
Cy2's positive margin disappears.

Two independent findings drive this: (i) rubrene's triplet relaxation is
0.257 eV while the cyanines' is only 0.014–0.033 eV (§3), so the choice between
vertical, adiabatic and ZPE-corrected conventions moves the comparison by more
than the margins themselves; and (ii) the computed rubrene gap (0.977–1.039 eV)
falls 0.07–0.14 eV *below* the emission-implied bound, and 2·E_T1(computed) is
0.27–0.40 eV below the computed rubrene S1 - literally, the computed numbers
would make the observed upconversion endothermic. The acceptor description, not
the donor ordering, is what limits the comparison.

**What *is* resolved** is the donor–donor ordering, which involves no rubrene:
Cy2 lies **+0.130 eV** (PBE0) and **+0.183 eV** (CAM-B3LYP) above IR780, and
**+0.151 / +0.207 eV** above Cy1. The sign of both differences is stable under
the functional change.

---

## 2. Action sequence, software and parameters

Route: `computational_route.md` stages S0 models → vertical manifolds → relaxed
triplets → electronic interpretation → donor/acceptor test. The plan was
followed; one methodological deviation was forced by a diagnosed structure
defect (Cy2, §5).

| stage | what was run | software / model | key parameters |
|---|---|---|---|
| S0 models | 4 geometry optimisations | ORCA 6.1.1, UKS/UKS | PBE0/def2-SVP, def2/J, RIJCOSX, TightSCF, TightOpt, CPCM(chloroform), D3BJ |
| vertical manifolds | 8 TDA jobs (singlet + triplet per molecule) + 1 CAM-B3LYP singlet check | ORCA 6.1.1 | PBE0 (and CAM-B3LYP)/def2-TZVP, NRoots 10, TDA true, DoNTO true, NTOStates 1–5, NTOThresh 1e-4 |
| relaxed triplets | 4 T1 geometry optimisations | ORCA 6.1.1 UKS | as S0, multiplicity 3, from the S0 minimum |
| energies | 16 single points (PBE0 and CAM-B3LYP × S0/T1 × 4 molecules) | ORCA 6.1.1 | def2-TZVP, same solvent and dispersion |
| gap decomposition | 4 triplet single points at the *S0* geometries | ORCA 6.1.1 | PBE0/def2-TZVP, multiplicity 3 |
| ZPE | 8 harmonic frequency jobs | ORCA 6.1.1 | PBE0/def2-SVP, Freq only at the optimised geometry, analytical Hessian with RIJCOSX + CPCM |
| interpretation | log parsing, population analysis, sensitivity analysis | Python (`core` runtime) | numpy; see `code/10`–`code/14`, `code/20` |

Charge and multiplicity were declared explicitly in every deck
(`*xyzfile charge mult file.xyz`): sensitizers charge +1 (singlets mult 1,
triplets mult 3), rubrene charge 0. Counterions were omitted as required.
Temperature: 0 K electronic structure (no thermal population, no explicit
solvent dynamics); the experimental 298 K, 10 µM / 1.5 mM conditions are context,
not modelled.

Resource use: 75 job records - 58 native ORCA jobs (49 successful) and 17
programmable analysis jobs (15 successful, the rest superseded re-runs or one
key-error failure) - 42.5 h summed job duration, 394 allocated core-hours,
24.0 h elapsed.
The eight Hessians dominate (~300 core-hours).

---

## 3. Important intermediate results

**Vertical vs adiabatic is not a relaxation energy.** Naively subtracting the
TDA vertical T1 from the adiabatic gap mixes two electronic treatments. The
Delta-SCF decomposition (third single point: triplet at R(S0), PBE0/def2-TZVP,
same solvent) separates them consistently and closes exactly:

| molecule | vertical dE_ST (eV) | triplet relaxation λ (eV) | adiabatic = vert - λ (eV) | closure residual |
|---|---|---|---|---|
| IR780 | 0.9906 | 0.0141 | 0.9765 | < 1e-6 eV |
| Cy1 | 0.9800 | 0.0237 | 0.9563 | < 1e-6 eV |
| Cy2 | 1.1395 | 0.0326 | 1.1070 | < 1e-6 eV |
| rubrene | 1.2334 | 0.2568 | 0.9766 | < 1e-6 eV |

**Vertically all three donors lie 0.09–0.25 eV below rubrene; adiabatically
IR780 and Cy1 become degenerate with it and Cy2 moves above it,** entirely
because rubrene relaxes 8–18× more on triplet formation. Rubrene's S0→T1 RMSD is
0.144 Å with aromatic bond lengthenings of ~0.042 Å; the cyanines have much
larger overall RMSD (0.35–0.49 Å, dominated by chain and substituent motion) but
their bond-length changes on the identity graph are ≤0.012 Å. The relaxation
contrast is structural, not just energetic.

**The split does not mix two different triplets.** The Delta-SCF decomposition
assumes the triplet found at R(S0) is the same electronic state as the relaxed
T1. That was tested, not assumed: comparing per-atom Mulliken spin populations
on identical atom orderings gives a cosine similarity of 0.9980 (IR780), 0.9982
(Cy1), 0.9981 (Cy2) and 0.9991 (rubrene), with 4/6, 5/6, 5/6 and 6/6 of the six
leading spin-carrying atoms in common and the same element-resolved spin
partition (largest L1 difference 0.369 electrons against ~2.8 summed |spin|).
The residual difference is the geometry-induced rehybridisation of one state,
not a mixture of two states.

**Zero-point corrections** (requirement 2, separated from the electronic gap).
ZPE(T1) - ZPE(S0) is -0.0427 (IR780), -0.0450 (Cy1), -0.0451 (Cy2) and
-0.0609 eV (rubrene). The own-ZPE-corrected gaps at PBE0/def2-SVP are 0.9291,
0.9123, 1.0469 and 0.9105 eV; the corresponding margins are +0.0185, +0.0017 and
+0.1363 eV. The ZPE contribution to a margin is only 0.016-0.018 eV - an order
of magnitude smaller than the functional spread, so it does not change the
conclusion. All eight Hessians have their exact 3N-6 mode counts
(249/231/186/210) and no imaginary frequency.

**Where the states live.** Element-resolved Mulliken reduced populations per MO
(0.1% print threshold, element sums 94–100% of each orbital):

- HOMO: IR780 14.1% N / 0.1% Cl; Cy1 13.8% N / 2.8% I; Cy2 12.9% Se / 8.6% N.
- LUMO: IR780 10.0% N / 2.1% Cl; Cy1 9.5% N / 0.5% I; Cy2 9.1% Se / 8.5% N.
- HOMO-1: IR780 3.4% Cl; **Cy1 24.1% I** (12.1% + 12.0% on the two iodines);
  Cy2 18.3% Se + 10.6% O.
- Rubrene: 96.8–97.4% C in HOMO and LUMO - no heavy atom at all.

Heavy fraction of the dominant S1/T1 configuration: 0.022 / 0.054 / 0.220; of
T2: 0.049 / **0.240** / 0.227. Cy1's heavy character is a *T2* phenomenon
(HOMO-1→LUMO), Cy2's is an *S1/T1* phenomenon. That is a mechanistic difference
between two sensitizers that a purely atomic-number argument would miss.

**Spin localisation at the T1 minima.** Mulliken spin: IR780 C 1.633 / N 0.359 /
Cl 0.006; Cy1 C 1.626 / N 0.347 / I 0.011; Cy2 C 1.591 / N 0.265 / **Se 0.203**;
rubrene C 2.044 with four carbons at 0.487–0.489 and two at -0.206. The cyanine
triplets are chain-delocalised; rubrene's is a two-centre acene triplet.
⟨S²⟩ = 2.008–2.038, i.e. mild but acceptable spin contamination.

**Molecular identity and geometry integrity.** The mapped SMILES of all four
molecules reproduce the identity atom/bond tables exactly (one fragment, same
bond set and orders, no element or charge mismatch). Se-C distances in the final
Cy2 minima are 1.876–1.883 Å for all four Se-C bonds.

---

## 4. Stated limitations of the inference

- Isolated molecules, implicit CPCM(chloroform), 0 K; no counterion, ion
  pairing, concentration or temperature effect.
- The computed vertical S1 (2.04–2.35 eV, 528–608 nm) is far above the 830 nm
  (1.494 eV) pump. The pump band is **not** the calculated S1; only state
  separations and character are used, never a calculated absolute transition
  energy, to interpret the excitation.
- The computed rubrene T1 is 0.07–0.14 eV below the emission-implied bound and
  2·E_T1(computed) is 0.27–0.40 eV below the computed rubrene S1. This
  inconsistency between the isolated-molecule rubrene description and the
  observed upconversion is unresolved and is the dominant limit on the
  donor–acceptor conclusion.
- No SOC, ISC rate, coupling, reorganisation energy or transfer rate was
  computed. Heavy-element participation is a state descriptor, not an SOC matrix
  element.
- The spin-vector comparison that establishes triplet character identity
  compares a def2-TZVP single point with a def2-SVP optimisation, and Mulliken
  spin populations are basis dependent; it shows no *different* triplet was
  found, not that the two wavefunctions are numerically identical.
- Two functionals and two basis sets are a sensitivity sample, not an error
  budget; basis-set, solvation and BSSE errors are not enumerated.
- Three sensitizers and two correlated descriptors (heavy participation and
  S1-T1 separation) cannot be disentangled; hypothesis `hyp-s1t1` is left
  unresolved.
- Mulliken analysis is basis dependent; only orderings are interpreted.
- Cy2 had to be rebuilt (§5); only the rebuilt structure's numbers are reported.

---

## 5. Diagnosed execution problems and how they were handled

**Cy2 structure collapse.** The first build minimised every ETKDG conformer with
a force field; MMFF94 has no selenium parameters, so the job fell back to UFF,
which drove the Se-containing cation into collapsed conformers (the "lowest
energy" one had Se34 ~18 Å from its bonded carbons). The downstream symptoms
were unambiguous: a T1 "optimisation" converged in one cycle at 0.001 Å RMSD
from S0 with a -1.59 eV gap, and vertical TD-DFT on that geometry returned a
negative lowest excitation energy.

Fix (deviation from the default build, documented): `code/05_build_cy2_v3.py`
uses ETKDGv3 distance geometry only - no molecular-mechanics stage - with
`useRandomCoords` and `ignoreSmoothingFailures`, and accepts a conformer by an
explicit graph-fidelity test: the worst identity-bond length ratio relative to
the sum of covalent radii must be < 1.35. The accepted conformer scores 1.053.
The Cy2 S0 and T1 minima, both vertical manifolds and all six single points were
then recomputed. Every number from the defective geometry is recorded as a
**withdrawn** calculation (`rec-cy2-withdrawn`, artifacts marked
`failed_attempt`) and appears in no reported quantity. The rebuild constrains
bond lengths only, not angles or longer-range contacts; the DFT relaxation is
what finally establishes the geometry.

**Frequency jobs and memory.** IR780 S0 and rubrene S0 Hessians were killed at a
26.0 GB per-job limit inside the CP-SCF response solve. With 8 MPI processes ×
4800 MB (60 GB limit) all eight Hessians completed. Both failures are retained
as evidence.

---

## 6. Files, identifiers and reproducibility

- Report data: `report/results.json` (this file's machine-readable counterpart).
- Structures: `outputs/structures/{IR780,Cy1,Cy2,rubrene}_{S0,T1}_min.xyz`
  (rows in identity atom_id order), `Cy2_S0_start_v3.xyz`,
  `structure_summary.json`.
- ORCA inputs: `code/orca_inputs/*.inp`, `code/orca_inputs/zpe/*.inp`,
  `code/orca_inputs/t1_at_s0/*.inp`.
- ORCA outputs: `outputs/execution_jobs/<job_id>/stdout.log` for every job;
  the job_ids per stage are listed in `report/results.json` `artifacts`
  (e.g. vertical IR780 singlet `job_2e9bd03ddff640c28d4b499a3490fc68`,
  TZVP S0/T1 single points `job_9fe133a41c654019ac689b881054067c` /
  `job_a49c03c71b634751a6f991ec9b03276a`, frequencies
  `job_0784c4fb4a014559a3d7e5d4ad0c67b9` / `job_8417cca1c0da4ae8ae9116f55b8f2a79`).
- Analysis code: `code/01`, `02`, `04`, `05`, `10`, `11`, `12`, `13`, `14`,
  `20` (all retained at their run paths).
- Analysis outputs: `derived_summary.json/.csv`, `electronic_evidence.json`,
  `zpe_summary.json`, `dscf_decomposition.json`, `convention_check.json`,
  `triplet_character_check.json`, each
  under its producing job's `outputs/analysis/` and all hashed in
  `report/results.json`.

---

## 7. Numerical support index

| requirement | where it is answered |
|---|---|
| 1: vertical S1/T1/T2 per sensitizer | §1 table 1; `q-*-s1`, `q-*-t1`, `q-*-t2`, `q-s1t1` |
| 2: electronic adiabatic gap, four molecules, separate from ZPE | §1 table 2; `q-*-ad`, `q-ad-levels`; ZPE separately in `q-margin-zpe` |
| 3: molecular explanation with element-resolved evidence | §1 "What explains", §3; `q-heavy`, `q-t2-heavy`, `q-spin`; claims `cl-participation`, `cl-diagram` |
| 4: signed margins, compatibility, sensitivity, resolution | §1 tables 3-4, §1 "Justification", §1 ranking test; `q-margin-*`, `q-donor-order`, `q-ranking-test`, `q-emission-anchor`; claims `cl-margins`, `cl-no-energy-order` |
| transfer statement limits | §1 last paragraph; claim `cl-transfer` |

Overall assessment recorded in `report/results.json`: **partial** - the state
diagram, the adiabatic gaps and the explanation by participation are supported;
the triplet-energy compatibility question is answered negatively (no margin is
resolved) and that negative answer is itself supported.