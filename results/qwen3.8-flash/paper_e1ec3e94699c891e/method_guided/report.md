# Molecular account of the luminescence and light-induced ROS-related behavior of YBL-OH, YBL and YOL

**Submission:** research-submission/v1-20261014 · `report/results.json` (stable ID links) · ORCA 6.1.1 managed jobs + managed Python (numpy/rdkit) analysis jobs · run 2026-12-07 → 2026-12-09.

All numbers below are reproduced from the registered evidence artifacts
(`outputs/execution_jobs/job_98a6661868e9408caa1f5dbde928869d/outputs/es_final.json`,
`outputs/execution_jobs/job_a121c6f14b3848cbac11c511f7caaf84/outputs/tune_summary3.json`,
`outputs/execution_jobs/job_3ac0373eb70e4fe69b6c80362f41e59d/outputs/geometry_summary.json`)
and the per-job stdout logs under `outputs/execution_jobs/<job_id>/`.

---

## 1. Question, scope and final answer

The task: connect the luminescence (long-wavelength fluorescence; fluorescence rising as ethanol fraction in DMSO/ethanol goes 0→99%) and the light-induced ROS-indicator behavior (all three dyes give a light-dependent DCFH increase under 470 nm, 50 mW cm⁻², 5 µM dye / 10 µM DCFH in PBS) of the three bromide-salt dye cations YBL-OH, YBL (quinolinium acceptors; N-alkyl tail 8-OH vs nonyl) and YOL (pyridinium acceptor, nonyl tail) with one molecular account. Quantitative ROS yields, ISC rates, spin–orbit coupling, O₂ reaction pathways, bulk heating and therapeutic performance are out of scope per the task; an observed ROS-indicator difference is not treated as a distinct molecular rate constant.

**Final account (summary of conclusions C1–C5 in results.json):**

1. **One shared chromophore, one shared emissive state.** Every dye is a donor–π-bridge–acceptor cation (triphenylamine donor / (E)-styryl–thiophene–phenylene bridge / N-heterocyclic acceptor). At the Franck–Condon (S0-minimum) geometry R₀ the S₁ state of each dye is a ~98 % single-excitation HOMO→LUMO **intramolecular charge-transfer (CT)** state — hole on the donor (≈68–69 %), electron delocalized over the planar bridge (≈38–44 %) and acceptor (≈37–41 %) — and it is *strongly allowed* (f ≈ 1.34–1.43) at **1.58–1.72 eV (784/779/722 nm)**. This directly places absorption/emission deep in the red/NIR: the long-wavelength luminescence of all three dyes is the same D→(B/A) CT transition. T₁ has the same spatial partition (ΔSCF frontier SOMO: donor 57–59 % + bridge/acceptor).
2. **Aggregation-sensitive fluorescence ↔ restricted intramolecular motion.** The softest coordinates that build and drain the CT state are the TPA phenyl propeller twists and, secondarily, the thiophene–phenylene bridge torsion. At the S₀ minimum the phenyls sit at 49–50° to the N(C)₃ plane; on relaxing the S₁ surface they flatten to 30–32° **in all three dyes**, while the conjugated bridge stays planar (≤1.2°). The Stokes-like reorganization is 0.73–0.77 eV, concentrated in exactly these torsions, and the emissive S₁ minimum carries strongly reduced oscillator strength (f: 1.35→0.13). A more viscous/aggregation-prone medium (higher ethanol fraction) restricts these motions, suppresses the torsion-driven nonradiative channel, and raises fluorescence — the spatial and energetic correspondence the computational route asked us to test. (Energetic/structural correspondence only — no rate was computed.)
3. **ROS-related excitation energetics are open and shared.** 470 nm light is 2.637 eV, which lands **on the bright S₂ band (2.45–2.65 eV, f ≈ 1.8) of every dye**, i.e. above the allowed S₁ — so photoexcitation efficiently populates the CT manifold and internal conversion delivers CT S₁ population. The low triplet manifold is close by: T₁(vertical) = 1.02–1.14 eV (TD-DFT) or 1.12–1.25 eV (ΔSCF, ⟨S²⟩ = 2.003, clean triplets), with consistently referenced **S₁−T₁ separations of 0.43–0.58 eV**. Energetically, access to reactive triplet character under 470 nm exists for all three dyes; the between-dye energy differences (0.01–0.14 eV) are far too small to convert an observed DCFH-signal difference into a molecular rate statement. The calculations establish a **finite energetic propensity common to the three dyes**, not a ranking of yields.
4. **Where the dyes actually differ is the acceptor ring, not the tail.** YOL's pyridinium (vs quinolinium) uniformly raises S₁ and T₁ by ~0.12–0.14 eV, excludes the alkyl tail from the excited electron (particle tail fraction 1.5 % vs 12–13 %), and shows the largest bridge-twist response at S₁ (thiophene–phenylene 5.3→10.3°). YBL-OH's hydroxyl tail — 4.05 Å from the acceptor N, no intramolecular contact — leaves every π-state within 0.01–0.02 eV of YBL.

