# α-Carbonyl TEMPO Alkoxyamines: Why Benzoate Substitution Diverges — Computational Reproduction Report

**Scope.** Seven α-carbonyl alkoxyamines (PI1 secondary ketone/propiophenone, PI2 methyl ester, PI3
methyl-Weinreb amide, PI4 butyl-Weinreb amide, PI5 aldehyde, PI6 acid, PI7 primary ketone) were modeled
in the neutral (0, singlet) and anodically generated radical-cation (+1, doublet) states at r2SCAN-3c,
with SMD(acetonitrile) corrections, harmonic thermochemistry, and Mulliken/Mayer descriptors. The goal
is to explain the contrasting benzoate-substitution outcomes (PI8–PI12 data as context) and their
relation to voltammetry. All numbers below come from managed jobs retained under
`outputs/execution_jobs/`, `outputs/action_batches/`, and `outputs/evidence/`.

---

## 1. Action sequence (managed, observable)

| Stage | Layer | What ran | Result |
|---|---|---|---|
| A | Analysis job (RDKit, runtime `core`) | 150 ETKDGv3/MMFF94 embeddings/molecule → RMSD<0.7 dedup, ≤8 kept | **47 neutral conformers** (PI1:5, PI2:8, PI3:8, PI4:8, PI5:8, PI6:4, PI7:6); job `job_c5d0d27b457443ea9dab9d3db98d4af9` |
| B | Action batch (`xtb`, GFN2-xTB tight) | screen all 47 | 47/47; `outputs/structures/screened_xtb` |
| C | Two Action batches (`optimize_geometry`, orca, **r2SCAN-3c**) | all 47 conformers × 2 states: (+1, doublet) `batch_e545da10…`, (0, singlet) `batch_7384cf37…` | **94/94 converged**; ⟨S²⟩ = 0.7548–0.7562 (ideal 0.750) for every RC; charge sums 1.0, spin sums 1.0 |
| D | Analysis job `stage_E_parse.py` (`job_d68e8d82…`) | parse job.out envelopes: energies, ⟨S²⟩, dipoles, Mulliken charges/spins, Mayer BOs, geometry (τ(N–O–Cα–C=O), d(N···O_carb)) | `outputs/descriptor_table.json` |
| E | Native ORCA jobs (`submit_native_job`) | 26 Freq (gas, TightSCF) + 26 EnGrad **SMD(MeCN)** decks on selected conformers (`outputs/freq_decks/`); first 20 Freq at 4 GB were killed by RI-J derivative memory and re-run at 12 GB with `%maxcore 2800` (`freq2-*` keys in `code/stage_f_submission_map.json`) | **all 52 converged; 0 imaginary modes for every selected conformer** (true minima) |
| F | Analysis job `stage_G_solvation.py` (`job_3a349170…`) | route-defined **G_i(soln) = E_i(SMD) + [G_i(gas,harm) − E_i(gas)]**, ΔG, Boltzmann populations at 298.15 K, closed vs distal families, solution AIEs | `outputs/solvation_table.json`, `outputs/solution_summary.json` |
| G | Analysis job `stage_H_digest.py` (`job_4ef208f2…`) | correlations, calibration, PI3/PI4 conformer tables, descriptor digest | `outputs/report_digest.json` |

## 2. Result 1 — Carbonyl-function dependence of benzoate capture, and the electrochemistry link

**Closed "five-membered organization" (N···O=C contact, d < 3.2 Å) in the radical cation is
function-selective** (full 47-conformer RC census):

