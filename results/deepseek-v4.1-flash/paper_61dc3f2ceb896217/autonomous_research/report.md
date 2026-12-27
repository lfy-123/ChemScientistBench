# WG-1: what carries the absorption, what emits, and why the two bands are separated

## Direct answer

In the 1,2-ethanediol model, WG-1 absorbs through a single dominant **donor → indolium charge-transfer** excitation at **2.626 eV (472.1 nm), f = 2.38**, and emits from the relaxed minimum of that *same* charge-transfer state at **2.150 eV (576.7 nm), f = 2.15**. The absorption–emission separation is **0.476 eV (3836 cm⁻¹, 104.6 nm)** and it decomposes exactly into **0.154 eV of solvent relaxation** toward the excited-state charge distribution at the Franck–Condon geometry plus **0.321 eV of adiabatic solute relaxation**. The emitting state retains 99.6 % charge-transfer character and 90 % of the absorber's oscillator strength, so the two bands are one electronic transition seen at two geometries, not two different states.

In the isolated molecule the same two donor orbitals produce **two** strong, closely spaced charge-transfer transitions — S1 at **2.335 eV (531.0 nm), f = 1.43** and S2 at **2.752 eV (450.5 nm), f = 1.14** — from the *different* triarylamine donors. Solvation merges them: the solvent does not change the indolium acceptor orbital, it changes how strongly each donor contributes, and it redistributes the total oscillator strength of the two lowest transitions (2.57 → 2.51, essentially conserved) into one band (2.38 + 0.12).

Against the supplied glycerol observations (582 nm absorption, 710 nm emission) the computed **emission/absorption energy ratio, 0.819, matches the observed 0.820**, but both computed bands sit about **0.4–0.5 eV too high**; the two emission features at 650 and 710 nm are **not reproduced or explained** by these calculations.

---

## 1. Question, models and what is deliberately excluded

The task asks for the molecular states and relaxation relationships that connect WG-1's separated absorption and emission bands, and its environment sensitivity, to two specified models: the chromophore in **1,2-ethanediol** and as an **isolated molecule**.

- Supplied identity retained: monocation C₅₆H₅₀N₃⁺ (109 atoms, 59 heavy), isomeric SMILES as given, styryl double bond **E** (one stereogenic double bond, RDKit `STEREOE` at atoms 4–5). The experimental **iodide counterion is not included**, so all calculations refer to the bare monocation.
- The observations in the input are in **glycerol** and in **ethanol/petroleum ether 1:9**. They are used here as an external comparison only; no calculation was done in either medium, and the text below keeps those numbers explicitly labelled as supplied.
- Not attempted, per scope: vacuum emission, twisted-state pathway, viscosity-dependent rates, aggregate dynamics, biological performance. No such mechanism is asserted anywhere in this report.

**Temperature:** no thermochemistry, frequencies or free energies were computed. All reported quantities are 0 K electronic energies and vertical transition energies; the continuum solvent model introduces no explicit temperature. Nothing here depends on a thermal population.

---

## 2. Action sequence

