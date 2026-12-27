# Case 03 — Competition of P1/P2/P3 formation from siloxy cyclopropene S under MeOH/TMSCl in dichloromethane

Autonomous computational study (no private reference data used). All quantum-chemical
work was executed through the managed layers (`submit_native_job` / `submit_analysis_program`);
every number below is linked to a retained native input/output in `outputs/execution_jobs/`.

---

## 1. Direct answer

**Mechanism (computed, per connectivity).** All three isomers originate from one common
acid-mediated sequence:

1. **Protonation** of the siloxy ether S → O-protonated `[S–H]+`
   (proton donor generated in situ from TMSCl/MeOH; acid identity/activity unspecified).
2. **C5–O(silyl) cleavage** of `[S–H]+` → planar cyclopropenyl cation `C10H7F2+` + dimethyl(phenyl)silanol.
   Essentially barrierless: the relaxed-scan maximum lies only **+2.32 kcal/mol** (electronic) /
   **+0.26 kcal/mol** (Gibbs) above `[S–H]+`, the frequency analysis at that maximum shows **zero
   imaginary modes** (flat, non-saddle surface), and at the refined WB97M-V level the barrier vanishes
   (ΔG‡ ≤ 0). The cleavage itself is thermoneutral to slightly exergonic
   (−0.99 kcal/mol B3LYP Gibbs; −10.26 kcal/mol at the refined level).
3. **Methanol attack** at one of the three ring carbons → O-protonated oxonium ion:
   C5 → `[P2–H]+`, C9 → `[P1–H]+`, C16 → `[P3–H]+`. **Barrierless at all three sites** — every
   reliable point of the three relaxed scans (3.5 → 1.5 Å) lies below the separated cation + MeOH
   energy (deepest ion-pair minima −11.3 / −11.3 / −9.7 kcal/mol for C5/C16/C9).
4. **Deprotonation** → neutral methoxy-cyclopropene P1/P2/P3.

**Kinetic comparison (activation requirement per C–O connectivity).** Because no point on any
attack profile rises above the separated-reactant reference, the attack activation requirement is
**0 kcal/mol for every channel**. With the subtraction orders defined explicitly,

- **ΔΔG‡(P2/P3) = ΔG‡(to P2) − ΔG‡(to P3) = 0.0 − 0.0 = 0.0 kcal/mol**
- **ΔΔG‡(P2/P1) = ΔG‡(to P2) − ΔG‡(to P1) = 0.0 − 0.0 = 0.0 kcal/mol**

Methanol attack therefore offers **no kinetic discrimination** between P1, P2 and P3; the common
rate-determining event (cleavage) is also shared and nearly barrierless.

**Thermodynamic comparison of the neutral products** (comparable Gibbs energies, refined level
G_model = E(WB97M-V/def2-TZVP) + B3LYP thermal correction, 298.15 K, CPCM(CH2Cl2), 1 atm):

| comparison | definition | value (kcal/mol) |
|---|---|---|
| ΔG_iso(P2/P3) | G(P2) − G(P3) | **−3.50** (P2 more stable) |
| ΔG_iso(P1/P2) | G(P1) − G(P2) | **+6.50** (P1 less stable) |
| ΔG_iso(P1/P3) | G(P1) − G(P3) | **+3.00** (P1 less stable) |

Complete stability ordering (most → least stable): **P2 > P3 > P1** (B3LYP level agrees:
−2.49 / +8.18 / +5.69 kcal/mol).

**Do formation preference and stability agree?** Yes. The attack step cannot select between the
three connectivities (barrierless everywhere), while the oxonium intermediates and the neutral
products are both ranked P2 ≳ P3 ≫ P1 ([P2–H]+ and [P3–H]+ are 10.45 and 10.61 kcal/mol
endergonic from separated cation + MeOH at the refined level; [P1–H]+ is 16.98). The overall
functionalization S + MeOH → P_i + silanol is exergonic only for P2 (−1.53 kcal/mol) and endergonic
for P3 (+1.97) and P1 (+4.96) at the refined level. **The energies support redistribution toward P2
(with P3 close behind) at the expense of P1** — a thermodynamically controlled selectivity, not a
kinetically gated one. This statement concerns relative energies and barriers only: no rate
constants or time courses were computed (outside the requested scope).

---

## 2. Scope, conditions and proton inventory

- **Stage modeled:** methanol functionalization of the cyclopropenyl framework only
  (protonation → cleavage → MeOH attack → deprotonation). TMSCl trapping of the silanol
  by-product and chloride ion-pairing are outside this scope and were not computed.
