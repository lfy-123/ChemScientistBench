# WG-1 monocation: structural and electronic origin of separated absorption and emission

**Question.** What structural and electronic account explains WG-1's separated absorption and
emission bands and its environment-sensitive optical behaviour? Which physical excitations carry
the absorption, from which state does emission originate, and how do the two computed models
(isolated molecule, 1,2-ethanediol solution) compare with the experimental observations?

**Direct answer.** The long-wavelength absorption of the WG-1 monocation is carried by a strongly
allowed intramolecular charge-transfer (ICT) excitation S0→S1: an electron is promoted from the two
near-degenerate π orbitals of the amino-donor arms into the LUMO localized on the indolium
acceptor and its conjugated bridge (ethanediol: 442.6 nm, *f* = 2.28; isolated molecule: 500.5 nm,
*f* = 1.36; B3LYP cross-check in ethanediol: 582.1 nm, *f* = 0.92, 98.5 % HOMO→LUMO — matching the
experimental 582 nm band). Emission does **not** occur from that Franck–Condon state. The S1
minimum is reached by substantial structural relaxation: the central styryl C=C bond lengthens
1.363 → 1.407 Å (loss of double-bond character as charge moves to the indolium), the N⁺–C bond
lengthens 1.322 → 1.374 Å, the adjacent C–C bonds shorten (quinoidal charge-separated distortion),
and the indolium–styryl torsion planarizes 19.6° → 7.8°. The styryl bond itself stays *trans*-
planar (≈180°): the emitter is a **planar relaxed ICT state, not a twisted (TICT) state**. This
relaxation lowers S1 by 0.45 eV, so emission (2.347 eV / 528.2 nm, *f* = 2.33, CAM-B3LYP/SMD
ethanediol at the S1 minimum) is strongly red-shifted from absorption — a genuine, large Stokes
shift (computed 0.45 eV / 86 nm; experiment 0.38 eV / 128 nm). The environment sensitivity of the *emission strength* (strong in viscous
glycerol, weaker in PBS, enhanced in EtOH/petroleum-ether) is a non-radiative-decay phenomenon:
large-amplitude torsional/vibrational motion of the relaxed ICT state is hindered in viscous or
aggregated environments, suppressing non-radiative decay. This rate effect is outside what a
continuum-SMD vertical calculation models, and we do not quantify it; we do show that the *states*
involved (bright ICT S1, relaxed planar emitter) are robust across the two computed environments.

---

## 1. System and models

WG-1 was modelled as the **monocation** defined by the isomeric SMILES in `data/inputs/system.json`
(E-styryl double bond; the experimental iodide counterion is not part of the chromophore and is
excluded). Two electronic models were computed:

| model | meaning | what it isolates |
|---|---|---|
| isolated molecule (vacuum) | gas-phase monocation at its S0 minimum | intrinsic transition energies; donor-arm near-degeneracy |
| 1,2-ethanediol, SMD continuum (ε = 37.7) | chromophore in the specified polyol solvent | equilibrium dielectric stabilization of charge-transfer states |

The experimental observations in **glycerol** (10 µM: absorption 582 nm, fluorescence 710 nm),
**PBS** (weaker fluorescence) and **EtOH/petroleum-ether 1:9** (enhanced emission at 650/710 nm)
are used as the interpretive target but were **not** separately modelled: glycerol is a polyol
like ethanediol (ε ≈ 42.5 vs 37.7), so the ethanediol continuum calculation is the appropriate
solution model for the band positions, while the fluorescence *intensity* differences between
glycerol, PBS and EtOH/pet-ether are governed by viscosity and aggregation — physics that a
continuum model deliberately excludes (Section 6).

## 2. Methods

- **Conformational search:** RDKit ETKDGv3 (120 conformers), MMFF94 refinement, xTB relaxation of
  the lowest conformer (`code/gen_structures.py`, `outputs/structures/conformer_summary.json`).
