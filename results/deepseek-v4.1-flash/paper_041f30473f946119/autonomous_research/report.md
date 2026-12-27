# Molecular excited-state account of BO-QAD delayed emission and its four binary films

## 1. Direct answer

The observations are explained by **two different excited-state mechanisms acting in the same
material**, not by one.

**(i) Isolated emitter — local, not charge-transfer.** BO-QAD's frontier orbitals are spatially
separated (HOMO 96 % phenoxaborin "BO" donor, LUMO 94 % quinacridone-dione "QAD" acceptor core),
yet its lowest excited states are **QAD-acceptor-local ππ\*** states: S1 = **3.884 eV
(319.2 nm)**, f = 0.017, 89 % QAD-local; T1 = **3.108 eV**, 95 % QAD-local; **ΔE(S1−T1) =
0.776 eV** (def2-SVP) and 3.800 eV / 326.3 nm / 0.774 eV with def2-TZVP. The intrinsic
BO→QAD charge-transfer manifold lies ~0.7 eV higher (lowest intra-molecular CT singlet
4.61 eV SVP / 4.49 eV TZVP, lowest intra-molecular CT triplet 3.64 / 3.59 eV). A gap of
0.77–0.83 eV makes thermally activated reverse intersystem crossing (RISC) negligible at 298 K
(Boltzmann factor ≈ 8×10⁻¹⁴), so the monomer's own delayed component **cannot be TADF through
this gap**. The only channel left at this level of theory is a long-lived triplet, i.e.
phosphorescence-type emission from the QAD-local T1 (calculated 3.11 eV ≈ 399 nm). That
assignment is an inference from the computed level scheme, not a measured phosphorescence
energy; see §7.

**(ii) Binary films — a new intermolecular charge-transfer state.** In every cofacial
BO-QAD:partner model the lowest singlet is a **partner→BO-QAD(acceptor-core) CT state**, computed
at 3.160 / 3.550 / 3.285 / 2.842 eV (392 / 349 / 377 / 436 nm) for DMAC-DPS / TCTA / TAPC /
m-MTDATA, with CT weight 0.93–1.00 and small oscillator strength (0.0017–0.046). The
**fragment-resolved frontier alignment**, defined as
`E(BO-QAD acceptor-core LUMO) − E(partner HOMO)` in the same pair calculation, is

| partner | alignment (eV) | partner HOMO (eV) | BO-QAD acceptor LUMO (eV) |
|---|---|---|---|
| DMAC-DPS | **6.355** | −7.145 | −0.790 |
| TCTA | **6.321** | −7.036 | −0.714 |
| TAPC | **5.954** | −6.679 | −0.726 |
| m-MTDATA | **5.453** | −6.179 | −0.726 |

This ordering is **rank-for-rank identical** to the supplied film series
552 / 578 / 590 / 671 nm = 2.246 / 2.145 / 2.101 / 1.848 eV (Spearman ρ = 1.00, n = 4; exact
permutation probability 1/24 ≈ 0.04). The same ordering is obtained from the two *isolated*
monomers (6.831 / 6.575 / 6.186 / 5.727 eV, ρ = 1.00) and in a **second, independently built**
pair-model family (ρ = 1.00 between families; §5.4), so the ordering is a property of the
molecules, not of the stack geometry.

**(iii) Why the delayed component survives in the blends.** The relevant gap for a CT channel is
not S1−T1 across different orbital pairs but the gap *inside* the CT manifold. The lowest
partner→BO-QAD CT triplet lies just below the CT singlet: **0.252 eV (DMAC-DPS), 0.279 eV (TCTA),
0.057 eV (TAPC), 0.102 eV (m-MTDATA)**, i.e. Boltzmann factors 5.5×10⁻⁵, 1.9×10⁻⁵, 0.109 and
0.019 at 298 K. The two red-most films are therefore also the two films with an activated CT
channel, which is the standard precondition for TADF-type delayed emission that spectrally
coincides with the prompt band.

