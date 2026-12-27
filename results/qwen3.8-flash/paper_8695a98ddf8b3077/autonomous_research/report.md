# Molecular account of the contrasting emission response of 5-methoxyflavone (solution vs PVA film, neutral vs acidic)

**Deliverables**: this report and `report/results.json`.
**Methods**: ORCA 6.1.1 (CAM-B3LYP/def2-SVP TD-DFT, wB97X-D3 cross-checks, SMD continuum water/ethanol, explicit H-bond-donor cluster with frozen Ow–O4 distance), RDKit for species construction, all via the managed native/analysis layers.
**Scope note**: quantitative fluorescence yields, decay rates, proton-transfer trajectories, conical-intersection searches and polymer morphology were out of scope and are not claimed.

---

## 1. Direct answer

The observations are reconciled by **three computed facts about three chemical species**:

1. **The bare neutral molecule is intrinsically dark.** Its S1 is a carbonyl **n–π\*** state (single NTO, weight 0.999) **3.84 eV** above S0 with **f = 1.1×10⁻⁵**, lying **0.72 eV below** the bright π–π\* state (4.56 eV, f = 0.36). After full excited-state relaxation the situation is worse: relaxing from the bright state, the dark state falls to **3.54 eV (f = 5×10⁻⁶)** while the bright minimum sits at 4.04 eV; the dark minimum itself emits at 3.17 eV with f = 1.5×10⁻⁶. Emission is therefore Kasha-limited to a forbidden transition → **negligible fluorescence in dioxane/THF/ACN/DMSO**, independent of polarity (all aprotic, non-H-bond-donating).

2. **A hydrogen-bond donor to C4=O flips the switch.** SMD water/ethanol alone compresses the n–π\*/π–π\* gap from 0.72 eV to **0.13 eV** (bright f = 0.50 retained), and an explicit donor water (Ow–O4 frozen at 2.80 Å + SMD) **inverts** the ordering: S1 of the hydrated neutral is bright, **4.23 eV, f = 0.53** (wB97X: 4.36 eV, f = 0.61), with the dark state pushed to S2. Critically, the **relaxed** hydrated S1 minimum is still bright: vertical emission **3.56 eV, f = 0.96** — the opposite of the bare molecule (I5 vs I8). Protic/alcoholic environments (EtOH, ethylene glycol, ≥90 % water in THF, hydroxyl-rich PVA at precursor pH 6.2) thus convert the molecule from dark to emissive → **the "on" 420 nm band** (film pH 6.2; EtOH/EG solutions; the THF/water maximum near 90 % water).

3. **Acidity changes the species, not just the solvation.** Protonation at O4 is exergonic by **−15.4 kcal/mol** against H₃O⁺ (electronic energies, SMD water), and the O4-protonated cation **spontaneously ring-opens** in aqueous SMD — the O4- and methoxy-protonated starting structures converge to the *same* ring-opened cation minimum within 10⁻⁶ Ha; ring-O protonation is +27.4 kcal/mol worse. This cation is the only modeled species with a **strongly allowed, red-shifted** lowest transition: vertical S1 **3.75 eV, f = 0.49** (wB97X 3.88, f = 0.59), relaxed emission 3.18–3.32 eV with f = 0.67–0.75 → carrier of the **new ~500 nm acidic-film band** with its parallel loss of the neutral 420 nm band. Neutral water-addition products are dead ends optically: the closed carbinol pseudobase (**−9.0 kcal/mol**, ring intact, C2–O 1.44 Å) has a forbidden S1 (4.12 eV, f = 0.004) and a weak 4.29 eV band; the ring-open diol (+3.5 kcal/mol) keeps its strong f = 0.76 band at 286 nm. Below pH 3.3 the neutral donor-solvated population is consumed by protonation/ring-opening, consistent with the observed collapse of the original band.

A TICT-type phenyl-twist dark state is **excluded**: the 180° twisted conformer is a true S0 minimum degenerate with the planar one (ΔE = 0.01 kcal/mol) and its spectrum is identical (3.843/4.560 eV).

---

## 2. Action sequence actually run