- **Temperature:** 298.15 K throughout (thermochemistry from harmonic frequencies).
- **Solvent:** dichloromethane, CPCM continuum, at both levels.
- **Standard state:** 1 atm ideal gas (ORCA default). Association steps (cation + MeOH → oxonium)
  would be ≈1.9 kcal/mol more favorable per 1 M standard state; isomerization and
  functionalization energies (2 → 2 species) are standard-state independent.
- **Proton inventory:** the proton that generates `[S–H]+` and the proton returned on oxonium
  deprotonation are tracked formally (H+ reference). The chemical identity/activity of the acid is
  unspecified in the task and was not invented.
- **Charged vs neutral bookkeeping:** pathway energies (cleavage, attack) involve the charged
  states `[S–H]+`, cation, `[P_i–H]+`; the product-stability ranking uses only the three neutral
  products P1/P2/P3. The two sets are never mixed in a single comparison.

---

## 3. Action sequence (what was computed, in order)

| # | step | tool / software | provenance |
|---|---|---|---|
| 1 | 3D structure building for 12 species (mapped SMILES, supplied atom numbering preserved) | RDKit ETKDG+MMFF (`code/build_structures.py`) | job `53908d33849b…` (build-structures-v3) |
| 2 | conformer pools | CREST / GFN2-xTB, 10 species | submission keys `crest-*-v2` |
| 3 | ORCA input decks for 23 conformers | `code/make_orca_inputs.py` | job `5536396ca5d9…` |
| 4 | **B3LYP-D3(BJ)/def2-SVP CPCM(CH2Cl2) Opt+Freq** for all conformers of S, P1–P3, [S–H]+, cation, silanol, MeOH, TMSCl, [P1–H]+, [P2–H]+, [P3–H]+ | ORCA 6.1.1, 6 cores/8 GB each | 23 native jobs (see `models`/`evidence` in results.json) |
| 5 | cation+MeOH attack complexes (3 channels × 3 orientations) + xTB pre-optimization | `code/make_complexes.py` | job `1ab04bb7ed91…` |
| 6 | relaxed-scan decks (3 attack channels + C5–O cleavage) | `code/make_scan_inputs.py` | job `c5d5332dbf45…` |
| 7 | **4 relaxed scans** at B3LYP level | ORCA 6.1.1 | jobs `03034405b98c…` (C5), `4c6e2812ba45…` (C9), `285ee090ce56…` (C16), `bfa216d85178…` (cleavage) |
| 8 | **WB97M-V/def2-TZVP CPCM single points** on the best geometry of 12 species | ORCA 6.1.1 | 12 native jobs (keys `orca-sp-*`, `orca-oxsp-*`) |
| 9 | cleavage saddle refinement attempts: OptTS+Freq; fine scan; **freq at the scan maximum**; WB97M-V SP at the maximum | ORCA 6.1.1 | jobs `5c00fb873ec6…`, `570e136468b9…`, `67ca299e8631…`, `ec302a210ca1…` |
| 10 | C9 anomaly diagnostics: unconstrained relaxation of the spiked point; continuation scan 1.93→1.50 Å | ORCA 6.1.1 | jobs `d7a2175cd32f…`, `4a75dabc004a…` |
| 11 | scan-profile parsing + TS-guess generation | `code/analyze_scans.py` | job `0223bbb71b97…` |
| 12 | connectivity (chemical-assignment) validation of all optimized geometries | `code/validate_connectivity.py` | job `df87c813aa54…` |
| 13 | energetics assembly (all metrics) | `code/assemble_energies.py` | job `d8a46a5f741d…` (assemble-energies-v2) |
| 14 | results.json generation | `code/build_results_json.py` | job `f65eb0b9dec8…` |

---

## 4. Models and definition of every energy

| model id | level | use |
|---|---|---|
| `xtb_crest` | GFN2-xTB / CREST | conformer pools |
| `b3lyp_opt_freq` | B3LYP-D3(BJ)/def2-SVP, CPCM(CH2Cl2), TightSCF/TightOpt, Opt+Freq | geometries, thermal corrections, scan profiles |
| `wb97mv_sp` | WB97M-V/def2-TZVP, CPCM(CH2Cl2), TightSCF | refined electronic energies on B3LYP geometries |
| `gibbs_model` | G_model = E(WB97M-V) + [G(B3LYP) − E(B3LYP)] | **all reported Gibbs energies** |

- **E_B3LYP** – electronic energy at the opt+freq level (last `FINAL SINGLE POINT ENERGY`).
- **G_B3LYP** – B3LYP Gibbs energy at 298.15 K (`Final Gibbs free energy`), harmonic ZPE+H−TS included.
- **thermal correction** – G_B3LYP − E_B3LYP (per species, best conformer).
- **E_WB97MV** – WB97M-V/def2-TZVP single-point electronic energy on the B3LYP geometry.
- **G_model = E_WB97MV + (G_B3LYP − E_B3LYP)** — e.g. for S:
  G_model(S) = −1261.191991 + (−1259.597983 + 1259.861071) = **−1260.928903 Eh**.