## 2. Computational route as executed

Authorized by `computational_route.md`; every stage ran as a managed job (182 job records; none of the reported numbers come from a failed attempt).

| Stage | What was done | Key results |
|---|---|---|
| S₀ structures (I1) | RDKit ETKDG/MMFF conformers → GFN2-xTB screen → B3LYP-D3BJ/def2-SVP CPCM(water) S₀ optimization; topology-aware torsion/planarity analysis | planar E-bridge (\|179.4–179.9\|°), planar acceptor bicycle, TPA phenyls 49–50°, thiophene–phenylene 5.3–7.6° |
| Optimal tuning (I2) | External J(µ)=ε_HOMO(µ)+IP_ΔSCF(µ), LC-BLYP/def2-SVP/CPCM(water), 11-point µ grid 0.005–0.47, cation(1,1)+dication(2,2) at frozen R₀; µ* by bracket interpolation. Tuning was defined by physics (ΔSCF IP) before any spectrum was computed and never fit to targets or rankings. | µ* = 0.01553 / 0.01537 / 0.01613 bohr⁻¹; IP(µ*) = 4.661/4.676/4.650 eV |
| Vertical spectroscopy (I3) | TD-DFT LC-BLYP(µ*)/def2-SVP/CPCM(water) at R₀: 6S+6T combined roots + 12 singlets; DoNTO + Mulliken fragment-per-MO populations (fragments donor/bridge/acceptor/tail labelled in the coordinate blocks); ΔSCF UKS(1,3) T₁; B3LYP-D3BJ baseline | see §3 tables |
| Emission side (I4) | TD-DFT IRoot=1 S₁ relaxation at the same level; adiabatic gap, vertical-emission proxy, Stokes shift, geometry response R₀→R_S1 | see §3 |
| Cross-molecule mapping (I5) | Common-scale comparison; mapping onto 470 nm / ethanol-fraction observations within scope | see §1, §4 |

Method notes: D3BJ dispersion is **invalid with LC-BLYP in ORCA 6.1.1** (fatal D3-parameterization error after the science section — the pilot job `job_e71a169aba914412a291680664077a21` is preserved as evidence); dispersion was therefore applied only to the B3LYP baseline, consistent across the three dyes. Parser-level conventions (NTO header 1-based vs 0-based transition table; singlet/triplet roots sharing integer indices; 0-based NTO MO pair indices) were validated against the raw logs and fixed in the final analysis script `code/es_analysis3.py`.

## 3. Key numbers (all verticals: ΔE(X)=E_X(R₀)−E_S₀(R₀), CPCM water, def2-SVP, own µ* per dye)

**Excited-state energies (eV):**