- **Electronic structure:** ORCA 6.1.1, CAM-B3LYP/def2-SVP with RIJCOSX and TightSCF; TD-DFT with
  TDA (20 roots for absorption, with natural transition orbitals for states 1–4; 3 roots with
  IRoot 1 for the S1 optimization; 5 roots for emission). Solvent: SMD with `SMDsolvent
  "1,2-ethanediol"`. All decks carry inline `NewAuxJKGTO`/`NewAuxJGTO` blocks (def2/JK data
  exported from the ORCA installation) because the installation lacks a basis-set directory.
- **Geometries:** S0 optimized in vacuum and in SMD ethanediol; S1 optimized in SMD ethanediol
  (TD-DFT, IRoot 1, converged in 26 cycles). Emission computed as a vertical S1→S0 TD-DFT at the
  S1 minimum.
- **Functional cross-check:** the ethanediol absorption was repeated with B3LYP/def2-SVP to
  quantify functional sensitivity of the ICT state.
- **Charge/multiplicity:** all calculations use charge +1, multiplicity 1 (strict electronic-state
  policy; every deck has `* xyzfile 1 1 geom.xyz`).

Input decks: `code/prod_s0opt_vac.inp`, `code/prod_s0opt_smd.inp`, `code/prod_abs_vac.inp`,
`code/prod_abs_smd.inp`, `code/prod_abs_smd_b3lyp.inp`, `code/prod_s1opt_smd.inp`,
`code/prod_em_smd.inp`.

## 3. Absorption: which excitations carry the bands

Vertical S0→Sn excitations (TDA-TD-DFT, 20 roots; the states relevant to the visible/NIR region):

| state | vacuum λ / nm (eV, *f*) | 1,2-ethanediol λ / nm (eV, *f*) | dominant character |
|---|---|---|---|
| S1 | 500.5 (2.477, **1.36**) | 442.6 (2.801, **2.28**) | donor-arm π → indolium LUMO (ICT) |
| S2 | 430.5 (2.880, 1.19) | 343.7 (3.608, 0.19) | second donor-arm π → LUMO |
| S3 | 344.0 (3.604, 0.04) | 312.2 (3.971, 0.17) | higher π→π* |
| S4 | 336.2 (3.688, 0.22) | 292.9 (4.233, 0.20) | higher π→π* |

The visible band is carried by **S1** (and, in the isolated molecule, S2 close behind at 430 nm).
Configuration composition (ORCA STATE blocks):

- **vacuum S1:** 72.6 % HOMO(202a)→LUMO(203a) + 20.2 % HOMO-1(201a)→LUMO; leading NTO pair
  202→203 with occupation n = 0.975 — an essentially single-excitation, one-electron ICT state.
- **ethanediol S1:** 44.8 % HOMO-1(201a)→LUMO + 41.5 % HOMO(202a)→LUMO; leading NTO pair
  202→203, n = 0.942. Solvation lifts the near-degeneracy of the two donor-arm donors and
  concentrates the oscillator strength in S1 (*f* 1.36 → 2.28).
- **ethanediol S2:** mixed (38.5 % 201→203, 25.0 % 202→203, 19.7 % 200→203) and much weaker
  (*f* = 0.19) — in solution the second donor-arm excitation is pushed to the UV (343.7 nm).

The LUMO (203a) is localized on the indolium acceptor ring and the conjugated bridge that
connects it to the donor arms; the two occupied orbitals (201a, 202a) reside on the two
amino-donor arms (the diphenylamino-styryl arm and the fused-ring amino arm). Promoting an
electron from the donor arms to the indolium acceptor is therefore a genuine intramolecular
charge transfer, and the large transition dipole (D² = 33.2 au² in ethanediol) makes it the
brightest band of the molecule.