| # | Step | Software / method | Job |
|---|---|---|---|
| 1 | Conformer generation, graph/stereo retention | RDKit 2025.09.5, ETKDGv3 (40 conf., seed 20261201), MMFF94 | `job_34795da48081418887ad3af4cc3c4193` |
| 2 | S0 minimum, isolated molecule | ORCA 6.1.1, B3LYP-D3BJ/def2-SVP, def2/J, RIJCOSX, TightSCF, Opt | `job_0e4be3f1329a49db9161e63d967aa51a` |
| 3 | S0 minimum, 1,2-ethanediol | same + C-PCM(1,2-ethanediol) | `job_51ab56f2044e4e688b3ae23ff0bc4b88` |
| 4 | Vertical absorption, isolated | CAM-B3LYP-D3BJ/def2-SVP, TDA, 12 roots, NTO, UPOP, Loewdin | `job_7f92e515dad24a6d96d663cda2b42e78` |
| 5 | Vertical absorption, 1,2-ethanediol | same, C-PCM, non-equilibrium response | `job_c0d646a02ef443d58ed0a2d0955dfe75` |
| 6 | S1 minimum, 1,2-ethanediol | CAM-B3LYP TDA analytic gradients, IRoot 1, FollowIRoot, equilibrium C-PCM | `job_f4f8517a799d420681bb66452b23ee7d` |
| 7 | Emission, equilibrium solvent | CAM-B3LYP TDA, 8 roots, C-PCM, `CPCMEQ true` | `job_84798be840e349ab9a4e4353e2561d13` |
| 8 | Emission, frozen solvent | identical, `CPCMEQ false` | `job_5b75fc2879dd47dc90cef16ca329fb2a` |
| 9 | Functional check | B3LYP-D3BJ/def2-SVP TDA, 10 roots, same S0 geometries | `job_b1e567372519426baf2be8545bb8ab13`, `job_dfa2096bd16b461fbc42a7a1f5e3164f` |
| 10 | Parse and cross-tabulate all logs | `code/analyze_orca_outputs.py` (managed analysis job) | `job_552f2dd112674ef8bfc10155de956679` |
| 11 | Energy-convention audit | `code/energy_bookkeeping.py` | `job_9fa95ee1438a4ca483c9b70ab189f57f` |
| 12 | Derived comparison and decomposition | `code/derive_photophysics.py` | `job_1411b40379e24e8494b9490ddfe4e5fd` |

All ORCA runs are native jobs through `submit_native_job`; all parsing and arithmetic are managed Python jobs through `submit_analysis_program` (runtime `core`, inputs and outputs declared through `JobContext`). No numerical work was done in a shell. Total ORCA wall time across the seven production jobs: about 22.6 h (a single job used 2–28 MPI processes and up to 61 GB, inside the 48-core / 200 GB envelope).

### Settings that matter

- **Geometry vs. spectrum functional:** geometries are B3LYP minima; all transition energies are CAM-B3LYP. The S0 minima are therefore not stationary points of the spectroscopic functional — recorded as a limitation.
- **TDA, not full TD-DFT**, used throughout (ORCA `TDA true`), so the numbers are Tamm–Dancoff vertical energies.
- **Solvent response:** vertical absorption uses ORCA's default **non-equilibrium** C-PCM (ε∞); the S1 optimisation and the reference emission run use **equilibrium** C-PCM (ε), which is ORCA's default when analytic gradients are requested; a duplicate emission job with `CPCMEQ false` quantifies the convention's effect.
- **Orbital basis:** def2-SVP with the def2/J auxiliary basis and RIJCOSX; 214 orbitals, 202a HOMO / 203a LUMO in every job.

---

## 3. Important intermediate results

### 3.1 Conformer and ground states

ETKDGv3 produced 40 embeddings, reduced to 3 unique conformers (MMFF94: 224.712 / 224.712 / 224.730 kcal mol⁻¹); the lowest was carried forward. Ground-state optimisations converged in **17 cycles** (isolated) and **18 cycles** (1,2-ethanediol).

The isolated-molecule minimum met all five convergence criteria. The 1,2-ethanediol minimum met the gradient and step criteria (RMS gradient 1.9 × 10⁻⁵, MAX 1.0 × 10⁻⁴ Eh bohr⁻¹) but **not** the energy criterion (−6.6 × 10⁻⁶ Eh vs 5 × 10⁻⁶ Eh), and ORCA signalled convergence explicitly; the resulting energy is uncertain at the 10⁻⁵ Eh level, immaterial at the 0.1 eV scale used here.

SCF dipoles: 15.21 D (isolated S0), 16.29 D (ethanediol S0), 18.01 D (S0 density at the S1 geometry), 21.97 D (relaxed S1 density).

### 3.2 Absorption: state *character*, not root number

| model | state | E / eV | λ / nm | f | leading NTO | CT / % | hole on |
|---|---|---|---|---|---|---|---|
| isolated | S1 | 2.3352 | 531.0 | 1.432 | 0.9745 (202a→203a, 0.727) | 99.6 | benzo-ring donor 73 %, styryl donor 11 % |
| isolated | S2 | 2.7520 | 450.5 | 1.137 | 0.9578 (201a→203a, 0.695) | 93.5 | styryl donor 37 %, benzo donor 26 % |
| ethanediol | S1 | 2.6255 | 472.1 | 2.382 | 0.9419 | 99.6 | benzo donor 43 %, styryl donor 27 % |
| ethanediol | S2 | 3.4320 | 361.3 | 0.123 | 0.9369 | 99.6 | benzo donor 38 % |

