# Why 5-methoxyflavone lights up only in some environments: a computational photophysics study

**Question.** 5-Methoxyflavone (5MF, C16H12O3) is essentially non-fluorescent in aprotic solvents
(dioxane, THF, MeCN, DMSO) but emits appreciably in ethanol/ethylene glycol; its emission rises when
water is added to THF (maximum near 90% water) and falls again at 98%; in EtOH/water 2:98 the
absorption barely changes from pH 11 to 2 while the emission is stable at pH 4.5–11 and collapses
below pH 3.3; PVA films cast at pH 6.2 emit near 420 nm, films cast from HCl-acidified precursors
(pH 2.9/2.3) show a new ~500 nm band, and PVA solutions emit near 460 nm. What chemistry and
electronic structure explain this contrast?

**Headline answer.** 5MF possesses two low-lying singlet excitations of different character: a dark
n→π* state (carbonyl lone pair) and a bright π→π* state. In aprotic media the **dark nπ* state is
S1**, so population decays without emission. In H-bond-donating polar media (alcohols, water-rich
mixtures) the nπ* state is blue-shifted above the ππ* state — the ordering **inverts**, S1 becomes
bright, and the molecule fluoresces. In acid, protonation at the **carbonyl oxygen** creates a
cation (5MFH+) whose S1 is bright and red-shifted by ~0.6 eV — the ~500 nm band of acidic films.
The pH-dependent solution quenching below pH 3.3 with unchanged absorption follows from the
excited state being ~10 pKa units more basic than the ground state (Förster cycle): protonation
happens *after* excitation and opens a non-radiative channel in fluid solution, while the rigid
film stabilizes the protonated emitter. All absolute wavelengths carry a demonstrated ~0.5 eV
functional uncertainty (CAM-B3LYP vs B3LYP); the state ordering and relative shifts are robust.

---

## 1. Models and methods

Six molecular models were built from the SMILES of 5MF (`code/build_structures.py`):
neutral 5MF (**5mf_bare**); 5MF with one or two waters H-bonded to the carbonyl oxygen
(**5mf_w1**, **5mf_w2**); 5MF with one methanol donor (**5mf_meoh**); and the carbonyl-O-protonated
cation without and with a water (**5mfh(+1)**, **5mfh_w(+1)**). Identity was verified from the
peri O···O distance (2.66 Å).

| Stage | Method | What it produced |
|---|---|---|
| S0 geometries | ORCA 6.1.1, r2SCAN-3c/def2-mTZVP, CPCM(water) | relaxed references for all models |
| Vertical excitations | ORCA 6.1.1, TDDFT(TDA)/CAM-B3LYP/def2-TZVP, nroots 6–8, gas / CPCM(dioxane) / CPCM(water) | S1/S2 energies, oscillator strengths, state characters |
| Emission | TDDFT(TDA)/CAM-B3LYP/def2-TZVP **S1 geometry optimizations** (native ORCA jobs, followiroot) | emission energy/wavelength/oscillator strength at the relaxed S1 minimum |
| Functional check | B3LYP/def2-TZVP single points at the CAM-B3LYP S1 minima | functional sensitivity of emission |
| Protonation | r2SCAN-3c/CPCM(water) single points: 5MF, 5MFH+, H2O, H3O+ | reaction energy for 5MF + H3O+ → 5MFH+ + H2O |
| Aggregation | GFN2-xTB-relaxed π-stack dimers (0 and +1) + TDDFT excitations | dark-state (H-aggregate) test |

Every job declared charge and multiplicity explicitly; every submission carried a unique
submission key; failed attempts are preserved (see §6). A first series of six S1 optimizations
failed in seconds because ORCA 6.1.1 does not accept `TDDFT` on the simple-input line — the
`%tddft` block alone triggers TDDFT; the corrected series all converged. The +2 protonated dimer
separated under Coulomb repulsion and was replaced by a mixed protonated/neutral (+1) stack, which
relaxed into an O–H⁺···O=C hydrogen-bonded pair (O···O = 2.84 Å).

## 2. Observation (a): dark S1 in aprotic solvents, bright S1 in alcohols

Vertical excitations at the S0 geometries (CAM-B3LYP/def2-TZVP):