| | PI1 ketone(2°) | PI2 ester | PI3 Weinreb(Me) | PI4 Weinreb(Bu) | PI5 aldehyde | PI6 acid | PI7 ketone(1°) |
|---|---|---|---|---|---|---|---|
| closed RC conformers sampled | 1/5 = **global min** | 0/8 | 1/8 = **global min** | 0/8 | 1/8 = global min | 1/4 = global min | 0/6 |
| τ(N–O–Cα–C=O) at RC min | **−36.1°** | −87.5° | **−63.4°** | −88.8° | −48.0° | −69.5° | −119.6° |
| d(N···O_carb) at min (Å) | **2.427** | 3.398 | **2.643** | 3.278 | 2.548 | 2.808 | 3.708 |
| RC closed population, SMD (298 K) | **0.72** | 0.00 | **0.59** | 0.00 | 0.10 | 0.95 | 0.00 |
| BO(Cα–O_aminoxyl) at min | 0.774 | 0.620 | 0.721 | 0.616 | 0.716 | 0.727 | 0.752 |
| q(C_carbonyl) (e) | +0.314 | +0.425 | +0.102 | +0.078 | +0.155 | +0.420 | +0.455 |
| AIE_gas (eV) | **6.691** | 7.006 | 6.757 | 6.740 | 7.050 | 6.972 | **7.064** |
| AIE_soln (eV) | 5.070 | 5.163 | 5.086 | 5.044 | 5.161 | 5.140 | 5.158 |
| measured | E₁/₂ 0.86 V rev.; 82% iso. | 0.90 rev.; 70% crude / 66% iso. | 0.87 largely rev.; 44% | Ep/2 0.86, **no** reverse peak, no product | Ep/2 1.0, rev. peak, none detected | Ep/2 1.1, rev. peak, none detected | 0.95 rev. (MeCN CV); 12% + 10% SM (DCM run) |

**Electrochemistry relation.** Solution-corrected AIE vs measured potential: Pearson r = 0.624 (n = 7,
mixing reversible E₁/₂ with irreversible Ep/₂); within the matched MeCN electrolysis set PI1–PI4,
**r = 0.978** (gas-phase r = 0.984). Linear calibration slope 1.13 V/eV, residuals −0.09…+0.14 V
(largest: PI6). The key qualitative point: **PI4 is computed as the easiest to oxidize (AIE_soln 5.044 eV)
yet shows irreversible voltammetry with no reverse peak and no product** — its radical cation forms
readily but decays fast, exactly what its purely distal, closed-organization-free ensemble implies. PI2,
the ester, is the reverse: distal-only ensemble too, but the highest carbonyl polarization
(q_C = +0.425) and an α-H-bearing carbinol partner keep the productive path open (70% crude). PI5/PI6
have the highest measured potentials and pronounced reverse peaks (RC long-lived but too oxidizing /
acid–base mismatched for capture). These are state-function correlations — no barrier or rate was
computed, and yields are not predicted by AIE.

## 3. Result 2 — Methyl (PI3) vs butyl (PI4) Weinreb

Per-conformer solution free energies (SMD, 298.15 K, RC state):

| PI3 | family | d(N···O) Å | τ | ΔG vs min (kcal) | spin(N) | BO(Cα–Oa) |
|---|---|---|---|---|---|---|
| n_PI3_07 | **closed** | 2.643 | −63.4° | 0.00 | 0.723 | 0.721 |
| n_PI3_06 | distal | 3.312 | −86.9° | +0.38 | 0.756 | 0.606 |
| n_PI3_01 | distal | 3.580 | −98.7° | +1.05 | 0.729 | 0.594 |

| PI4 | family | d(N···O) Å | τ | ΔG vs min |
|---|---|---|---|---|
| n_PI4_00 | distal | 3.278 | −88.8° | 0.00 |
| n_PI4_02 | distal | 4.351 | −104.7° | +0.99 |
| n_PI4_01 | distal | 3.848 | +132.4° | +2.26 |

- **Quantified conformational preference:** PI3's closed five-membered organization *is* the RC global
  minimum and carries 59% Boltzmann weight (all three sampled conformers within ~1 kcal/mol); the
  distal closed→open penalty in PI3 is only **0.38 kcal/mol**. PI4 has **zero** closed conformers in
  the full 8-conformer RC scan (nearest d(N···O) = 3.278 Å) — 100% distal population.
- **Butyl-chain geometry (HAT proximity, not barrier):** the closest butyl C–H to the spin-bearing N
  across all 8 PI4 RC conformers is **2.671 Å** (3.659 Å at the global minimum); to O_aminoxyl it is
  2.572–2.687 Å. No sampled PI4 conformer brings an aliphatic C–H to within bonding distance of N —
  the distal ensemble *spatially disfavours* six-/seven-membered HAT geometries.