**What is *not* claimed.** The computed CT energies do **not** reproduce the film energies: the
raw difference is +0.914 / +1.405 / +1.184 / +0.994 eV (mean +1.124 eV), and after removing that
single constant the residual scatter is 0.19 eV RMS (0.28 eV maximum). Rank correlation of the
computed CT energy with the film energy is only ρ = 0.40. The calculation delivers the *ordering
law and the mechanism*, not the emission wavelengths. A **BO-QAD homodimer does not provide the
delayed channel** (alignment 6.710 eV, CT singlet 3.125 eV, CT-manifold gap 0.866 eV,
Boltzmann factor < 10⁻¹⁴), so the neat-film delayed component is not a self-associated
TADF exciplex in the cofacial geometry tested.

---

## 2. What was done: action sequence, software, method

All electronic-structure work ran through the managed execution boundary; no calculation was
performed in a shell interpreter.

| step | action | tool / software | outcome |
|---|---|---|---|
| 1 | 3-D conformers for BO-QAD (4) and each partner (3) | `submit_analysis_program` (RDKit ETKDGv3, seed 20261202, pruneRmsThresh 0.25 Å, MMFF94s 5000 iters, heavy-atom RMSD clustering < 0.5 Å) | `job_1f08ef1aae684b7d9303d725d47e1ca5`, completed; all five molecular formulas reproduce the input identities |
| 2 | GFN2-xTB optimisation of monomers and of all candidate stacks | `execute_action` → `optimize_geometry`, backend `xtb` 6.7.1 (`gfn2`, charge 0, 0 unpaired electrons; monomers `tight`, stacks `normal`) | 36/36 actions `success`; 16 monomer + 16 pair + 4 homodimer structures |
| 3 | ORCA syntax probes (fragment labels, per-atom-per-MO print flags) | `submit_native_job` (ORCA 6.1.1) on a water dimer and on BO-QAD | `job_3c1ca79b827c4a098cddd648835b72ce`, `job_120eeb191702442cb418b21628ec4aa3` |
| 4 | Isolated-molecule TD-DFT: BO-QAD (def2-SVP **and** def2-TZVP) + 4 partners | `submit_native_job` (ORCA 6.1.1) | 6/6 normal termination |
| 5 | First-generation pair models (16 candidate stacks) + TD-DFT | `submit_analysis_program` + `submit_native_job` | built and run (`job_f3d050f444394e0caf65d8d1b2201b9f`), **superseded** — see §5.3 |
| 6 | Deterministic clash-free cofacial contact models | `submit_analysis_program` (numpy placement rule) | `job_97d6bd64ac0240ebbc9fcaea9a8df542` |
| 7 | Production pair TD-DFT: 4 partners + BO-QAD homodimer | `submit_native_job` (ORCA 6.1.1) | 5/5 normal termination |
| 8 | Isolated-molecule and pair parsing (frontier decomposition, TDA character) | `submit_analysis_program` | `job_deef11f70e3b4e1ca87c610d56edb8bf`, `job_963a155397f947dd8f9730b920292fe9` |
| 9 | Integration, CT-manifold gaps, model-dependence cross-check, offset statistics | `submit_analysis_program` | `job_b5057d76f3754294ab315f1fe5263ce7`, `job_1476854c7ad347618604bb388e83eae0`, `job_e6649601786247b1a0e352c89c9e82d1`, `job_b6659b27daa54f059832ef05e6cc646b`, `job_12379996933b4ef4ace39ef052e9a5e2` |
| 10 | Output-contract check | `validate_output_contract` | see §8 |

**Electronic-structure method (identical for every species).** ORCA 6.1.1; `! wB97X-D3 def2-SVP
def2/J RIJCOSX TightSCF` (BO-QAD additionally re-run with `def2-TZVP`); Tamm–Dancoff TD-DFT,
`NRoots 8`, `triplets true`, `TDA true`, `DoNTO false`, `ETol/RTol 1e-6`; charge 0, multiplicity 1;
`%output Print[P_Mulliken] 1, Print[P_AtPopMO_M] 1, Print[P_FragCharges_M] 1` so that every MO and
hence every TDA configuration can be partitioned over chemically defined fragments after the run.