- **Low-frequency treatment:** plain harmonic oscillator / rigid rotor as implemented in ORCA 6.1.1;
  **no frequency scaling and no quasi-harmonic correction** (stated as a limitation for the
  entropy-dominated association steps).
- **Barrier convention for the attack channels:** ΔG‡_attack = max(0, max over scan points of
  [E(point) − E(separated cation + MeOH)]) — a value of 0 means no point of the C–O formation path
  lies above the entrance channel (barrierless capture).
- Conversion: 1 Eh = 627.5095 kcal/mol.

Absolute species Gibbs energies (Eh) used in every difference below:

| species | G_B3LYP | G_model | imag |
|---|---|---|---|
| S | −1259.597983 | −1260.928903 | 0 |
| MeOH | −115.546707 | −115.692802 | 0 |
| P1 | −699.009573 | −699.900643 | 0 |
| P2 | −699.022606 | −699.910994 | 0 |
| P3 | −699.018641 | −699.905418 | 0 |
| silanol (PhMe2SiOH) | −676.121776 | −676.713153 | 0 |
| [S–H]+ | −1259.999312 | −1261.318319 | 0 |
| cyclopropenyl cation | −583.879121 | −584.621513 | 0 |
| [P1–H]+ | −699.406532 | −700.287262 | 0 |
| [P2–H]+ | −699.418628 | −700.297655 | 0 |
| [P3–H]+ | −699.418295 | −700.297412 | 0 |
| cleavage scan maximum (C5–O4 = 1.85 Å) | −1259.998892 | −1261.324707 | **0** |

All minima are converged (SCF + geometry) with **zero imaginary frequencies**; conformer selection
used the lowest-G_B3LYP conformer per species (2–3 CREST conformers each).

---

## 5. Mechanism energetics (stoichiometric expressions and arithmetic)

### 5.1 C5–O cleavage: `[S–H]+ → cation + silanol`

ΔG = [G(cation) + G(silanol)] − G([S–H]+)
= [(−584.621513) + (−676.713153)] − (−1261.318319) = −0.016347 Eh × 627.5095 = **−10.26 kcal/mol**
(B3LYP level: −0.99 kcal/mol — nearly thermoneutral).

Barrier (from the relaxed C5–O4 scan, maximum at 1.85 Å):
electronic +2.32 kcal/mol; Gibbs +0.26 kcal/mol (B3LYP); at the refined level the maximum lies
**below** `[S–H]+` (−4.01 kcal/mol), i.e. no barrier. Frequency analysis at the maximum: **0
imaginary modes** → the cleavage surface is flat and essentially barrierless; no isolated saddle
exists (see limitations).

### 5.2 Methanol attack: `cation + MeOH → [P_i–H]+` (per connectivity)

Relaxed scans of the ring-C···O(MeOH) distance (3.5 → 1.5 Å, B3LYP), reference = separated
cation + MeOH (E = −699.559050 Eh):

| channel | deepest ion-pair point | highest reliable point | oxonium endpoint |
|---|---|---|---|
| C5 → P2 | −11.27 kcal/mol (2.36 Å) | −6.62 kcal/mol (3.5 Å) | [P2–H]+ well (E = −699.575065 Eh) |
| C16 → P3 | −11.26 kcal/mol (2.93 Å) | −7.89 kcal/mol (3.5 Å) | [P3–H]+ well (E = −699.574915 Eh) |
| C9 → P1 | −9.74 kcal/mol (relaxed, 2.55 Å) | ≈ −2.3 kcal/mol (1.64–1.93 Å) | [P1–H]+ well (E = −699.562704 Eh) |

Every reliable point is below the separated-reactant energy → **ΔG‡ = 0 for all three channels**
(`m_barrier_attack_P1/P2/P3`). Two C9 scan points (2.214 / 2.071 Å, spike of +12.4 kcal/mol) are
constrained-scan artifacts: unconstrained relaxation of that geometry descends monotonically to the
ion-pair minimum (C9···O = 2.549 Å, −9.74 kcal/mol), and the continuation scan (1.93 → 1.50 Å)
shows the profile passing smoothly into the [P1–H]+ well. Those two points were excluded from the
barrier estimate.

Gibbs energies of the association step (endergonic at 1 atm because of translational-entropy loss):
B3LYP: P1 +12.11, P2 +4.52, P3 +4.73 kcal/mol; refined: P1 +16.98, P2 +10.45, P3 +10.61 kcal/mol.
Net oxonium-forming step `[S–H]+ + MeOH → [P_i–H]+ + silanol` (refined): P1 +6.72, P2 +0.20,
P3 +0.40 kcal/mol.