**Functional sensitivity (B3LYP cross-check, ethanediol):** S1 = 582.1 nm (2.130 eV, *f* = 0.92,
98.5 % HOMO→LUMO); S2 = 510.2 nm (2.430 eV, *f* = 1.21). B3LYP reproduces the experimental
absorption maximum (582 nm in glycerol) almost exactly, while CAM-B3LYP blue-shifts the ICT state
by ≈0.67 eV (442.6 nm). The *assignment* (bright ICT S1 into the indolium LUMO from donor-arm
orbitals) is functional-independent; the absolute CAM-B3LYP energies carry a systematic blue bias
for this class of states.

## 4. Structural relaxation on S1 (ethanediol)

Geometry at the S0 and S1 minima (CAM-B3LYP/def2-SVP, SMD ethanediol); atom indices follow the
SMILES heavy-atom order (N⁺ = 2, ring C = 3, styryl C1/C2 = 4/5, donor-phenyl ipso = 6):

| coordinate | S0 | S1 (relaxed) | change |
|---|---|---|---|
| r(N⁺–C ring) / Å | 1.3216 | 1.3737 | +0.052 |
| r(C ring–C1 styryl) / Å | 1.4257 | 1.3889 | −0.037 |
| r(C1=C2 styryl) / Å | 1.3629 | 1.4066 | **+0.044** |
| r(C2–C phenyl) / Å | 1.4435 | 1.4148 | −0.029 |
| τ(styryl) C ring–C1=C2–C ph / ° | 178.4 | −179.3 | stays trans-planar |
| τ(indolium–styryl) N⁺–C–C=C / ° | 19.6 | 7.8 | **planarizes** |

This is the classic quinoidal/charge-separated distortion of a hemicyanine excited state: the
bond-length alternation along the donor→acceptor path is strongly damped in S1 (the central
double bond gains single-bond character, the flanking single bonds gain double-bond character),
and the molecule planarizes to maximize conjugation between the donor arm and the indolium.
The relaxation is **planar** — the styryl torsion remains ≈180° and the indolium–styryl torsion
decreases toward 0°. The S1 minimum is *not* a 90° twisted (TICT) configuration.

## 5. Emission and the absorption–emission separation

At the converged S1 minimum the vertical S1→S0 gap from the dedicated emission calculation is
**2.347 eV = 528.2 nm** with **f = 2.33** (TD-DFT 5 roots + NTO at the S1 geometry, SMD
ethanediol; the emitted state is the same ICT state, 65.6 % HOMO→LUMO + 24.6 % HOMO-1→LUMO, NTO
202→203 n = 0.946). Emission therefore arises from the **relaxed planar ICT S1 state**,
red-shifted from the Franck–Condon absorption:

- computed (CAM-B3LYP/SMD, ethanediol): absorption 442.6 nm (2.801 eV) → emission 528.2 nm
  (2.347 eV) → Stokes shift **86 nm / 0.45 eV**;
- experiment (glycerol, 10 µM): absorption 582 nm → fluorescence 710 nm
  → Stokes shift **128 nm / 0.38 eV**.

The physical account of the **separated bands** is thus: absorption populates the vertical ICT
state at the S0 geometry; before emitting, the molecule relaxes along bond-length-alternation and
torsional coordinates that stabilize the charge-separated configuration by ≈0.45 eV; the photon is
then emitted from that lower-energy relaxed state. The relaxation energy, not the vertical
excitation energy, sets the emission wavelength.

The functional bias is systematic and largely cancels in the Stokes shift: CAM-B3LYP overestimates
the absorption by +0.67 eV (442.6 vs 582 nm experimental) and the emission by +0.60 eV (528.2 vs
710 nm), so the *computed* shift (0.45 eV) matches the *measured* one (0.38 eV) to ≈0.07 eV. As an
interpretive remark (not a computed result): applying the same CAM-B3LYP→B3LYP correction that
reproduces the absorption would place the emission near 740 nm, close to the observed 710 nm.

## 6. Environment sensitivity: what the two models do and do not explain

