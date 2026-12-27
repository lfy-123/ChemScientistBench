# WG-1 (C56H50N3+): separated absorption/emission bands and environment sensitivity — computational account

**Deliverable pair:** `report/results.json` (structured) + this report. All calculations were run as observable managed jobs (`submit_native_job`, `submit_action_batch_async`, `submit_analysis_program`, `execute_action`); job evidence lives at `outputs/execution_jobs/<job_id>/`, batch records at `outputs/action_batches/<batch_id>/`.

## 1. Direct answer (one paragraph)

WG-1's optical behavior is explained by a **single bright intramolecular-charge-transfer (ICT) state** that serves as both the absorbing and the emitting state. The excitation is one dominant HOMO→LUMO transition (NTO weight 0.93–0.94): electron density moves from the **para-diphenylaminophenyl donor terminus** (65 % of the HOMO) across the **E-configured styryl bridge** (50 % of the LUMO) into the **N-ethyl/gem-dimethyl benzoindolium cation core** (45 % of the LUMO); donor–acceptor orbital centroid separation ≈ 13 Å. Absorption is the **vertical** S0→S1(ICT) transition at the ground-state geometry (model values 456.7 nm isolated / 424.9 nm in the 1,2-ethanediol SMD continuum, f ≈ 2.1). Emission is the **vertical S1→S0 transition from the geometrically relaxed S1 minimum**, which planarizes the indolium–vinyl twist (−20° → −10°) and equalizes the polymethine bonds (C=C 1.37 → 1.40 Å, C=N 1.32 → 1.37 Å) **without E/Z isomerization** (bridge dihedral stays trans, 176.7–179.3°). This Franck–Condon relaxation costs 0.41–0.46 eV, producing the observed **separated bands** (model emission 538.9 / 505.1 nm, i.e. 80–82 nm Stokes shift; the experimental 582 → 710 nm gap in glycerol is 0.42 eV, the same order). Both specified models (SMD 1,2-ethanediol solution and isolated molecule) contain the **same physical states** with nearly the same strengths (f 2.0–2.2); the environment enters only modestly and with a definite sign because **μ(S1) ≈ 11.2–11.5 D < μ(S0) ≈ 14.5–14.8 D at the same geometry**: the polar continuum slightly **widens** the ICT gap (+0.11 eV absorption, +0.16 eV emission electronic components). The large experimental fluorescence *enhancement* in glycerol and in ethanol/petroleum-ether 1:9 therefore cannot be assigned to static solvatochromism of these states; it is consistent with viscosity-controlled nonradiative deactivation along the very donor–bridge torsions that define the relaxation coordinate — a dynamics effect outside the requested equilibrium models.

## 2. Systems, models, and states (strict electronic-state policy)

- **Molecule:** WG-1 monocation, SMILES retained exactly as supplied (`CC[N+]1=C(/C=C/…)`), C56H50N3+, 109 atoms, **charge +1, multiplicity 1 declared in every input** (`* xyz 1 1`; `method_spec.charge=1, multiplicity=1` for Actions). Stereo verified: RDKit CIP label **E** on the styryl double bond (`outputs/execution_jobs/job_33484d90037f42808a8be37d7df8aa28/outputs/wg1_identity.json`).
- **Conformers:** 40 ETKDGv3/MMFF94s frames → 6 deduplicated → GFN2-xTB 6.7.1 optimization (managed batch `batch_d48411352770467781b5cd3768c3b84f`, optimization_level loose); all six within ~1.1 mEh; conf4 (`outputs/structures/wg1_xtb_opt_conf4.xyz`, −153.866513 Eh) used as the single seed for both environments.
- **Solution model:** SMD continuum with `SMDsolvent "1,2-ethanediol"` (equilibrium, linear-response); **isolated-molecule model:** vacuum (no implicit or explicit solvent).
- Atom ordering (identity → xTB → ORCA → analysis) is preserved end-to-end and asserted in the analysis programs.

## 3. Action sequence actually executed