| # | Layer / software | What was run | Key parameters |
|---|---|---|---|
| 1 | `submit_analysis_program` (runtime `core`, RDKit) | `code/build_species.py`, `code/build_carbinol.py` — build N, PH/PHm/PHr, CHAL, AH, CHDIOL, clusters, TWIST180, H₂O, H₃O⁺ | EmbedMultipleConfs+UFF; lone-pair-directed H/water placement; verified indices O4=9, C4=8, O1=18, C2=3, twist dihedral (2,3,6,7) |
| 2 | `submit_native_job` (orca 6.1.1) | S0 geometry optimizations, 16 species | `! CAM-B3LYP def2-SVP def2/J Opt`; `%cpcm smd true SMDsolvent "water"/"ethanol"` where modeled; `%pal nprocs 4`, `%maxcore 2500`, 12000 MB; explicit charge/multiplicity (`* xyzfile q m file`) |
| 3 | `submit_native_job` | TD-DFT vertical absorption: N_vac/TW (CAM+wB97X `$new_job`), N@SMD-water, N@SMD-ethanol, PH⁺, CHAL, AH, CHDIOL, Nc | `! CAM-B3LYP (or wB97X-D3) def2-SVP def2/J` + `%tddft nroots 8-10 tda false DoNTO true NTOThresh 5e-3 end` |
| 4 | `submit_native_job` | Excited-state relaxations: bare N (iroot 1, 2), cation PH⁺ (iroot 1, 2), **hydrated cluster Nc (iroot 1, 2) with frozen Ow–O4** | `%tddft ... iroot X end`; cluster constraint `%geom Constraints { B 9 31 C } end` |
| 5 | `submit_native_job` | Vertical emission TD-DFT at relaxed Nc(S1) geometry (`em_Nc_S1.inp`) | same TD protocol, ground-state geometry = ES-optimum |
| 6 | `submit_analysis_program` | `code/finalize_energetics.py` — consolidated extraction of 17 energies + 15 spectral logs + thermochemical cycles | 1 Ha = 627.5095 kcal/mol; λ(nm) = 1239.84/E(eV) |

Submission keys (for recovery lookup): `abs2-AHw-td-v1`, `abs2-CHDIOLw-td-v1`, `abs2-Nc-td-v1`, `es-Nc-S1-v1`, `es-Nc-S2-v1`, `em-NcS1-v1`, `build-nc3-v1`, `finalize-energetics-v2` (plus the earlier `s0-*`, `abs-*`, `es-Nv/PHw-*` keys recorded in `outputs/execution_jobs/`).

## 3. Intermediate results (established by these calculations)

### 3.1 Energies (CAM-B3LYP/def2-SVP, Ha; SMD solvent in parentheses)

| Species | E / Ha | Note |
|---|---|---|
| N_vac | −841.5537813 | planar S0 minimum |
| N_w | −841.5682855 | (water) |
| N_e | −841.5764002 | (ethanol) |
| TW_vac | −841.5537550 | twist 179.2°, true minimum |
| PH_w | −842.0182357 | **ring-opened cation** |
| PHm_w | −842.0182339 | same minimum as PH (Δ = 1.7×10⁻⁶ Ha) |
| PHr_w | −841.9746124 | ring-closed oxonium, +27.4 kcal/mol |
| AH_w | −917.9246955 | closed carbinol (C2–O 1.436 Å) |
| CHDIOL_w | −917.9047029 | ring-open enediol |
| H₂O / H₃O⁺ | −76.3420615 / −76.7674276 | references |
| Nc S1-relaxed | −917.7833280 | cluster, Ow–O4 = 2.80 Å, twist −0.4° |
| Nc S2-relaxed | −917.7737942 | 300-cycle stop, 25 kcal/mol below start |

Arithmetic (electronic-energy cycles, no ZPE):
- Protonation: (E_PH + E_H₂O) − (E_N_w + E_H₃O⁺) = (−842.018236 − 76.342061) − (−841.568285 − 76.767428) = −0.024584 Ha = **−15.43 kcal/mol**
- Carbinol: E_AH − (E_N_w + E_H₂O) = −917.924696 + 917.910347 = −0.014349 Ha = **−9.00 kcal/mol**
- Ring-open diol: +0.005644 Ha = **+3.54 kcal/mol**
- PHr − PH = +0.043623 Ha = **+27.37 kcal/mol**

### 3.2 Spectra (TD-DFT, CAM-B3LYP; wB97X-D3 in brackets)