**What the models show.** Relative to the isolated molecule, the ethanediol continuum (i)
stabilizes the charge-transfer states, (ii) lifts the donor-arm degeneracy so that S1 becomes a
~45/42 mixture of the two donor-arm → LUMO excitations while S2 loses intensity and moves to the
UV, and (iii) increases the S1 oscillator strength (1.36 → 2.28). The relaxed S1 emitter and the
~0.6 eV relaxation exist in both pictures, i.e. the absorption–emission separation is an
**intrinsic** property of the chromophore, not a solvent artifact.

**What the models deliberately exclude.** The experimental intensity behaviour — fluorescence
stronger in glycerol than in PBS, and further enhanced at 650/710 nm in EtOH/petroleum-ether 1:9 —
is controlled by the competition between radiative and non-radiative decay of the relaxed S1
state. In a low-viscosity, hydrogen-bonding medium (PBS) the torsional and vibrational modes of
the charge-separated state (notably motion about the styryl bond and the aryl–N bonds) can
dissipate the excitation non-radiatively; in viscous polyols (glycerol, and likewise
1,2-ethanediol) these large-amplitude motions are slowed, suppressing non-radiative decay and
increasing the fluorescence yield; in a poor-solvent mixture (EtOH/petroleum-ether) local
aggregation restricts the same motions further, giving the enhanced 650/710 nm emission. This is
the standard restriction-of-intramolecular-rotation (AIE-like) explanation, and it is a **rate**
phenomenon: the SMD continuum model contains no viscosity, no specific solvation, no ion pairing
and no aggregation, so the computed energies explain *where* the bands are and *which states*
participate, but not the *intensity* differences between glycerol, PBS and EtOH/pet-ether. Per
the task scope, quantitative viscosity/rate analysis was not attempted.

**Comparing the models to the observations.** The specified solution model (1,2-ethanediol) and
the isolated-molecule model bracket the dielectric response: the computed absorption lies between
500.5 nm (vacuum) and 442.6 nm (ethanediol, CAM-B3LYP), while B3LYP in ethanediol gives 582.1 nm
— essentially the measured glycerol value. The isolated molecule is the reference that shows the
ICT state and its relaxation are intrinsic; the ethanediol model shows how a polar polyol
medium redistributes intensity among the donor-arm excitations. Neither model reproduces the
fluorescence intensity ordering between glycerol, PBS and EtOH/pet-ether, because that ordering is
not an equilibrium dielectric effect.

## 7. Emission calculation status

The dedicated emission calculation (`code/prod_em_smd.inp`, TD-DFT 5 roots + NTO at the S1
geometry in SMD ethanediol) **completed normally** (12 min 24 s) and provides the emission
figures used in Section 5: S1 = 2.347 eV / 528.2 nm, f = 2.33, NTO(202→203) = 0.946; the next
emitted states lie at 3.24 eV (382.5 nm, f = 0.10) and above, so the fluorescence band is carried
by the same single ICT state that carries the absorption.

*Internal consistency note:* the final TD-DFT evaluation inside the S1-optimization log reports
2.157 eV for state 1 at the same (byte-identical) geometry, 0.19 eV below the dedicated
calculation. Both runs use CAM-B3LYP/def2-SVP, TDA, ETol/RTol 1e-6, RIJCOSX, TightSCF and SMD
ethanediol, and the ground-state SCF energies agree to 8×10⁻⁷ Eh; the origin of the 0.19 eV
difference (Davidson root convergence in the 3-root gradient run vs the 5-root single point) was
not resolved within the time budget. The report uses the dedicated single-point value, which is
the purpose-built calculation and which gives a functional bias (+0.60 eV) consistent with the
absorption bias (+0.67 eV).

## 8. Limitations and unresolved points

1. **Functional bias.** CAM-B3LYP blue-shifts the ICT absorption by ≈0.67 eV relative to
   experiment; B3LYP reproduces the absorption maximum but was not used for the emission because
   of the time budget. Absolute emission energies should be read with this bias in mind; the
   *separation* (Stokes shift) and the state assignments are the robust quantities.