| # | Step | Software / method | Job id | Status |
|---|------|-------------------|--------|--------|
| 1 | SMILES → E-confirmed 3D conformers | RDKit (managed analysis runtime) | job_33484d90037f42808a8be37d7df8aa28 | success |
| 2 | GFN2-xTB conformer opt (6 items) | xtb 6.7.1, Action `optimize_geometry` | batch_d48411352770467781b5cd3768c3b84f | success |
| 3 | S0 opt vacuum | ORCA 6.1.1 wB97X-D3/def2-SVP Opt | job_08fc9cae9724434f8d7d38797c0b3c32 | success (−2325.906884 Eh) |
| 4 | S0 opt SMD ethanediol | same + %cpcm SMD | job_efaa362b5c5d420ca185f2c40497071a | success (−2325.974299 Eh) |
| 5 | Vertical absorption vac/SMD | wB97X-D3 TD-DFT (full, NRoots 10) | job_0737adae9ea1…, job_7b8e0005cb63… | success |
| 6 | S1 relaxation vac / SMD | wB97X-D3 TDA IRoot 1 Opt LooseOpt | job_1bbd5beb6b54…, job_a886e2f24766… | success (−2325.752466 / −2325.752377 Eh state energy) |
| 7 | Vertical emission at S1 minima | TD-DFT NRoots 6 at relaxed geom | job_6ed3944dce50…, job_f7fd44c7eba7… | success |
| 8 | Environment decomposition (3 crossed single points) | SMD@vac-S0; vac@SMD-S0; vac@SMD-S1 | job_35a64bc4a4ff…, job_43da9199bfaf…, job_ca63e06e2603… | success |
| 9 | Functional robustness (B3LYP-D3, TPSSh) × (vac, SMD) | TD-DFT NRoots 10 | job_c4b9c8c1ccbd…, job_6344959604bb…, job_1a13eed88221…, job_cbd6641fcae7… | success |
| 10 | Basis robustness def2-TZVP (vac, SMD absorption) | TD-DFT | job_b552d2c633f6…, job_d6d7b4cf9eb1… | success |
| 11 | Wavefunction exports (orca_2json: MOs + S) | ORCA 6.1.1 native | job_1a97f006…, job_1f17c0db…, job_57bf4565…, job_c5d2479d… | success |
| 12 | Mulliken fragment MO analysis (numpy program) | managed analysis runtime | job_7d5c71ebbe3d4d1d8f76e15b7292d4ee | success |
| 13 | Geometry/dihedral/RMSD analysis (rdkit program) | managed analysis runtime | job_a33c5159843b430d8f064a13b06d79f4 | success |
| 14 | S1 TDA frequency confirmation ×2 | ORCA TDA IRoot 1 Freq | job_84b47c6ea254…, job_9f5fc4101983… | **canceled** (see §7) |

Failed/canceled prototypes are listed in §7. ORCA inputs: `code/orca/*.inp`.

## 4. Which physical excitations carry absorption (required identification)

wB97X-D3/def2-SVP full TD-DFT at the respective S0 minima:

| Model | State | Energy | λ | f | Dominant NTO pair |
|-------|-------|--------|---|---|-------------------|
| Isolated (vacuum) | S1 | 2.7148 eV | 456.7 nm | 2.175 | 202→203 (H→L), n = 0.940 |
| 1,2-ethanediol (SMD) | S1 | 2.9183 eV | 424.9 nm | 2.037 | 202→203, n = 0.936 |

All other roots (S2–S10) are weak (f ≤ 0.55) in the visible window; def2-TZVP shifts S1 by only −0.025 / −0.035 eV with f 2.163 / 2.046 → the absorption is **one ICT excitation**, same in both models. The fragment decomposition (job_7d5c71eb…) gives the donor/acceptor bookkeeping: HOMO = 65.1 % diphenylamino donor + 34.4 % indolium core; LUMO = 50.4 % styryl bridge + 44.6 % core (≈ 0 % cross-contamination), centroids 13.39 Å apart. This is a hemicyanine/benzoindolium-type push–pull ICT band, not a π→π* of the indolium alone and not a donor-localized excitation.