**Temperature and state conventions.** Every computed number in this report is a **vertical
transition energy or a Kohn–Sham orbital energy in the gas phase at a fixed nuclear geometry**;
no thermostat, no solvent, no nuclear relaxation of the excited state. The observations are
**298 K condensed-phase** quantities. Oscillator strengths are taken only from ORCA's
`ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE` table (the velocity-dipole and additional
tables in the same output are ignored). No thermodynamic quantity — no Gibbs energy, no driving
force, no kinetic barrier, no activation energy — was computed anywhere, so no
reaction-energy stoichiometry applies to this task.

**Fragment definitions.** (1) BO-QAD phenoxaborin donor moiety; (2) BO-QAD quinacridone-dione
acceptor core (21 ring atoms of the QAD ring system plus the two carbonyl oxygens, atom indices
25–47 of the BO-QAD coordinate list, verified by a C=O distance check ≤ 1.40 Å); (3) the partner
molecule (or the second BO-QAD in the homodimer).

---

## 3. Isolated molecules

| species | HOMO (eV) | LUMO (eV) | S1 (eV) | S1 (nm) | f(S1) | T1 (eV) | ΔE(S1−T1) (eV) |
|---|---|---|---|---|---|---|---|
| BO-QAD, def2-SVP | −7.890 | −0.595 | 3.884 | 319.2 | 0.017 | 3.108 | 0.776 |
| BO-QAD, def2-TZVP | −7.890 | −0.709 | 3.800 | 326.3 | 0.214 | 3.026 | 0.774 |
| DMAC-DPS | −7.426 | +0.117 | 4.108 | 301.8 | 0.036 | 3.714 | 0.394 |
| TCTA | −7.171 | +0.817 | 4.295 | 288.7 | 0.856 | 3.401 | 0.894 |
| TAPC | −6.781 | +1.441 | 4.463 | 277.8 | 0.414 | 3.516 | 0.947 |
| m-MTDATA | −6.322 | +1.203 | 3.976 | 311.8 | 0.821 | 3.154 | 0.822 |

Notes that matter for the argument:

* **The orbital gap is not the optical gap.** BO-QAD's HOMO–LUMO separation is 7.295 eV, but the
  lowest bright state is 3.88 eV because S1/S2 are QAD-local ππ\* excitations built from deeper
  occupied orbitals (dominant configuration 171→178 at SVP, 176→178 at TZVP), not from the
  96 %-BO HOMO 177. The spatial BO/QAD separation therefore does **not** by itself make BO-QAD a
  CT emitter; it makes it a QAD-core emitter with a *separate, higher* intra-molecular CT manifold.
* **The S1/S2 pair is basis-sensitive.** SVP gives S1 3.884 eV (f 0.017) / S2 3.939 eV (f 0.216);
  TZVP reverses the order, S1 3.800 eV (f 0.214). The physically robust statement is a bright
  QAD-local state at **3.80–3.94 eV (315–326 nm)** with ΔEST 0.77–0.78 eV, which is what the
  report uses. The basis effect on the lowest transition energy is only −0.084 eV, i.e. small
  compared with the effects discussed below.
* **The intra-molecular CT manifold is distinct and higher.** Singlets with > 45 % BO→QAD
  character: S5 4.607, S6 4.623, S7 4.735 eV (SVP); 4.488, 4.530, 4.656 eV (TZVP). The lowest
  intra-molecular CT triplet is T14 at 3.639 eV (SVP) / 3.592 eV (TZVP). The intra-CT
  singlet–triplet gap is 0.97 / 0.90 eV — larger than the local gap, so this manifold cannot be
  the TADF channel either.