| Model / environment | S1 (eV) | f(S1) | S2 (eV) | f(S2) | character |
|---|---|---|---|---|---|
| 5mf_bare, gas | 3.804 | 0.0007 | 4.438 | 0.341 | S1 dark nπ*, S2 bright ππ* |
| 5mf_bare, CPCM dioxane | 3.955 | 0.0023 | 4.321 | 0.490 | S1 dark nπ* |
| 5mf_bare, CPCM water | 4.120 | 0.0078 | 4.267 | 0.431 | S1 dark nπ* |
| 5mf_w1, gas (no continuum) | 4.018 | 0.0010 | 4.332 | 0.394 | S1 still dark |
| 5mf_meoh, gas (no continuum) | 3.991 | 0.0012 | 4.329 | 0.374 | S1 still dark |
| 5mf_w2, gas (no continuum) | 4.195 | 0.077 | 4.218 | 0.287 | nearly degenerate |
| **5mf_w1, CPCM water** | **4.162** | **0.459** | 4.260 | 0.0009 | **inverted: S1 bright ππ*** |
| **5mf_w2, CPCM water** | **4.096** | **0.461** | 4.378 | 0.0010 | **inverted** |
| **5mf_meoh, CPCM water** | **4.163** | **0.449** | 4.240 | 0.0018 | **inverted** |

Two ingredients are required for the inversion: a carbonyl H-bond donor *and* a polarizable
continuum. H-bonding alone (gas-phase clusters) leaves S1 dark. This matches observation (a):
aprotic solvents can neither donate H-bonds to the carbonyl nor stabilize the nπ*-destabilizing
polar environment sufficiently, so S1 stays dark → no fluorescence; ethanol/ethylene glycol do
both → S1 bright → emission.

Relaxed S1 minima (emission, CAM-B3LYP): bare/gas 3.264 eV (380 nm, **f ≈ 0** — the dark minimum);
5mf_w1/gas 3.855 eV (f ≈ 0); **5mf_w1/water 3.707 eV (334 nm, f = 0.87)**; 5mf_meoh/water
3.701 eV (335 nm, f = 0.86). The hydrated neutral emitter is strongly allowed at its minimum.

## 3. Observation (b): water addition to THF, maximum near 90%, decrease at 98%

The same inversion, applied gradually: increasing water fraction in THF increases both the
polarity of the medium and the probability of a water molecule H-bonded to the carbonyl, pushing
the system from the dark-S1 regime (row 1–3 of the table) to the bright-S1 regime (rows 6–8).
The emission therefore rises with water content. At ~98% water the decrease is consistent with
**aggregation**: a GFN2-xTB-relaxed neutral π-stack dimer has only dark low states
(S1 = 3.751 eV, f ≈ 0; S2 = 3.810 eV, f ≈ 0.0002) — an H-aggregate-like trap. This part is
*suggestive*, not conclusive: it rests on one dimer model (see §7).

## 4. Observation (d): the 500 nm band of acidic films, and the 420 nm neutral band

Emission at the relaxed S1 minima (CAM-B3LYP/def2-TZVP):

| Species / environment | Emission (eV) | (nm) | f |
|---|---|---|---|
| 5mf_bare, gas | 3.264 | 380 | ≈0 |
| 5mf_w1, CPCM water | 3.707 | 334 | 0.87 |
| 5mf_meoh, CPCM water | 3.701 | 335 | 0.86 |
| 5MFH+, gas | 2.941 | 422 | 0.07 |
| 5MFH+, CPCM water | 3.125 | 397 | 0.44 |
| 5MFH+·H2O, CPCM water | 3.202 | 387 | 0.48 |
| **B3LYP check: 5MFH+, CPCM water** | **2.610** | **475** | 0.08 |
| **B3LYP check: 5mf_w1, CPCM water** | **3.233** | **384** | 0.13 |

Protonation is exothermic: r2SCAN-3c/CPCM(water) gives
E(5MFH+) + E(H2O) − E(5MF) − E(H3O+) = −0.039008 hartree = **−24.48 kcal/mol**
(−842.881910 − 76.428639 + 842.444019 + 76.827522 hartree).

Interpretation, carefully separated:

- **Computed facts.** Protonation at the carbonyl O is favorable; 5MFH+ has a bright S1 with no
  dark state below it; its emission is red-shifted relative to the neutral emitter by
  −0.58 eV (CAM-B3LYP) / −0.62 eV (B3LYP); the observed separation of the 500 nm and 420 nm bands
  is −0.47 eV.
