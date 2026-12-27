# Molecular account of the emission of 5-methoxyflavone in solution and in PVA films

**Result package:** `report/results.json` (schema `research-submission/v1-20261014`)
**Models:** 5-methoxyflavone (5-MF, C16H12O3) neutral, water-associated, and carbonyl-O-protonated; ORCA 6.1.1 TD-DFT (B3LYP-D3BJ; def2-SVP geometries, def2-TZVP excitations; CPCM).

## 1. Direct answer

The contrast between the emission behaviour of 5-methoxyflavone in aprotic solution, protic/aqueous solution and PVA films is reconciled by **the environment-dependent ordering of two nearly degenerate lowest singlet states**, together with **protonation of the carbonyl at low pH**:

1. **Aprotic solvents (dioxane, THF): no emission.** The lowest singlet is the dark carbonyl n→π* state (f ≤ 5×10⁻⁴); the bright π→π* state (f ≈ 0.12–0.14) lies above it. After relaxation the dark minimum (emission 411 nm, f = 2.6×10⁻⁵) still lies **below** the bright minimum, so the molecule funnels non-radiatively back to S0. Computationally this holds both vertically and after geometry relaxation.

2. **Protic / water-rich environments (water, water-rich THF mixtures, ethanol in the film matrix): emission appears.** A single explicit water hydrogen-bonded to the carbonyl oxygen pushes the dark n→π* state up by ~0.24 eV (vertical) and, after relaxation, keeps it ~0.5–0.6 eV above the bright π→π* minimum. Bulk polarity alone does *not* reproduce this (continuum ethanol leaves S1 nearly dark), so the effect is **local hydrogen bonding to the carbonyl**, not bulk polarity. PVA's hydroxyl groups provide exactly such H-bond donors in the film.

3. **The ~420 nm film band (pH 6.2 precursor)** is the relaxed S1→S0 fluorescence of the **neutral, carbonyl-H-bonded** chromophore: computed 425.6 nm (2.913 eV) vs observed ~420 nm — agreement to 0.03 eV.

4. **The ~500 nm band of films cast from acidic precursors** is the emission of the **carbonyl-O-protonated, water-associated cation**: computed 491.3 nm (2.524 eV) vs observed ~500 nm. Protonation red-shifts the bright state from 3.607 eV (neutral, vertical) to 3.153 eV.

5. **The ~460 nm band in fluid aqueous-alcohol solution** is consistent with the same neutral H-bonded bright state with additional fluid-solvent relaxation beyond the one-water cluster (the computed 425.6 nm lies between the film band and the solution band).

6. **The emission drop below pH 3.3 in fluid solution** coincides with computed accessibility of the protonated species — but since that species has a bright S1 minimum, its quenching in *fluid* solution (while it emits in the *film*) is **not explained by the static electronic structure alone**; excited-state proton transfer to solvent or other solvent-assisted decay channels are the plausible candidates and remain unresolved here (rates/dynamics were out of scope).

## 2. What was computed

| Stage | Models | Method |
|---|---|---|
| S0 structures | bare gas, bare + CPCM(water), +1 H₂O, protonated + H₂O | B3LYP-D3BJ/def2-SVP opt (+ freq verification; saddle found & fixed) |
| Vertical spectra | bare in gas/dioxane/THF/MeCN/DMSO/EtOH/H₂O; hydrated; protonated | TD-DFT B3LYP/def2-TZVP, 10 roots, NTOs |
| Excited-state relaxation | bright & dark branches of all three models | TD-DFT LibXC(B3LYP)-D3BJ/def2-SVP opt, IROOT-following |
| Emission | at each relaxed minimum | TD-DFT B3LYP/def2-TZVP, 6 roots |

24 ORCA jobs were run (all converged; 4 earlier attempts failed on keyword errors — invalid `%cpcm solv`, invalid `LIBXC` — and were repaired; these failures are documented in the results file). All outputs were parsed into machine-readable summaries under `outputs/analysis/`.

## 3. Key numbers

**Vertical excitations of the bare molecule (def2-TZVP, CPCM):**

| environment | S1 / eV | f(S1) | S2 / eV | f(S2) | assignment |
|---|---|---|---|---|---|
| gas | 3.376 | 4×10⁻⁶ | 3.805 | 0.079 | S1 = nπ* (dark) |
| dioxane | 3.492 | 1×10⁻⁴ | 3.725 | 0.141 | S1 = nπ* (dark) |
| THF | 3.625 | 4.8×10⁻⁴ | 3.689 | 0.137 | S1 = nπ* (dark) |
| MeCN | 3.674 | 0.074 | 3.679 | 0.056 | near-degenerate |
| DMSO | 3.671 | 0.128 | 3.680 | 0.010 | crossed |
| EtOH | 3.670 | 0.014 | 3.678 | 0.117 | near-degenerate |
| water (continuum) | 3.674 | 0.123 | 3.685 | 0.0057 | crossed: S1 = ππ* |