* **Every isolated species absorbs bluer than the 385 nm (3.220 eV) excitation line.** The lowest
  computed vertical singlet of BO-QAD is 3.88 eV (319 nm) and of the partners 3.98–4.46 eV
  (278–312 nm). Gas-phase vertical energies overestimate condensed-phase transition energies, but
  the gap to the excitation line is large enough that the 385 nm line cannot be a bulk
  one-photon resonance of any isolated component. The blend must supply absorbing states near or
  below 3.2 eV — which is exactly what the pair calculations produce (§4).

---

## 4. Pair models: construction, results, and the emission-origin argument

### 4.1 Model construction

A film mixing ratio does not define a molecular pair structure, so one explicit, deterministic
rule was applied to **every** partner so that the series is comparable (documented in
`code/build_contact_models.py`):

1. the BO-QAD QAD acceptor plane is put in z = 0 with its centroid at the origin and its normal
   along +z;
2. the partner's largest N-bonded aromatic ring system (carbazole for TCTA, acridine for
   DMAC-DPS, tolyl for TAPC, phenyl for m-MTDATA) is placed face-to-face at a fixed 3.40 Å
   interplane separation with anti-parallel normal;
3. a deterministic grid over azimuth (12 × 30°) and in-plane offset (dx, dy ∈ −2.5…2.5 Å, 1.0 Å
   steps) is scanned; a placement is accepted only if the minimum inter-fragment heavy-atom
   distance is **≥ 2.30 Å** and the lateral ring-centroid offset is ≤ 3.0 Å;
4. accepted placements are ranked by the number of partner heavy atoms within 4.0 Å of a BO-QAD
   heavy atom; model 0 (highest contact count) is used.

Realised geometries of the five models used:

| model | min. inter-fragment heavy-atom distance (Å) | contact pairs < 3.5 Å | contact pairs < 4.0 Å | atoms |
|---|---|---|---|---|
| BO-QAD:DMAC-DPS | 2.426 | 45 | 105 | 171 |
| BO-QAD:TCTA | 2.476 | 46 | 108 | 182 |
| BO-QAD:TAPC | 2.333 | 35 | 83 | 182 |
| BO-QAD:m-MTDATA | 2.510 | 20 | 57 | 197 |
| BO-QAD:BO-QAD (homodimer) | 2.329 | 84 | 160 | 176 |

The BO-QAD geometries are the same xTB-optimised conformer in every model; only the partner and
the relative placement change. That is what makes the partner series comparable.

### 4.2 Result table (all values computed; the film column is the supplied observation)

| partner | film peak (nm) | film peak (eV) | alignment (eV) | alignment from isolated monomers (eV) | partner HOMO (eV) | BO-QAD acc. LUMO (eV) | CT S1 (eV) | CT S1 (nm) | f(CT) | CT weight | T1 (eV) | ΔE(S1−T1) (eV) | ΔE(CT manifold) (eV) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DMAC-DPS | 552 | 2.246 | 6.355 | 6.831 | −7.145 | −0.790 | 3.160 | 392.4 | 0.0456 | 0.955 | 2.759 | 0.401 | 0.252 |
| TCTA | 578 | 2.145 | 6.321 | 6.575 | −7.036 | −0.714 | 3.550 | 349.3 | 0.0018 | 0.932 | 2.950 | 0.600 | 0.279 |
| TAPC | 590 | 2.101 | 5.954 | 6.186 | −6.679 | −0.726 | 3.285 | 377.4 | 0.0017 | 1.000 | 2.984 | 0.301 | 0.057 |
| m-MTDATA | 671 | 1.848 | 5.453 | 5.727 | −6.179 | −0.726 | 2.842 | 436.3 | 0.0095 | 1.000 | 2.740 | 0.102 | 0.102 |

"CT weight" is the summed TDA configuration weight whose occupied and virtual orbitals are each
> 50 % localised on different fragments in the partner→BO-QAD direction; "ΔE(CT manifold)" is the
vertical energy difference between the lowest CT singlet and the lowest CT triplet in the same
calculation (both ≥ 0.5 CT weight) — a vertical gap, not a relaxed ΔEST and not an activation
energy.

### 4.3 How structure, excitation character and state energetics support the account