The two environments do **not** share a state numbering. In the isolated molecule the two lowest roots are *distinct* CT transitions, each dominated by one donor orbital (202a or 201a) into the same acceptor 203a. In 1,2-ethanediol root 1 is a near-equal mixture of **both** configurations (0.478 of 201a→203a and 0.400 of 202a→203a), while root 2 has become weak. That is why the report talks about donor→acceptor CT states rather than "S1".

Two consistency checks are recorded:

- **Kohn–Sham gap is not the excitation energy.** ε LUMO − ε HOMO is 3.2501 eV (isolated) and 4.3743 eV (ethanediol), i.e. 0.92 and 1.75 eV *above* the corresponding S1 energies. The gap is quoted only to make that non-identity explicit; it is not used as an optical quantity anywhere.
- **Summed strength is conserved, its distribution is not.** f(S1)+f(S2) = 2.57 (isolated) and 2.51 (ethanediol). Solvation moves intensity from two strong bands into one.

### 3.3 The emitting state and its relaxation

Optimising root 1 with analytic gradients in equilibrium C-PCM lowered the TDA energy monotonically from **2.4712 eV** at the starting S0 geometry to **2.1499 eV** at the minimum in 12 cycles (all criteria met; RMS gradient 9.4 × 10⁻⁶, MAX 5.9 × 10⁻⁵ Eh bohr⁻¹). Structural changes:

| quantity | S0 (ethanediol) | relaxed S1 | change |
|---|---|---|---|
| styryl C=C (atoms 4–5) | 1.3783 Å | 1.4034 Å | +0.025 |
| core–styryl C | 1.4145 Å | 1.3879 Å | −0.027 |
| styryl–phenyl C | 1.4330 Å | 1.4171 Å | −0.016 |
| phenyl / indolium-5-ring dihedral | 15.57° | 7.03° | −8.5° |
| styryl C–C=C–C torsion | −179.4° | 179.5° | ≈0 (planar throughout) |
| donor N angle sums | 360.0° | 360.0° | no pyramidalisation |

The relaxation is a **planarising bond-order rearrangement of the styryl bridge** that couples the donor to the acceptor more strongly. It is *not* a torsion: the bridge stays within 0.6° of planar in the S0 minima and in the relaxed S1. This is also why no twisted-state pathway was pursued — the computed S1 minimum is planar.

### 3.4 Emission and the exact decomposition of the separation

At the relaxed S1 geometry, with identical settings except the solvent-response flag:

- **equilibrium C-PCM: 2.1499 eV → 576.7 nm, f = 2.153**, leading NTO 0.9562, CT 99.6 %, configurations 202a→203a (0.561) + 201a→203a (0.339). Next state 3.359 eV (f = 0.225), i.e. 0.888 eV higher.
- **non-equilibrium C-PCM: 2.3199 eV → 534.4 nm, f = 2.330.**

The equilibrium emission job reproduces the last TDA energy of the optimisation to **0.000000 eV**, confirming that both refer to the same minimum.

Decomposition (each term is a difference of computed numbers; the closure residual is 0.000):

```
E(abs, non-eq, S0 geom)                 = 2.6255 eV
 − E(S1, eq, S0 geom)                   = 0.1543 eV   solvent equilibration at Franck–Condon geometry
 − E(S1, eq, relaxed S1 geom)  [= emission] = 2.1499 eV   solute relaxation 0.3213 eV
 ---------------------------------------------------------------
 Stokes shift                            = 0.4756 eV (3836 cm⁻¹, 104.6 nm)
```

Read the other way: with the solvent frozen in both directions the separation would be 0.3056 eV. The solvent-equilibration term alone, 0.154 eV (1245 cm⁻¹), is the part that a rigid, high-viscosity medium such as glycerol could suppress — which is the only link this work offers to the reported environment dependence, and it is a hypothesis, not a computed viscosity effect.