- **Electronic contrast at the minima:** PI4 distal minima show the weakest α C–O bond in the series
  (BO 0.616), the strongest O–N bond (1.242), the highest residual spin on O_aminoxyl (0.156) and the
  most positive aminoxyl charge (0.207) while the Weinreb carbonyl carbon is the least electrophilic
  (q = +0.078). PI3's closed minimum instead localizes spin on N (0.723) with the carbinol C–O bond
  partially retained (0.721) and the intramolecular C=O···N⁺• contact (2.64 Å) available for
  stabilization.
- **Interpretation:** the tested finding (PI3 → 44% isolated product, largely reversible E₁/₂; PI4 → no
  product, irreversible Ep/₂ without reverse peak) maps onto the availability of a stabilized closed
  radical-cation conformer. The possible *subsequent fates* of the PI4 RC (e.g. side-chain HAT followed
  by fragmentation) are **not tested**: no HAT transition states were computed, and the >2.67 Å
  chain-H···N distances argue against facile chain HAT in the sampled ensemble; unproductive decay from
  the long-lived, unstabilized distal RC is the supported reading.

## 4. Result 3 — Primary (PI7) vs secondary (PI1) ketone

- PI1: RC ensemble 72% closed (min τ −36.1°, d 2.43 Å; distal only +0.55 kcal/mol); PI7: **0/6 closed**
  — the entire ensemble is distal (τ −98…−120° and +102…+177°, all d(N···O) ≥ 3.68 Å). Primary α-CH₂
  substitution removes the closed organization that stabilizes PI1's RC.
- Oxidation: PI7 is the hardest of the seven (AIE_gas 7.064 vs 6.691 eV; AIE_soln 5.158 vs 5.070 eV),
  consistent with its higher CV potential (0.95 vs 0.86 V) even though both CVs are reversible.
- Bonding: BO(Cα–Oa) 0.752 vs 0.774; PI7 has the lowest spin leak onto O_aminoxyl (0.043) and the
  highest carbonyl spin, i.e. spin stays closer to the aminoxyl N; closest H···N at the PI7 minimum is
  2.478 Å (from TEMPO-frame methyls).
- **Limitation retained:** the measured 12% yield + 10% SM (crude NMR, mesitylene standard) was obtained
  by bulk electrolysis in **DCM** with 1 equiv TMP at 6 F/mol and unspecified water — not the MeCN
  baseline (3 equiv acid, 2 equiv TMP, 3.0 mL MeCN, 50 µL H₂O, 13 F/mol). The comparison is descriptive:
  the computed MeCN-level electronic structure is directly comparable to PI7's MeCN CV, not to its DCM
  bulk outcome.

## 5. Validation and conventions

- Every RC structure: ⟨S²⟩ ∈ [0.7548, 0.7562], Σcharge = 1.0000, Σspin = 1.0000; neutrals 0/0.
  All 26 selected conformer states are harmonic **minima** (0 imaginary modes).
- Atom order preserved RDKit → xTB → ORCA (re-checked per parse). Envelope SCF energies used throughout.
- NBO not available (no gennbo) → Mulliken/Mayer only. Known Stage-A `Weinreb_N_Me` index bug never
  cited.
- AIE arithmetic: AIE = (E_RC − E_neutral) × 27.211386 eV, global-min pairing and matched-conformer
  pairing both retained in `outputs/descriptor_table.json` (e.g. matched: PI1 6.44–7.03, PI4 6.54–7.04 eV).
- Descriptors are equilibrium quantities: **not** barriers, rates, or yields.

## 6. Key output paths

- `outputs/descriptor_table.json` — 94 optimized conformers, all electronic/geometric descriptors, gas AIEs
- `outputs/solvation_table.json` / `outputs/solution_summary.json` — G_i(soln), populations, families, AIE_soln
- `outputs/report_digest.json` — correlations, calibration, PI3/PI4 conformer tables
- `outputs/freq_decks/`, `outputs/freq_manifest.json`, `code/stage_f_submission_map.json` — Stage E native inputs
- `outputs/evidence/orca_key_files.tar` (94 opt jobs), `outputs/evidence/stage_freq_smd.tar` (52 Freq/SMD jobs)
- `outputs/execution_jobs/<job_id>/` — full native stdout/inputs for every job listed in `report/results.json`
- `code/` — all analysis programs (stages A, D–G)