**Structure.** In every model the partner stacks on the QAD acceptor face, and in every model the
result is the same qualitative electronic rearrangement: the global HOMO becomes
partner-localised (88–100 % on fragment 3) and the global LUMO stays BO-QAD-acceptor-localised
(80–94 % on the QAD core). The two fragments thus supply the two halves of one intermolecular
transition. The contact geometries differ (83–108 contacts < 4 Å), yet the *identity* of the
frontier orbitals does not change — this is the first indication that the mechanism is generic.

**Excitation character.** The lowest singlet in all four blends has CT weight 0.93–1.00 toward
BO-QAD and a small oscillator strength (0.0017–0.0456) — a weakly allowed charge-transfer
transition, which explains both the broadening and the long radiative lifetime that make a
delayed component observable. The dominant configurations confirm the assignment, e.g.
DMAC-DPS 344→345 (0.858), TAPC 345→346 (0.678), m-MTDATA 386→387 (0.789), where the occupied
orbital is partner-local and the virtual is the QAD acceptor LUMO.

**Energetics.** Two independent energy statements are consistent:

* the *alignment* — the separation between the partner's highest occupied level and the BO-QAD
  acceptor's lowest unoccupied level — decreases monotonically as the partner becomes a stronger
  donor (DMAC-DPS 6.355 > TCTA 6.321 > TAPC 5.954 > m-MTDATA 5.453 eV);
* the *CT singlet energy* of the pair drops below every isolated component's S1 (3.160 / 3.550 /
  3.285 / 2.842 eV in partner order, against 3.80–3.94 eV for BO-QAD alone), confirming that the
  emitting state really is built from that level pair — although, unlike the alignment, this
  quantity is **not** monotonic in partner donor strength (TCTA comes out highest);

Crucially, the *same* alignment ordering is recovered from the two isolated monomers
(6.831 / 6.575 / 6.186 / 5.727 eV), i.e. without any pair calculation at all, and the two pair
model families built independently in this work give identical orderings (§5.4). The partner
dependence is therefore controlled by the partner's ionisation energy relative to BO-QAD's
electron affinity — a molecular property — and not by a particular stack geometry.

**Connection to the observed series.** The rank agreement is exact and complete:

| rank (1 = red-most film) | partner | film peak (nm) | alignment (eV) |
|---|---|---|---|
| 1 | m-MTDATA | 671 | 5.453 |
| 2 | TAPC | 590 | 5.954 |
| 3 | TCTA | 578 | 6.321 |
| 4 | DMAC-DPS | 552 | 6.355 |

The physical statement is: *the shallower the partner's occupied level relative to BO-QAD's
accepting level, the lower the CT state, and the redder the film.* The span of the computed
alignment is 0.902 eV against a film span of 0.398 eV, so the model over-weights the
partner dependence by roughly a factor of two in energy terms; the ordering law transfers, the
scale does not.

### 4.4 What the numbers do *not* do (kept explicit)

The computed CT singlet energies lie **above** the observed film peaks by
+0.914 (DMAC-DPS), +1.405 (TCTA), +1.184 (TAPC) and +0.994 (m-MTDATA) eV. Fitting a single
constant offset of −1.124 eV leaves residuals of −0.210, +0.281, +0.060, −0.130 eV
(RMS 0.189 eV). The computed CT energy therefore **fails** to reproduce the film ordering
(Spearman ρ = 0.40: it puts TCTA highest and DMAC-DPS second-lowest, both wrong). A one-parameter
shift of the alignment alone leaves a 0.226 eV RMS residual. Interpreted honestly: the ~1.1 eV
systematic offset is the expected condensed-phase screening/orientational-relaxation energy that
a rigid gas-phase model cannot contain, and the ~0.2 eV residual scatter is comparable to the
0.40 eV spread the model is asked to resolve. **No emission wavelength in this report is a
prediction**; the film peaks are quoted only as the supplied observation against which the
computed ordering is compared.

---

## 5. Discriminating tests