| quantity (definition) | YBL-OH | YBL | YOL |
|---|---|---|---|
| S₁ vertical (TD-DFT; 784/779/722 nm) | 1.581 | 1.592 | 1.717 |
| f(S₁) | 1.353 | 1.433 | 1.337 |
| S₂ vertical / f | 2.460 / 1.801 | 2.448 / 1.803 | 2.649 / 1.860 |
| T₁ vertical (TD-DFT) | 1.040 | 1.018 | 1.140 |
| T₁ vertical (ΔSCF, ⟨S²⟩≈2.003) | 1.152 | 1.123 | 1.248 |
| S₁−T₁ (TD–TD, consistent refs) | 0.541 | 0.574 | 0.577 |
| S₁−T₁ (TD–ΔSCF) | 0.429 | 0.470 | 0.469 |
| adiabatic S₁ gap E_tot(S₁,R_S1)−E_S₀(R₀) | 0.919 | 0.906 | 1.068 |
| vertical emission proxy E(S₁−S₀ at R_S1) / f | 0.843 / 0.126 | 0.823 / 0.123 | 0.984 / 0.160 |
| Stokes-like shift S₁(R₀)−S₁(R_S1) | 0.738 | 0.769 | 0.733 |
| B3LYP S₁ vertical (control) | 1.937 | 1.923 | 2.087 |
| KS HOMO–LUMO gap at µ* (orbital, NOT a state energy) | 1.571 | 1.548 | 1.698 |
| KS HOMO–LUMO gap, B3LYP (separate again) | 2.037 | 2.003 | 2.180 |

**Spatial character of S₁ (NTO Mulliken fragments, %; donor/bridge/acceptor/tail):**

| | hole (YBL-OH) | particle (YBL-OH) | hole (YBL) | particle (YBL) | hole (YOL) | particle (YOL) |
|---|---|---|---|---|---|---|
| dominant | donor 68.9 | acceptor 38.0 ≈ bridge 37.9 | donor 68.1 | bridge 38.2 ≈ acceptor 37.2 | donor 69.3 | bridge 44.3 / acceptor 41.2 |
| full vector | [68.9, 20.9, 8.5, 1.7] | [11.5, 37.9, 38.0, 12.7] | [68.1, 21.0, 9.1, 1.9] | [12.3, 38.2, 37.2, 12.4] | [69.3, 22.1, 8.2, 0.4] | [12.9, 44.3, 41.2, 1.5] |

Leading NTO pair weight 0.983–0.986 in all three dyes (HOMO→LUMO, MOs 161→162 for the C41/C42 cations, 148→149 for YOL). S₂ keeps the same donor-hole → bridge/acceptor-particle CT motif with larger amplitude (f≈1.8). The strict "CT flag" in the automated classifier (>45 % particle on a single fragment) reads False only because the particle splits nearly evenly between bridge and acceptor — the spatial vectors above are the primary evidence.

**Geometry response R₀ → R_S1 (°):** TPA phenyl twist vs N(C)₃ plane: 49.2/49.7 → 29.7/31.6 (YBL-OH); 49.4/50.2 → 31.6/30.1 (YBL); 49.4/50.0 → 30.7/30.8 (YOL). Acceptor-vs-vinylene plane angle stays ≤1.17; thiophene–phenylene twist 7.6→3.4 (YBL-OH), 5.3→7.0 (YBL), 5.3→10.3 (YOL).

**Resource use (actual):** 182 managed job records (141 success, 40 failed attempts preserved, 1 invalid request), ≈299 CPU-hours across ~10 days wall; peak concurrency within the 48 CPU / 204800 MiB envelope; heaviest stages: S₁ relaxations (6.2 h, 5.0 h, 8.0 h on 8 cores) and the 99 single points of the µ-grid (4 cores each). Three batch records under `outputs/action_batches/`.

## 4. Linking to the observations, with explicit limits