The emission/absorption oscillator-strength ratio is **0.904** and the energy ratio **0.819**.

### 3.5 What solvation actually changes

The acceptor is invariant; the donor side is not.

- MO 203 (acceptor) composition: 69.7 % core + 23.4 % styryl phenyl (isolated) → 72.8 % + 21.8 % (ethanediol); donor weight 0.4 % in both.
- MO 202 (donor): **92.5 %** fused-ring triarylamine in the isolated molecule → **68.2 %** in 1,2-ethanediol, the remainder spreading over core (18 %), styryl donor (8 %) and styryl phenyl (6 %).
- Mulliken charge change on S1 excitation: core −0.440 e, benzo donor **+0.547 e** (isolated); core −0.294 e, styryl donor **+0.205 e**, benzo donor +0.027 e (ethanediol).

The two projections **disagree quantitatively** — the configuration-weighted Loewdin hole splits more evenly between the donors (43 % / 27 %) than the Mulliken total density change (0.03 e / 0.21 e). That disagreement is itself informative: in solution the canonical donor orbitals are strongly mixed, so neither a root index nor a single population scheme is a state label. The qualitative statement common to both projections — acceptor unchanged, donor-side redistribution — is what the conclusion rests on.

### 3.6 Energy-convention audit

ORCA prints several energies per job. `code/energy_bookkeeping.py` verified, for all **26** printed single-point energies across the seven logs, that

```
FINAL SINGLE POINT ENERGY = Total Energy (ground-state SCF) + DE(CIS) + E(D3BJ)
```

with a maximum absolute residual of **5.6 × 10⁻¹⁰ Eh**. In the emission job the SCF→final offset is 2.1499 eV, i.e. exactly the transition energy, so the two are never interchangeable. All transition energies quoted above are DE(CIS)/state energies; absorption-table rows agree with the state energies to < 0.5 meV.

---

## 4. Sensitivity and uncertainty

**Functional.** B3LYP at the same S0 geometries gives S1 = 1.1005 eV (1126.6 nm, f = 0.397) isolated and 1.9503 eV (635.7 nm, f = 0.819) in 1,2-ethanediol — **1.235 and 0.675 eV below CAM-B3LYP** — and re-orders the intensities (its brightest state is S2, f = 1.86 and 1.49). The B3LYP isolated-molecule value of 1127 nm is not a physically credible visible band; it is the collapse of CT energies in a global hybrid with low exact-exchange fraction. CAM-B3LYP is therefore the production method and B3LYP is reported only as the lower bracket of a ±0.7–1.2 eV systematic uncertainty.

**Geometry.** At the unoptimised MMFF94 conformer, CAM-B3LYP gives S1 = 3.4277 eV (361.7 nm) in 1,2-ethanediol — **0.80 eV above** the value at the DFT minimum — and 2.6434 eV (469.0 nm) isolated. Charge-transfer energies are as geometry-sensitive as they are functional-sensitive, which is precisely why the pilots on the mechanics geometry were discarded from the results.

**Solvent-response convention.** Equilibrium vs non-equilibrium changes the emission energy by 0.170 eV (1371 cm⁻¹); the choice for the absorption side changes the derived solvent term by a similar amount. Reported values state which convention each number uses.

**Model chemistry.** Continuum solvent with no counterion, no specific hydrogen bonding, no glycerol and no low-polarity medium; only one of three MMFF conformers carried through.

**Net position:** differences within the CAM-B3LYP/DFT-geometry/CPCM protocol are meaningful at the 0.01–0.05 eV level for state separations and at the ~0.15–0.2 eV level for quantities that mix solvent conventions. Absolute band positions carry a systematic uncertainty of order 0.5–1 eV.

---

## 5. Comparison with the supplied observations

| quantity | computed (1,2-ethanediol) | supplied (glycerol) |
|---|---|---|
| absorption | 2.626 eV / 472.1 nm | 582 nm → 2.130 eV |
| emission | 2.150 eV / 576.7 nm | 710 nm → 1.746 eV |
| Stokes shift | 0.476 eV (3836 cm⁻¹) | 0.384 eV (3080 cm⁻¹) |
| emission/absorption energy ratio | **0.819** | **0.820** |
| computed − observed | absorption +0.495 eV, emission +0.404 eV | |