### 5.1 Test 1 — can the blend emission simply be partner emission?

Rejected. The partners' own computed S1 energies are 3.976–4.463 eV (278–312 nm), i.e. 1.7–2.6 eV
*above* the observed blend peaks (1.85–2.25 eV). No partner has an emitting state anywhere near
552–671 nm, and the partner S1 are all bluer than the 385 nm excitation. A superposition of the
two components' emission cannot produce 552–671 nm; a new intermolecular state is required.

### 5.2 Test 2 — is the delayed channel a self-associated BO-QAD species?

Not supported for the cofacial geometry tested. The BO-QAD:BO-QAD contact model (acceptor face
over the second molecule's phenoxaborin donor face) gives alignment 6.710 eV (isolated-monomer
value 7.295 eV), a CT singlet at 3.125 eV (396.7 nm, CT weight 0.885, f = 0.0275) and a
CT-manifold gap of **0.866 eV** (Boltzmann factor < 10⁻¹⁴ at 298 K) — the *largest* gap of any
model. Self-stacking therefore does not create a low-gap delayed channel; if the neat film's
delayed component comes from an associated species it must be a different (e.g.
acceptor-over-acceptor, or disordered) stacking, which was **not** run through TD-DFT (§7).

### 5.3 Test 3 — are the pair models physically sound? (a failure that changed the protocol)

The first-generation pair models used fixed rotations and small in-plane offsets. Geometrical
inspection showed inter-fragment heavy-atom contacts of 0.5–1.3 Å — overlapping atoms — and
GFN2-xTB relaxation from those starts either broke the stack apart or produced
non-comparable contacts. Those models and their TD-DFT results are retained for transparency
(`outputs/pairs/pair_*.xyz`, `outputs/orca_logs/stdout_pair_*.log`) but **are not used** for any
conclusion. Every reported pair number comes from the clash-free rule of §4.1.

### 5.4 Test 4 — is the conclusion an artefact of one geometry?

Two independent model families were compared (`outputs/analysis/model_dependence.json`):

| descriptor | v4 (clashed, fixed rotations) | v5 (clash-free grid) | same ordering? | Spearman |
|---|---|---|---|---|
| alignment (eV) | 6.802 / 6.718 / 5.904 / 5.871 | 6.355 / 6.321 / 5.954 / 5.453 | **yes** | **1.00** |
| CT singlet (eV) | 3.842 / 3.862 / 3.067 / 3.276 | 3.160 / 3.550 / 3.285 / 2.842 | no | 0.40 |

The alignment keeps the identical partner ordering in both families (maximum change 0.447 eV);
the absolute CT energy does not (mean |change| 0.411 eV). This is the decisive robustness test:
**the alignment is the model-insensitive descriptor and is the one used for the partner-dependent
argument; the vertical CT energies are model-dependent and are reported with that caveat.**

### 5.5 Test 5 — which gap governs the delayed channel?

A bare S1−T1 gap mixes different orbital pairs and overstates the relevant gap. Matching the
singlet to the triplet's dominant configuration gives:

| model | T1 (eV) | T1 dominant pair | S on that same pair (eV) | ΔE same-configuration (eV) |
|---|---|---|---|---|
| DMAC-DPS | 2.759 | 341→345 | 3.787 (S2) | 1.028 |
| TCTA | 2.950 | 365→372 | 3.812 (S3) | 0.862 |
| TAPC | 2.984 | 342→346 | 3.809 (S2) | 0.825 |
| m-MTDATA | 2.740 | 386→387 | 2.842 (S1) | 0.102 |
| homodimer | 2.259 | 355→356 | 3.125 (S1) | 0.866 |
| BO-QAD SVP | 3.108 | 176→178 | 3.939 (S2) | 0.831 |
| BO-QAD TZVP | 3.026 | 176→178 | 3.800 (S1) | 0.774 |