* **Long-wavelength emission.** The allowed CT S₁ at 1.58–1.72 eV (absorption onset NIR) plus the small adiabatic gap (0.91–1.07 eV) reproduce the observed red emission qualitatively. Caveat: the very small tuned µ* (~0.015 bohr⁻¹, near the pure-BLYP short-range limit forced by the shallow ΔSCF IP ≈4.66 eV) means residual delocalization error can *underestimate* the CT emission energy; the vertical scale (load-bearing against the B3LYP control at +0.36 eV) and the cross-dye ordering (identical protocol per dye) are the robust statements.
* **Ethanol-fraction fluorescence increase.** Direct computed correspondence: the S₁ relaxation coordinate is the TPA propeller twist (49→31°) with a 0.73–0.77 eV reorganization and a ~10× collapse of f at the emissive minimum. Restricting these intramolecular motions (poorer solvent → aggregation) blocks the torsional nonradiative path — the route's restricted-intramolecular-motion hypothesis, supported spatially and energetically. Not computed: dynamics, viscosity, aggregate exciton couplings; the statement stays a mechanism correspondence.
* **470 nm DCFH assay.** 2.637 eV matches the bright S₂ (f≈1.8) of every dye; all three therefore load the same CT manifold under the assay conditions, and all three have low, similarly spaced triplets (S₁−T₁ 0.43–0.58 eV; T₁ high enough above the ~0.98 eV O₂ ¹Δg level to make energy transfer formally exergonic — stated as energetics only). The measured light-dependent DCFH increase for all three dyes is thus consistent with a shared molecular enabling architecture. Any inter-dye signal difference lies within ±0.14 eV of state energies and **cannot** be read as a molecular rate or yield difference from this dataset (no SOC/ISC/²O₂ kinetics computed — out of scope by task design).

## 5. Honest accounting of failures and caveats

* 40 failed managed jobs are preserved under `outputs/execution_jobs/` (SCF failures on far-µ grid points for charged states, ORCA keyword/format probes, the LC-BLYP+D3BJ fatal, superseded parser scripts). None contributed numbers; the µ* brackets used successful grid points only.
* S₁ relaxations terminated normally with converged SCF and converged **gradient** criteria (RMS and MAX gradient YES for all three dyes), but the last ORCA geometry-convergence table still flags two rows NO for every dye: Energy change (9.5e-6 / 1.9e-5 / 2.3e-6 Eh vs 5e-6) and MAX step (7.2e-3 / 1.6e-2 / 3.2e-2 au vs 4e-3). So R_S1 is a *near-converged* minimum, not a fully tight one; the derived adiabatic gaps and vertical-emission proxies carry a geometric uncertainty estimated at <0.05 eV (observed per-cycle energy drift ≤2e-5 Eh). The toolbox job observation `optimization_converged: true` reflects the gradient criteria; ORCA's own final verdict line reads "The optimization has not yet converged - more geometry cycles are needed", and that is the claim used here.
* TD-DFT vs ΔSCF triplets differ by ~0.1 eV systematically; both values are always shown and never mixed within a comparison.
* def2-SVP basis throughout; absolute energies would shift at TZVP, relative per-dye comparisons are protocol-matched.
* Isolated cations in a water continuum — the DMSO/ethanol titration and PBS/bio environment are modeled only as the continuum + the structural arguments above.

## 6. Reproducibility

Scripts: `code/gen_tune_decks_fine.py`, `code/tune_analysis3.py` (tuning), `code/gen_es_decks.py` (all 15 spectroscopy decks, fragment labels embedded), `code/es_analysis3.py` (final synthesis → `es_final.json`), `code/geom_analysis.py` (S₀ descriptors). Inputs: `data/inputs/molecular_identities.json`, `data/inputs/system.json` (unmodified). Decks: `outputs/execution_jobs/job_46077aa9b11b4996bcb833238df0ea05/outputs/es_decks/*.inp`; S₀ structures `outputs/structures_s0/*.xyz`; full job evidence `outputs/execution_jobs/<job_id>/{stdout.log,collection.json}`. The complete ID-linked record (hypotheses → investigations → evidence → conclusions) is in `report/results.json`; every path listed there exists in the workspace and is verified against the output contract.