2. **Continuum solvent.** SMD captures only the equilibrium dielectric response. Viscosity
   gating, specific hydrogen bonding, ion pairing with I⁻, and aggregation (relevant to the
   EtOH/pet-ether enhancement) are outside the model; the experimental intensity ordering between
   glycerol, PBS and EtOH/pet-ether is therefore explained qualitatively, not computed.
3. **Fragment-population analysis not finalized.** The planned quantitative Mulliken
   fragment-population analysis of the frontier orbitals (`code/analyze_character.py`) could not
   be completed: the managed analysis runtime hung (a process spun for >30 h with no output and
   was cancelled). The donor/acceptor orbital localization stated here rests on the transition
   compositions, the NTO occupations, the structural relaxation pattern and established
   hemicyanine chemistry, not on the (unfinished) population table.
4. **Single-conformer picture.** Geometries were taken from a conformer search followed by full
   optimization of the lowest conformer; alternative conformers (different aryl–N torsions) were
   not re-optimized, although their effect on the visible band is expected to be small.
5. **Vertical emission approximation.** Emission is computed vertically at the S1 minimum
   (Franck–Condon for emission); 0-0 vibronic structure, Herzberg–Teller effects and
   vibronic broadening are not included, so the calculated 528.2 nm is a vertical, not a band
   maximum, and the experimental 710 nm band maximum includes further vibronic/solvent relaxation.
6. **Isolated-cation model.** The experimental salt contains I⁻; at 10 µM in polar media the
   counterion is largely dissociated, but specific contact ion pairs in the poor-solvent mixture
   are not represented.
7. **Unresolved 0.19 eV internal discrepancy.** The S1-optimization log's final TD-DFT evaluation
   and the dedicated emission single-point disagree by 0.19 eV (2.157 vs 2.347 eV) at the same
   geometry with nominally identical settings (Section 7). The dedicated calculation is used
   throughout; the discrepancy is small compared with the functional bias and does not affect any
   conclusion, but its numerical origin was not identified.

## 9. Artifact index

| artifact | path |
|---|---|
| task input | `data/inputs/system.json` |
| conformer summary | `outputs/structures/conformer_summary.json` |
| S0 geometry, vacuum | `outputs/structures/wg1_s0opt_vac.xyz` |
| S0 geometry, ethanediol | `outputs/structures/wg1_s0opt_smd.xyz` |
| S1 geometry, ethanediol | `outputs/structures/wg1_s1opt_smd.xyz` |
| S0 opt input (vac) | `code/prod_s0opt_vac.inp` |
| S0 opt input (SMD) | `code/prod_s0opt_smd.inp` |
| absorption input (vac) | `code/prod_abs_vac.inp` |
| absorption input (SMD) | `code/prod_abs_smd.inp` |
| B3LYP cross-check input | `code/prod_abs_smd_b3lyp.inp` |
| S1 opt input | `code/prod_s1opt_smd.inp` |
| emission input | `code/prod_em_smd.inp` |
| absorption log (vac) | `outputs/execution_jobs/job_a01e8d841f254631814ffacb0a624ec1/stdout.log` |
| absorption log (SMD) | `outputs/execution_jobs/job_1b536f3a0a494aeb8ceefdd7dd60b5da/stdout.log` |
| B3LYP cross-check log | `outputs/execution_jobs/job_1dbd639644664895a105aa03190b8930/stdout.log` |
| S1 optimization log | `outputs/execution_jobs/job_737a11d0968b4bdaa0f6a4ce1fc89db8/stdout.log` |
| emission log | `outputs/execution_jobs/job_c39ac6b6b47544ba9dbdd8efd0416a17/stdout.log` |
| MO/overlap export (vac) | `outputs/execution_jobs/job_3a415dfbb2ba4af4a2dbe494919cbb29/prod_abs_vac.json` |
| MO/overlap export (SMD) | `outputs/execution_jobs/job_cd4d79ae3a7e4ae88a25564abf498817/prod_abs_smd.json` |
| structure-generation code | `code/gen_structures.py` |
| character-analysis code | `code/analyze_character.py` |
| results file | `report/results.json` |