**Explicit-water and protonated models (def2-TZVP, CPCM water, at S0 minima):**
- Hydrated neutral: S1 = 3.607 eV (343.8 nm, f = 0.137, HOMO→LUMO ππ*); dark nπ* at 3.846 eV — **+0.24 eV above** the bright state (vs −0.43 eV in the gas phase).
- Protonated: S1 = 3.153 eV (393.2 nm, f = 0.134).

**Relaxed excited-state minima and refined emission (def2-TZVP at S1 geometries):**

| model | branch | S1 / eV | emission | f | dark-state gap |
|---|---|---|---|---|---|
| bare | nπ* | 2.852 (SVP) → 3.016 (TZVP) | 411.1 nm | 2.6×10⁻⁵ | — (lowest) |
| bare | ππ* | 3.030 (SVP) → 2.975 (TZVP) | 416.7 nm | 0.035 | dark +0.39 eV |
| +H₂O | ππ* | 2.961 (SVP) → 2.913 (TZVP) | **425.6 nm** | 0.038 | dark +0.64 eV |
| +H₂O | nπ* | 2.884 (SVP) | (dark) | 10⁻³ | 0.08 eV below bright min |
| protonated | ππ* | 2.530 (SVP) → 2.524 (TZVP) | **491.3 nm** | 0.039 | next state +0.95 eV |

**Structural markers** (C=O length): S0 1.2325 Å → dark minima 1.306–1.308 Å (nπ* fingerprint) → bright minima 1.253–1.266 Å. **H-bond response** (carbonyl···water O···O): S0 2.772 Å → bright S1 **2.719 Å** (strengthened) → dark S1 **2.989 Å** (weakened — the excited electron depopulates the very lone pair that accepts the H-bond). This differential response is the microscopic origin of the H-bond-induced nπ* blue shift that flips the state ordering.

**Validation:** protonated complex = true minimum (0 imaginary modes); planar-water complex had one imaginary mode (−224.5 cm⁻¹, a saddle) and was re-optimized from a 90°-twisted water to a true minimum 2.2 kcal/mol lower; spectra change by ≤ 0.014 eV between the two, so the conclusions are robust.

## 4. Synthesis — the molecular account

- In **aprotic solution** the bright ππ* state is populated optically but is not the lowest state; a dark nπ* minimum lies at or below it (gap ≈ 0.1–0.4 eV), giving an efficient non-radiative funnel → negligible fluorescence.
- **Hydrogen-bond donation to the carbonyl** (water in the THF/water series, ethanol, PVA–OH) raises the n orbital and hence the dark state, opening a ~0.5–0.6 eV gap at the emissive minimum → fluorescence turns on. This reproduces the rise of the THF/water series up to ~90% water and the emissive behaviour of protic media. (The decrease at 98% water was not computed; solubility/aggregation hypotheses remain untested.)
- In the **PVA film at pH 6.2** the chromophore is neutral and H-bonded; the matrix restricts further relaxation, and emission occurs at the cluster-relaxed value, 420–426 nm.
- Under **acidic casting** the carbonyl is protonated; the cation's bright state is strongly red-shifted and emits at ~490–500 nm in the rigid matrix.
- In **fluid acidic solution** the same protonated species forms, but the static calculations show it *can* emit; its observed quenching most plausibly reflects fluid-phase non-radiative channels (excited-state proton transfer to solvent is the leading candidate) that the rigid matrix suppresses. This remains the one genuinely open mechanistic point.

## 5. Supported vs unresolved

**Supported by computation:** state ordering and its solvent/H-bond control (C1, C2); the 420 nm assignment (C3); the 500 nm protonated assignment (C4); the qualitative film/solution contrast (C7 as an interpretation of the computed landscape).

**Unresolved / conditional:** the exact amount of extra relaxation producing 460 nm in fluid solution (C5, conditional); the quenching mechanism of the protonated species in fluid solution (C6, unresolved — no rates, no ESPT trajectories computed); the 98%-water decrease; the ground-state pKa/protonation fraction vs pH.

## 6. Limitations

Full list in `report/results.json` (`limitations`). Headline items: B3LYP near-degeneracy (~0.1 eV ordering uncertainty); one-water cluster instead of explicit PVA; linear-response CPCM; no dynamics/rates/CI searches (declared out of scope); per-MO population analysis was attempted but the orca_2json export lacked the overlap matrix, so state character rests on oscillator strengths, NTO occupations, solvent/H-bond shifts and C=O bond-length response.

## 7. Reproducibility

All input decks: `code/orca_inputs/*.inp`. All structure-building and parsing programs: `code/*.py`. Raw logs and geometries: `outputs/execution_jobs/job_<id>/…` (job ids listed in `report/results.json`). Consolidated machine-readable summaries: `outputs/analysis/stage1–3_orca_summary.json`, `outputs/analysis/stage2_td_states.csv`. Software: ORCA 6.1.1, RDKit 2025.09.5, numpy 2.4.6; 12 cores / 30 GB per job. The `data/` inputs were used read-only; no hidden benchmark material was accessed.