The dimensionless band separation agrees to three decimals and the computed Stokes shift is 1.24× the observed one, while the absolute positions are displaced in the same direction by a nearly common amount (differential 0.092 eV). That pattern supports the *assignment* — one CT state, large relaxation-induced separation — but it does not validate the absolute excitation energies, and it cannot be used as a solvatochromism prediction because no non-polar absorption wavelength was supplied and no glycerol calculation was performed.

The two supplied emission features at **650 and 710 nm** lie **0.161 eV (1300 cm⁻¹)** apart. That spacing is compatible with either a vibronic progression on one CT state or two emissive species; these calculations — a single planar S1 minimum, one strong emitting transition, no vibronic treatment — **do not distinguish** the two possibilities, and no label such as "TICT" or "aggregate emission" is attached to them.

---

## 6. Limitations (summary; full list in `report/results.json`)

1. B3LYP geometries with CAM-B3LYP spectra; S0 minima are not stationary for the spectroscopic functional.
2. One conformer of three; conformer sensitivity untested.
3. Bare monocation: no iodide, no specific solvation, no glycerol, no low-polarity medium.
4. Vertical transitions plus one adiabatic minimum only: no vibronic structure, no band shapes, no rates, no quantum yields.
5. The 650/710 nm pair is unexplained; no twisted-state or aggregate mechanism is claimed.
6. Excited-state fragment charges from Mulliken and Loewdin analyses differ quantitatively; only their common qualitative content is used.

---

## 7. Artefacts

All paths are workspace-relative. Primary evidence:

- Structures: `outputs/structures/wg1_conf0.xyz`, `outputs/structures/wg1_s0_gas_opt.xyz`, `outputs/structures/wg1_s0_ediol_opt.xyz`, `outputs/structures/wg1_s1_relaxed_ediol.xyz`
- ORCA logs: `outputs/execution_jobs/job_7f92e515dad24a6d96d663cda2b42e78/stdout.log` (isolated absorption), `outputs/execution_jobs/job_c0d646a02ef443d58ed0a2d0955dfe75/stdout.log` (ethanediol absorption), `outputs/execution_jobs/job_f4f8517a799d420681bb66452b23ee7d/stdout.log` (S1 optimisation), `outputs/execution_jobs/job_84798be840e349ab9a4e4353e2561d13/stdout.log` and `outputs/execution_jobs/job_5b75fc2879dd47dc90cef16ca329fb2a/stdout.log` (emission, equilibrium / non-equilibrium), `outputs/execution_jobs/job_b1e567372519426baf2be8545bb8ab13/stdout.log` and `outputs/execution_jobs/job_dfa2096bd16b461fbc42a7a1f5e3164f/stdout.log` (B3LYP check)
- Parsed state table and fragment populations: `outputs/execution_jobs/job_552f2dd112674ef8bfc10155de956679/outputs/analysis/final_state_table.csv`, `.../final_orbital_fragment_populations.csv`, `.../final_states_summary.json`
- Energy-convention audit: `outputs/execution_jobs/job_9fa95ee1438a4ca483c9b70ab189f57f/outputs/analysis/energy_bookkeeping.json`
- Derived quantities and Stokes decomposition: `outputs/execution_jobs/job_1411b40379e24e8494b9490ddfe4e5fd/outputs/analysis/derived_photophysics.csv`, `.../derived_photophysics.json`
- Programs: `code/build_wg1_structure.py`, `code/analyze_orca_outputs.py`, `code/energy_bookkeeping.py`, `code/derive_photophysics.py`; inputs: `code/orca/*.inp`
- Failed analysis attempts (kept for audit): `outputs/execution_jobs/job_1f54175d9f484594afce30037044d49e/stderr.log`, `.../job_cb3bb5ff1fbe4737b397c5582fb705e5/stderr.log`, `.../job_d40e8a28544c42caa2c934ee23d5d5c1/stderr.log`

The machine-readable equivalent, with definitions, units and conditions for every number, is `report/results.json`.