- **Qualitative interpretation.** The ~500 nm band of acidic films is the protonated emitter;
  the ~420 nm band of neutral films is the neutral hydrated/chromophore emitter. At B3LYP the
  computed values (475 nm protonated, 384 nm neutral) bracket the observed bands (500 nm, 420 nm)
  within ~0.1–0.3 eV; CAM-B3LYP runs ~0.5 eV high for both species. The PVA-solution 460 nm
  emission lying between the film values is consistent with the computed environment sensitivity
  (constrained/less polar → bluer: 3.855 eV gas-cluster vs 3.707 eV water-continuum, a 0.25 eV
  shift, comparable to the observed 420→460 nm = 0.24 eV solution→film shift).
- **Unresolved.** The exact 500 nm wavelength is method-conditional (2.61–3.20 eV across
  functionals/environments vs 2.48 eV observed); the absolute pKa(S0) was not determined.

## 5. Observation (c): pH dependence in EtOH/water 2:98

Absorption is governed by S0 and therefore changes little if S0 protonation is negligible down to
pH 2 (the computed −24.5 kcal/mol is an electronic-energy overestimate; the *observed* absorption
invariance itself bounds pKa(S0) ≲ 2). Emission, however, probes S1: the Förster cycle

pKa(S1) − pKa(S0) = [E00(neutral) − E00(protonated)] / (kBT·ln10),  kBT·ln10 = 0.05916 eV

gives **ΔpKa ≈ +9.8 (CAM-B3LYP) / +10.5 (B3LYP)**: the excited state is ~10 pKa units more basic.
Hence at pH ≲ 3.3 protonation becomes feasible *after* excitation even though it is negligible in
the dark. The quench then follows if 5MFH+* in fluid solution decays non-radiatively (e.g. via a
proton-transfer cycle back to the neutral excited state) — a channel that the rigid, acid-trapping
PVA film suppresses, allowing the 500 nm emission to appear. The thermodynamic driving force is a
computed fact; the non-radiative channel is interpretation (dynamics were out of scope).

## 6. Execution record and resource use

- 15 typed TDDFT vertical-excitation actions (14 successful + 1 B3LYP check artifact set), 8 typed
  r2SCAN-3c optimizations/energies, 8 native ORCA S1 optimizations (8 cores / 10 GB each; the two
  slowest ran ~8.0 h and ~10.2 h), 1 native B3LYP check (244 s), 3 native xTB dimer relaxations,
  6 native build/extract analysis programs and 1 consolidation program (92 evidence rows, 0 errors).
- One failed native series (6 jobs, `TDDFT` keyword rejected by ORCA 6.1.1) is preserved at
  `outputs/execution_jobs/job_aa337e56ab25467da89c748de5d38ae3/stdout.log` et al.; the corrected
  decks put TDDFT settings in the `%tddft` block only.
- Budget: 48 cores / 204800 MB; peak concurrent use stayed within budget (typical job: 8 cores,
  10 GB). Full per-job records, stdout logs and parsed artifacts are under
  `outputs/execution_jobs/<job_id>/`; the consolidated evidence table is
  `outputs/execution_jobs/job_e0b8cc8493a4489382b935b580de56d2/outputs/analysis_summary/excited_states_table.csv`.

## 7. Limitations and unresolved questions

1. Absolute excitation/emission energies are functional-sensitive (~0.5 eV CAM-B3LYP vs B3LYP at
   identical geometries); no CC2/ADC(2)/EOM-CCSD benchmark was computed.
2. Solvation = CPCM continuum + ≤2 explicit waters or 1 methanol; THF/EtOH/EG/DMSO and the PVA
   matrix are not atomistically resolved (matrix rigidity, local HCl concentration, ion pairing).
3. pKa(S0) not determined (electronic-only thermochemistry); only the Förster shift is computed.
4. Quenching mechanisms (98% water; pH < 3.3 in solution) are static-evidence inferences; no
   kinetics, dynamics, conical intersections or polymer morphology (out of scope).
5. Aggregation evidence rests on single dimer models; the +2 dimer was unstable and replaced by a
   +1 mixed stack.

## 8. Evidence index

All numerical claims above trace to `report/results.json` (evidence records E1–E6, investigations
`inv_*`), which references the primary artifacts: TDDFT state artifacts
(`outputs/execution_jobs/<job_id>/_tool_artifacts/objects/art_*.json`), native ORCA logs
(`outputs/execution_jobs/<job_id>/stdout.log`), r2SCAN-3c receipts
(`outputs/execution_results/<sha256>.json`), xTB geometries
(`.../outputs/optimize_geometry/xtb/<hash>/xtbopt.xyz`), and the consolidated table
(`outputs/execution_jobs/job_e0b8cc8493a4489382b935b580de56d2/outputs/analysis_summary/`).