**Root-number caveat (why states were compared by character and f, as required):** with global hybrids the bright ICT state is **S2**, because a nearly-dark partner of the *same* 202→203 pair descends below it — B3LYP vac: S1 1.131 eV f 0.225, **S2 2.245 eV f 1.490**; B3LYP SMD: S1 1.053 eV f 0.212, **S2 2.054 eV f 1.340 (603.6 nm)**; TPSSh vac: S1 0.873 eV f 0.241, **S2 2.122 eV f 1.266 (584.4 nm)**; TPSSh SMD: **S1 1.797 eV f 0.428 (690.0 nm) and S2 2.131 eV f 1.158 (581.7 nm)**, both 202→203 (n = 1.000/0.998/1.007/1.000/0.868). The physical state is invariant; the label is not.

## 5. Relaxation relationships (absorption ⇄ emission)

Emission is obtained from the **relaxed S1 minimum** of the *same* ICT state (TDA root-1 optimization), never from the ground-state HOMO–LUMO gap:

- Adiabatic S1 state energy (TDA): −2325.752466 Eh vac, −2325.752377 Eh SMD. SCF at those geometries: −2325.810668 / −2325.810552 Eh; the vertical gaps at the minima equal the printed TD state energies (2.4175 eV vac final-cycle root 1 → consistent with the 2.301 eV emission when full TD correlation is restored).
- Vertical emission (full TD-DFT at relaxed S1 geometry): **2.3007 eV (538.9 nm, f 2.080) vacuum; 2.4547 eV (505.1 nm, f 2.135) SMD**; NTO weight 0.940/0.940 — same state.
- **Stokes shift = 0.414 eV (82.2 nm) vacuum, 0.464 eV (80.2 nm) SMD.** Experimental glycerol 582→710 nm = 2.13→1.75 eV, ΔE 0.42 eV: the computed relaxation energy matches the observed band separation in magnitude.
- Structural relaxation responsible (job_a33c5159…): indolium–vinyl twist −19.66/−21.61° → −11.08/−9.64° (planarization, extends the bridge conjugation); Cv1=Cv2 1.373/1.360 → 1.396/1.396 Å and qN=nb_v1 1.327/1.319 → 1.370/1.371 Å (bond equalization toward the symmetric cyanine limit); peripheral aryl–amine torsions loosen (max atom displacement 1.55 Å on a tolyl methyl-H; S0↔S1 RMSD 0.31–0.61 Å); **E configuration retained in all four states** (|nb_v1-Cv1-Cv2-nb_v2| 176.7–179.3°). Both amine nitrogens stay planar (Σ angles 360°), supporting ICT rather than amine-pyramidalized deactivation at this minimum.
- Environment decomposition (crossed single points): electronic solvation of absorption +0.112 eV (2.7148→2.8268 at fixed vac geometry); ground-geometry effect −0.040 eV (2.7148→2.6745); electronic solvation of emission +0.160 eV (2.2944→2.4547); difference of the two S1 minima in gas-phase terms only −0.006 eV. Sign explained by dipoles: μ(S0) = 14.707 D (vac min), 14.372 D (SMD min); at the relaxed S1 geometry μ(S0) = 14.546/14.844 D vs μ(S1) = 11.225/11.515 D. **The ICT excited state is less polar than the ground state**, so the polar continuum stabilizes S0 relatively more and widens both vertical gaps slightly.

## 6. Reading the observations against the models