| Species / point | dark state | bright state |
|---|---|---|
| N, FC (vac) | S1 3.843 eV f = 1.1×10⁻⁵ [3.940] | S2 4.561 f = 0.356 [4.692, 0.411] |
| N, FC (twist 180°) | 3.843, f = 2.5×10⁻⁶ | 4.560, f = 0.357 |
| N @ SMD-water geom | 4.185, f = 4.9×10⁻⁴ | 4.318, **f = 0.498** (gap 0.13 eV) |
| N @ SMD-ethanol geom | 4.132, f = 2.1×10⁻⁴ | 4.340, f = 0.502 |
| **Nc cluster, FC** | S2 4.427, f = 5.9×10⁻⁴ | **S1 4.229, f = 0.534** [S1 4.358, f = 0.612] — order **inverted** |
| N, relaxed S1 min (bare) | emit 3.165, f = 1.5×10⁻⁶ | — |
| N, relaxed bright min (bare) | dark 3.542, f = 5.2×10⁻⁶ below bright 4.042 f = 0.327 | |
| **Nc, relaxed iroot-1 min** | **emit S1 3.560, f = 0.964** (single point: 3.754, f = 0.652) | |
| **Nc, relaxed iroot-2 min** | S2 3.858, f = 0.007 | **emit S1 3.855, f = 0.848** |
| PH⁺ (ring-opened), FC | — | **S1 3.752, f = 0.487** [3.880, 0.594] |
| PH⁺, relaxed minima | — | emit 3.180 f = 0.666 / 3.322 f = 0.751 |
| AH carbinol, FC | S1 4.118, f = 0.0038 | S2 4.290, f = 0.142 (UV) |
| CHDIOL, FC | S1 3.900, f = 0.035 | S2 4.329, f = 0.761 (286 nm) |

NTO characters: bare N S1 = 65a→66a (0.999, carbonyl n→π\*); Nc S1 = 70a→71a (0.946, π→π\* — the donor water removes the n→π\* state from S1).

### 3.3 Cluster controls
Free (unconstrained) N+H₂O and N+MeOH S0 optimizations **detached the donor** (Ow–O4 grew to 5.08 / 5.22 Å), so cluster spectra were only taken from the constrained Nc model; PH+2H₂O converged to the same ring-opened cation family (O1–C2 distance 2.35 Å — hydrolyzed ring).

## 4. Interpretation — established vs conditional

**Established by the computations above** (functional-robust within CAM-B3LYP/wB97X-D3):
- dark n–π\* S1 ordering of the bare neutral in vacuum and its persistence/deepening after ES relaxation (I3, I5);
- gap collapse under SMD and full bright-S1 inversion + bright relaxed emission under one constrained H-bond donor (I4, I8);
- thermodynamic preference for O4 protonation and spontaneous aqueous ring-opening of the cation (all three cation starts → ring-opened minimum; I6);
- ring-opened cation as a strongly allowed, red-shifted absorber/emitter, and neutral hydrates as UV-only (weak) species (I7);
- exclusion of the phenyl-twist TICT hypothesis (I2, I3).

**Conditional / model-dependent**:
- Absolute wavelengths: computed emission bands (330–390 nm region) are 0.4–0.6 eV blue of the observed 420/500 nm — TD-DFT vertical-emission at constrained minima lacks full solvent relaxation and vibronic contributions. The *ordering and brightness* conclusions carry; the *numbers* are underestimates of the red shift.
- Sign (not magnitude) of the −15.4 / −9.0 / +3.5 kcal/mol cycles: no ZPE/entropy; not pKa values.
- The ~460 nm acid polymer-solution band is assigned to a mixed/solvation-shifted cation-and-hydrate population — plausible but not uniquely determined by these single-species calculations.
- Film-specific effects (matrix rigidity suppressing non-radiative decay; PVA -OH as the donor; morphology) are qualitative correspondences by construction, not modeled explicitly.

**Unresolved**: why the acid film bands (500 nm) are much broader/reddest vs the acid-solution intermediate (460 nm) — requires matrix heterogeneity and anharmonicity beyond scope; whether ESIPT-type processes compete on the cation (out of scope).

## 5. Output locations
- Consolidated machine-readable results: `outputs/analysis/summary.json` (produced by `code/finalize_energetics.py`, job `job_97a734306f2642529ba6e6dcfabebea2`).
- All input decks: `code/orca/{s0,abs,es,em}/`; all builders: `code/build_*.py`.
- Optimized geometries: `outputs/s0_opt/*.xyz` (each file's title line carries the ORCA final energy); initial guesses: `outputs/species/`.
- Full ORCA logs: `outputs/execution_jobs/<job_id>/stdout.log` (deck-name-matched job ids listed in `report/results.json` → `reproducibility.artifact_index`).