### 5.3 Neutral product isomerization (charged states excluded)

- ΔG_iso(P2/P3) = G(P2) − G(P3) = (−699.910994) − (−699.905418) = −0.005576 Eh × 627.5095 =
  **−3.50 kcal/mol**
- ΔG_iso(P1/P2) = G(P1) − G(P2) = (−699.900643) − (−699.910994) = +0.010351 Eh = **+6.50 kcal/mol**
- ΔG_iso(P1/P3) = G(P1) − G(P3) = (−699.900643) − (−699.905418) = +0.004775 Eh = **+3.00 kcal/mol**

(B3LYP check: −2.49 / +8.18 / +5.69 kcal/mol.)

### 5.4 Functionalization reactions: `S + MeOH → P_i + silanol`

ΔG_rxn(P_i) = [G(P_i) + G(silanol)] − [G(S) + G(MeOH)] (refined level):

- P2: [(−699.910994) + (−676.713153)] − [(−1260.928903) + (−115.692802)] = −0.002442 Eh =
  **−1.53 kcal/mol** (essentially thermoneutral → spontaneous once the silanol is trapped by TMSCl)
- P3: +0.003135 Eh = **+1.97 kcal/mol**
- P1: +0.007910 Eh = **+4.96 kcal/mol**

(B3LYP check: +0.19 / +2.68 / +8.37 kcal/mol — same ordering.)

---

## 6. Validation evidence (convergence, vibrational, chemical assignment)

- **Convergence:** every reported stationary point has normal ORCA termination, converged SCF
  (TightSCF) and converged geometry (TightOpt); frequencies computed for all minima — **0 imaginary
  modes** in every case (checked via `Total number of imaginary perturbations`).
- **Chemical assignment:** `code/validate_connectivity.py` builds the covalent adjacency of every
  optimized geometry. Confirmed: the three oxonium ions are genuinely **O-protonated**
  (O–H = 0.979–0.981 Å) with an intact three-membered ring and a real ring C–O bond —
  1.600 Å ([P3–H]+), 1.601 Å ([P2–H]+), 1.640 Å ([P1–H]+); the longest/weakest C–O belongs to the
  least stable isomer P1, consistent with the energetics. Products P1/P2/P3 have the intended
  methoxy-cyclopropene connectivity; the cation is the planar cyclopropenyl system.
- **Reaction-mode/connectivity evidence for the paths:** the attack scans connect the separated
  ion pair continuously to each oxonium well (endpoints match the independently optimized
  [P_i–H]+ minima); the cleavage scan connects [S–H]+ to the cation + silanol plateau, with the
  frequency analysis at its maximum showing zero imaginary modes (flat barrier region).
- **Failed/excluded calculations (transparency):** the OptTS search from the scan maximum slid to
  the product side (C5–O4 = 3.76 Å) and its frequency step error-terminated in Startup; a 0.05 Å
  fine scan did not converge (>120 cycles, flat surface). Neither is used for any reported number.
  `P1_Hplus_c1` (opt+freq) did not converge and was excluded.

---

## 7. Limitations and unresolved items

See `report/results.json → unresolved` (8 items), summarized: flat cleavage surface (barrier given
as an upper bound); C9 scan artifacts (excluded with relaxation evidence); single-conformer
[P1–H]+; unspecified acid (formal H+ inventory; TMSCl trapping not modeled); 1 atm standard state
for association steps; no rate constants/time courses; harmonic (non-quasi-harmonic) low-frequency
treatment.

---

## 8. Where to find everything

- **This report:** `report/report.md`; **structured results:** `report/results.json`
  (case_03; 4 models, 13 states, 23 metrics, 6 claims, 34 evidence entries, 8 unresolved).
- **Per-job native files:** `outputs/execution_jobs/<job_id>/` — each ORCA job retains its
  `.inp` (input deck), `stdout.log` (full output), optimized `<name>.xyz`, `.hess`, `.gbw`;
  scan jobs retain per-step `.NNN.xyz` and `.allxyz` trajectories.
- **Assembled numbers:** `outputs/execution_jobs/job_d8a46a5f741d…/outputs/final_energetics.json`;
  connectivity evidence: `outputs/execution_jobs/job_df87c813aa54…/outputs/connectivity_report.json`.
- **Analysis programs:** `code/build_structures.py`, `code/make_orca_inputs.py`,
  `code/make_complexes.py`, `code/make_scan_inputs.py`, `code/make_sp_inputs.py`,
  `code/make_oxsp_inputs.py`, `code/analyze_scans.py`, `code/make_c9_followup.py`,
  `code/make_ts_followup.py`, `code/make_ts_fine.py`, `code/make_ts_peak_sp.py`,
  `code/validate_connectivity.py`, `code/assemble_energies.py`, `code/build_results_json.py`.