- **Separated absorption and emission bands:** Franck–Condon: absorption probes the ICT gap at S0 geometry; emission at the relaxed (planarized, bond-equalized) S1 geometry. The computed 0.41–0.46 eV relaxation energy accounts quantitatively (in eV terms) for the experimental 582/710 nm pair separation, with the caveat that the experiment is in glycerol and the absolute model wavelengths are functional-blue-shifted.
- **Both specified models, same states:** comparing by character + f (not root): vacuum and SMD 1,2-ethanediol give the same single ICT absorber/emitter with f ≈ 2 and NTO ≈ 0.94; environment shifts are ≤ 0.2 eV. Within these equilibrium models a more polar environment **blue-shifts** (does not red-shift) the bands because Δμ = μ(S1)−μ(S0) < 0.
- **Glycerol/PBS and ethanol/PE 1:9 (experimental, different media):** the intensity increases are *not* reproducible by the static gaps computed here (the models predict only small spectral shifts, not intensity switching). The torsional coordinates identified (indolium–vinyl twist, aryl–amine rotations) are exactly the ones whose freezing in a viscous matrix suppresses nonradiative ICT/twisted-state decay — so the qualitative direction of the viscosity effect is consistent with the computed relaxation, but rates, twisted minima and aggregation were out of scope and were **not** computed; the environmental experimental response must not be read as equilibrium solvatochromism of WG-1's isolated-molecule states.
- Absolute wavelengths are blue-shifted in every model level (425–457 nm abs / 505–539 nm em vs 582/710 nm); the global hybrids place the bright ICT absorption nearer experiment (552–604 nm). State identification, f values, and *relative* shifts are the transferable results.

## 7. Honest record of non-completed attempts

- job_3931ec5d22c74a4ab315420f51cfecfd — Action `calculate_excited_states` pilot, **failed** `memory_limit_exceeded` at 12 288 MB; heavy TD-DFT was moved to native jobs with 53–61 GB budgets afterward.
- job_30bf9142212d4abea0f6908699028df1, job_a1f73d17e2d64cc2a2f557606d5d2bea — early Action excited-state prototypes, **canceled** (~4 min, walltime/policy redesign).
- job_84b47c6ea25443a6a6b45d80268b5f50, job_9f5fc41019834f479a4a50174dcbb20b — S1 TDA **frequency confirmations, canceled** by the agent after ~60–80 min at <2 % of the 648 displaced gradients, to free the 40-CPU budget for the queued environment-decomposition points. Consequence: S1 minima are certified by converged gradients (RMS 8.1e-5 / 9.7e-5 Eh/bohr, ORCA convergence flag) but without Hessian imaginary-mode counts.
- Several early xTB batch submissions returned `invalid_request` (missing `optimization_level`, then missing declared multiplicity under the strict electronic-state policy) before the accepted batch; those directories remain under `outputs/execution_jobs/`.
- Infrastructure-interruption policy honored: after transport interruptions all jobs were re-located via `list_execution_jobs`/saved receipts and the *original* job ids were monitored to completion; nothing was resubmitted solely to repair an index.

## 8. Resource use (actual)

Evaluator budget 48 cores / 204 800 MiB / 0 GPU. Concurrent reservations never exceeded 48 cores. Representative native jobs: S1 TDA optimizations 7.4 ks / 10.6 ks wall (20 cores, 53 GB, peak guest RSS 29–46 GB); TD-DFT single points 0.9–3.4 ks (20–24 cores, 53–61 GB, max RSS ≤ 32.6 GB); xTB batch and analysis programs negligible. Total: 24 completed managed calculation/analysis jobs + 1 six-item Action batch (+ 2 failed/canceled pilots above).

## 9. Files

- Decks: `code/orca/` (S0/S1 opts, absorptions, emissions, crossed single points, freq attempts).
- Analysis programs: `code/build_wg1_seed.py`, `code/wg1_structure_analysis.py`, `code/wg1_mo_fragments.py` (run as managed analysis jobs).
- Structures: `outputs/structures/` (xTB conf1–6, S0 vac/SMD, relaxed S1 vac/SMD + GBWs for exports).
- Result JSONs: `outputs/execution_jobs/job_a33c5159843b430d8f064a13b06d79f4/outputs/wg1_structure_analysis.json`, `outputs/execution_jobs/job_7d5c71ebbe3d4d1d8f76e15b7292d4ee/outputs/wg1_mo_fragment_analysis.json`.
- Every quantity above is traceable to the `stdout.log` / `job.out` files of the named jobs; the full machine-readable link graph is in `report/results.json`.