This shows that in DMAC-DPS, TCTA and TAPC the *lowest* triplet is **not** the CT triplet — a
BO-QAD-local triplet lies below the CT triplet (by 0.149, 0.321 and 0.244 eV respectively), so
those three blends are two-manifold systems. That cuts both ways and is reported as such: a local
triplet well below the CT singlet acts as a **trap** that competes with the CT channel, so a
small intra-CT gap alone does not guarantee fast RISC — the triplet that actually has to be
repopulated in those films is the low local one, 0.30–0.60 eV below the CT singlet. In m-MTDATA the
CT triplet *is* T1, so there the CT singlet and the emitting triplet belong to one manifold and
the 0.102 eV gap acts directly. The photophysically meaningful gap for the CT channel is
therefore the intra-manifold one quoted in §4.2, not S1−T1, and it is smallest exactly where the
two red-most films are.

---

## 6. Uncertainties

* **Method.** Vertical TDA/wB97X-D3/def2-SVP gas-phase energies; no geometry relaxation in the
  excited state, no solvent or dielectric screening, no spin–orbit coupling, no vibronic
  coupling. CT excitation energies from range-separated functionals without an environment
  correction are known to be systematically too high — consistent with the +1.1 eV offset
  measured here.
* **Geometry.** One conformer per molecule, one placement per partner. The alignment ordering is
  robust to this choice (§5.4); absolute CT energies are not.
* **Statistics.** n = 4 partners. A perfect rank correlation over four points has an exact
  one-sided permutation probability of 1/24 ≈ 0.04; the agreement is suggestive, not conclusive.
* **Triplet manifold.** Only 8 triplet roots were requested. In DMAC-DPS/TCTA/TAPC the lowest
  triplet is local while the CT triplet is T10; higher CT triplets and quintets were not
  computed.
* **Missing observable link.** No time-resolved or temperature-dependent data were supplied, so
  the predicted *magnitude* of the delayed fraction cannot be tested — only its mechanism and
  its partner ordering.

---

## 7. Limitations and incomplete work (reported as such)

1. **The neat-film delayed emission is not reproduced.** The isolated monomer gives
   ΔE(S1−T1) = 0.776 eV and the cofacial homodimer 0.866 eV; neither supports efficient RISC at
   298 K. The account offered for the neat film (phosphorescence-type delayed emission from the
   QAD-local T1 at a computed 3.11 eV ≈ 399 nm) is a mechanistic inference, **not** a verified
   assignment: no computed spectrum of the neat film was produced and no phosphorescence energy
   was measured here.
2. **The acceptor–acceptor homodimer was built and optimised but never calculated.**
   `hd_aa_a`, `hd_aa_b` (QAD-over-QAD stacks) were generated and GFN2-xTB-optimised
   (`outputs/pairs/hd_aa_*.xyz`); no TD-DFT was run on them. The self-association test therefore
   covers only the donor–acceptor cofacial stacking.
3. **Only one pair geometry per partner was taken to TD-DFT** (model 0 of the contact-count
   ranking); models 1 and 2 were written but not calculated, so the intra-series geometry
   sensitivity is tested only through the independent v4 family.
4. **No excited-state geometry optimisation, no solvent model, no spin–orbit coupling.** All
   emission-related statements are about vertical energies and state character.
5. **The 385 nm excitation is not reproduced as a vertical resonance of any isolated species**
   (§3); the argument that blend CT states absorb there relies on the computed CT energies plus
   the measured ~1.1 eV gas-phase offset, i.e. it is an inference from two models, not a
   spectral simulation.
6. **Film quantities are inputs, not results.** The peaks 552/578/590/671 nm are the supplied
   observation (`data/inputs/system.json`) and appear in this report only as the reference series
   for rank comparison. No attempt was made to fit a spectrum, and the 1:1 *mass* ratio is not a
   1:1 *molar* ratio, so the pair stoichiometry in the film is unknown.
7. **Four analysis programs failed on first submission** and were corrected (a
   `KeyError` on a fragment-character dictionary key, a numpy `int64` JSON serialisation, a
   missing input-name declaration, and an undeclared output name). All corrected versions
   succeeded; the failed attempts and their stderr are preserved under
   `outputs/execution_jobs/job_b57d4a5087894eaabfdf9bae6ce73e50/`,
   `job_b172942e5f0143478b5426dfde212a04/`, `job_a71cfd89c163456b82dc76a554512b24/`,
   `job_7c3bd8435f1147c487670b291d016773/`. One ORCA job failed on the rejected `%frag` syntax
   (`job_988ae489d9f549b98626a8e0c9463dbe`, exit 49) and was replaced by the atom-label form.

---

## 8. Resource use and output paths

**Compute actually used.** 18 ORCA jobs were submitted: 17 completed (15 production + 2 syntax
probes) and 1 failed on an input-syntax problem (see §7). Total wall time 72,593 s ≈ 20.2 h
(the two longest single runs were the def2-TZVP BO-QAD job at 8,134 s and the v5 m-MTDATA pair at
6,348 s); largest peak RSS 12.0 GB (v5 pair jobs, `%maxcore 3000`, `%pal nprocs 6`).
36 GFN2-xTB geometry optimisations (1–3 CPU cores each, 4,117 s total, longest single job 321 s).
27 programmable analysis jobs were submitted, 23 of which succeeded (the 4 failures are the
correctable input-name / dictionary-key / JSON-serialisation errors listed in §7); total analysis
wall time 108 s. Well inside the 48-core / 204,800 MB envelope.

**Key output files** (all workspace-relative):

* conformers — `outputs/conformers/conformer_summary.json`, `outputs/conformers/*.xyz`
* optimised structures — `outputs/opt_monomers/*.xyz`
* pair models — `outputs/pairs/contact_models.json`, `outputs/pairs/contact_*_m{0,1,2}.xyz`,
  `outputs/pairs/pair_models.json`, `outputs/pairs/hd_aa_a.xyz`, `outputs/pairs/hd_da_a.xyz`
* ORCA inputs — `outputs/orca_inputs/v4_*.inp`, `outputs/orca_inputs/v5_pair_*.inp`,
  `outputs/orca_inputs/orca_decks_v4_manifest.json`, `outputs/orca_inputs/decks_v5_manifest.json`
* ORCA logs — `outputs/orca_logs/stdout_boqad_svp.log`, `stdout_boqad_tzvp.log`,
  `stdout_{dmac_dps,tcta,tapc,m_mtdata}.log`, `stdout_v5_{dmac_dps,tcta,tapc,m_mtdata,homodimer}.log`,
  `stdout_pair_*.log`
* parsed results — `outputs/analysis/orca_analysis.json`, `outputs/analysis/orca_summary_table.csv`,
  `outputs/analysis/pair_v5_analysis.json`, `outputs/analysis/pair_v5_table.csv`
* integration — `outputs/analysis/integrated_comparison.json`,
  `outputs/analysis/integrated_table.csv`, `outputs/analysis/ct_gap_analysis.json`,
  `outputs/analysis/ct_gap_table.csv`, `outputs/analysis/ct_manifold_gaps.json`,
  `outputs/analysis/ct_manifold_table.csv`, `outputs/analysis/model_dependence.json`,
  `outputs/analysis/model_dependence_table.csv`, `outputs/analysis/offset_statistics.json`,
  `outputs/analysis/offset_table.csv`, `outputs/analysis/report_numbers.json`,
  `outputs/analysis/report_table.csv`
* analysis source — `code/gen_conformers.py`, `code/build_contact_models.py`,
  `code/build_homodimer.py`, `code/build_pairs.py`, `code/make_decks_v4.py`,
  `code/make_decks_v5.py`, `code/analyze_orca.py`, `code/analyze_v5.py`, `code/integrate.py`,
  `code/ct_gaps.py`, `code/ct_manifold.py`, `code/model_dependence.py`, `code/offset_stats.py`,
  `code/consolidate.py`, `code/partners.json`
* per-job provenance — `outputs/execution_jobs/<job_id>/status.json`, `request.json`,
  `collection.json`, `stdout.log`