# 5-Methoxyflavone emission across solution and PVA film conditions — computational account

**Molecule:** 5-methoxy-2-phenyl-4H-chromen-4-one (5-methoxyflavone, C16H12O3), identity as supplied in
`data/inputs/system.json` and `data/inputs/identity_graphs.json`.
**Route:** `computational_route.md` (authorized primary plan), executed with ORCA 6.1.1 through the managed
native/analysis layers only.

---

## 1. Direct answer

The contrasting emission responses are reconciled by **two molecular species and one switching mechanism**:

1. **The bare neutral dye is a poor emitter.** Its lowest vertical singlet at the S0 minimum is an
   **nπ\* (dark) state** below the bright ππ\* state — S1 f = 3.7×10⁻⁵ vs S2 f = 0.13 (B3LYP/CPCM water);
   the ordering is unchanged with wB97X-D3 and in the gas phase. After excited-state relaxation the dark
   minimum emits only at f = 4×10⁻⁶ (2.841 eV, 436 nm) with a 45 % out-of-plane dipole fraction — the
   ππ\*→nπ\* funnel that quenches fluorescence in aprotic media (dioxane/THF/MeCN/DMSO).

2. **A hydrogen bond to the carbonyl oxygen, felt inside a polar medium, switches the neutral dye on.**
   With one explicit water H-bonded to O=C4 **plus** CPCM(Water), the neutral ordering **inverts**: S1 becomes
   the bright ππ\* state (f = 0.137) and the nπ\* state rises to S2 (f = 8×10⁻⁵). Neither ingredient alone does
   it — the gas-phase H-bonded dimer stays dark-first (S1 f = 3×10⁻⁵), and the bare molecule in the continuum
   stays dark-first. Relaxed emission from the hydrated bright minimum is **421.6 nm (f = 0.039)**; with two
   waters **431.4 nm**. This explains appreciable emission in ethanol/ethylene glycol, the strongly enhanced
   emission near 90 % water in THF/water mixtures (water-cluster H-bond networks on the dielectric background),
   and the **~420 nm band of PVA films cast at pH 6.2**.

3. **Acidity changes the species, not just the environment.** Protonation occurs **at the carbonyl oxygen**
   (flavylium-type cation): the protonation Gibbs energy is **−21.7 kcal/mol** vs the H₃O⁺/H₂O reference cycle,
   a methoxy-placed proton migrates to the carbonyl during optimization, and the ring-O-placed start transfers
   its proton to water and ends **23.6 kcal/mol higher**. The cation's lowest singlet is **bright ππ\* from the
   outset** (S1 f = 0.15–0.16, no dark pre-state) and its relaxed emission is **479.6 nm** (anhydrous) and
   **500.7 nm** (with an associated water) — a direct match to the **new ~500 nm band** in films cast from
   acidic precursor solutions and to the red-shifted ~460 nm polymer-solution emission. The observed emission
   collapse below pH ≈ 3.3 with an essentially unchanged absorption spectrum is the speciation consequence:
   the neutral absorbance dominates until the excited-state/population balance tips toward the cationic emitter.

No stable bare bright minimum was required by the route; the bare bright branch was nonetheless relaxed as
the supported comparison (emission 410.2 nm, f = 0.035), and a wB97X-D3 minimization cross-check confirms the
bare S1/S2 near-degeneracy and weak emission under either functional.

---

## 2. Models

Built once by a managed analysis program (RDKit ETKDG, seed 20261208, MMFF selection; identity atom order
preserved; waters placed along the in-plane carbonyl lone-pair directions, O···O = 2.85 Å):
`code/build_models.py` → `outputs/execution_jobs/job_d6af6fb045e24b228299d3af961098e7/outputs/models/*.xyz`
(+ `manifest.json` with atom indices).

| label | species | formula | charge/mult |
|---|---|---|---|
| bare | neutral | C16H12O3 | 0,1 |
| n1w / n2w | neutral + 1 / 2 carbonyl-H-bonded waters | C16H14O4 / C16H16O5 | 0,1 |
| cat0w | carbonyl-O-protonated | C16H13O3⁺ | +1,1 |
| c1w (= cm1w route) | carbonyl-O-protonated + water | C16H16O4⁺ | +1,1 |
| cm1w / cr1w | methoxy-O / ring-O protonated + water (site tests) | C16H16O4⁺ | +1,1 |
| water / h3o | references | H2O / H3O⁺ | 0,1 / +1,1 |

Every job stated charge and multiplicity explicitly (electronic-state policy).

## 3. Action sequence and methods

1. **S0 Opt+Freq** — `! B3LYP D3BJ def2-SVP Opt Freq CPCM(Water) PAL4`, decks `code/orca/*_gs.inp`.
   All converged; 0 imaginary modes except the discarded direct c1w_gs (−73 cm⁻¹) — the working cation
   geometry is the zero-mode cm1w_gs optimization.
2. **Vertical TD-DFT** at each S0 minimum — `! B3LYP D3BJ def2-SVP [CPCM(Water)] PAL6` +
   `%tddft nroots 6-8 tda false DoNTO true end`; wB97X-D3 and gas-phase variants for cross-checks.
3. **Protonated-site tests** — free S0 optimizations from three proton placements (§1.3 evidence).
4. **TD-DFT excited-state optimizations** — `! LibXC(B3LYP) D3BJ def2-SVP Opt CPCM(Water) PAL6` +
   `%tddft nroots 6 iroot R followiroot true tda false end`, decks `code/orca/es2/*.inp`.
   (Methodological note: native B3LYP TD-DFT gradients abort with exit 55 — unsupported B88 third
   derivative; the LibXC alias is numerically the same functional. This changed nothing scientifically.)
5. **Vertical emission** at each relaxed minimum (B3LYP/CPCM, `code/orca/es2/em_*.inp`), plus wB97X/B3LYP
   cross-checks at the wB97X-relaxed bare minimum.
6. **Consolidated managed analysis** — `code/analyze_final.py` (runtime core) re-parsed every retained
   log/geometry into `master_summary.json`, `states_table.csv`, `geometry_table.csv` in
   `outputs/execution_jobs/job_49a8efbf0991411f95bb0fb60c31f648/outputs/analysis/` (job key `analyze-final-v6`;
   five earlier submissions failed on parser bugs, logs retained).

## 4. Key computed results

### 4.1 Vertical excitations at S0 minima (eV / f)

| model | S1 | S2 | ordering |
|---|---|---|---|
| bare, B3LYP/CPCM(H₂O) | 3.574 / 3.7e-5 (nπ\*) | 3.712 / 0.130 (ππ\*) | dark first |
| bare, wB97X/CPCM(H₂O) | 4.108 / 3.3e-5 | 4.448 / 0.584 | dark first |
| bare, B3LYP gas | 3.257 / 1.2e-5 | 3.828 / 0.092 | dark first |
| n1w, B3LYP/CPCM(H₂O) | **3.643 / 0.137 (ππ\*)** | 3.751 / 8e-5 (nπ\*) | **bright, inverted** |
| n1w, B3LYP gas | 3.480 / 3.2e-5 | 3.757 / 0.101 | dark first |
| n1w, wB97X/CPCM | 4.276 / 6.5e-4 | 4.369 / 0.586 (gap 0.09 eV) | dark first, near-degenerate |
| n2w, B3LYP/CPCM | 3.572 / 0.146 | 3.925 / 5e-4 | bright |
| cat0w⁺, B3LYP/CPCM | 3.227 / 0.160 | 3.689 / 0.607 | bright first |
| cat0w⁺, wB97X/CPCM | 3.821 / 0.624 | — | bright first |
| c1w⁺(aq), B3LYP/CPCM | 3.178 / 0.150 | 3.737 / 0.609 | bright first |

### 4.2 Relaxed excited states and emission (vertical S0←S1 at ES minima)

| branch | E(S1) emission | λ | f | notes |
|---|---|---|---|---|
| bare dark (nπ\*) | 2.841 eV | 436.3 nm | 4e-6 | Dz²/|D|² = 0.45; C=O 1.232→1.306 Å |
| bare bright | 3.022 eV | 410.2 nm | 0.035 | root 2 followed onto root 1 |
| bare bright (wB97X min) | 3.945 eV (wB97X) / 3.276 eV (B3LYP) | 314.3 / 378.5 nm | 1.2e-4 / 2.4e-3 | bright state only 0.04–0.07 eV above |
| n1w bright | 2.941 eV | 421.6 nm | 0.039 | ES H-bond tightens 2.813→2.729 Å |
| n1w dark-root | 2.823 eV | 439.2 nm | 0.005 | unstable surface (IROOT hops, 6 λ warnings) |
| n2w bright | 2.874 eV | 431.4 nm | 0.042 | |
| cat0w⁺ bright | 2.585 eV | 479.6 nm | 0.041 | |
| c1w⁺ bright | 2.476 eV | 500.7 nm | 0.039 | proton stays on carbonyl O in S1 |

Adiabatic gaps: bare 3.36/3.25 eV, n1w 3.29 eV, n2w 3.22 eV, cations 2.82–2.89 eV; Stokes shifts 0.55–0.82 eV.

### 4.3 Thermodynamics (CPCM water, 298 K, 1 M)

- ΔG first hydration (neutral): **+1.25 kcal/mol**; second water: +2.31 cumulative — weakly bound,
  entropically penalized single-molecule picture; in water-rich mixtures the enthalpy/benefit is amplified
  by the continuum (interpretive note).
- ΔG protonation to carbonyl O vs H₃O⁺/H₂O: **−21.7 kcal/mol** (strongly favored at low pH).
- Protonation site: ring-O model **+23.6 kcal/mol** above carbonyl form (proton on water); methoxy model
  relaxes to the carbonyl form. Carbonyl O4 is the protonation site.

## 5. Mapping to the observations

| observation | molecular account | status |
|---|---|---|
| negligible fluorescence in dioxane/THF/MeCN/DMSO | dark nπ\* S1 of bare neutral, robust across functionals/media | **computed** |
| appreciable emission in EtOH/EG | carbonyl H-bond + polar medium → bright ππ\* S1; 422–431 nm emission | computed (EtOH/EG modeled as water donors) |
| THF/water maximum near 90 % water | maximal cooperative H-bond-network + polarity effect on the neutral dye | qualitative, from the two-factor inversion result |
| emission falls below pH ≈ 3.3; absorption ~unchanged | neutral↔cation speciation; cationic emitter takes over; minor species barely affects ground-state absorption | computed thermodynamics + interpretation |
| PVA films (pH 6.2): ~420 nm | hydrogen-bonded/hydrated neutral emission 421.6–431.4 nm (residual water/OH groups) | computed bands + matrix interpretation |
| acidic-precursor films: new ~500 nm band, reduced 420 nm | O4-protonated flavylium-type cation, emission 479.6–500.7 nm | **computed match** |
| corresponding polymer solutions ~460 nm | intermediate H-bonding/solvation of the same cation/neutral mixture | qualitative |
| restricted intramolecular motion in films | computed ES geometries keep the phenyl/methoxy moieties planar (twist 0.5–1.5°) | computed geometry; polymer link interpretation |

## 6. Failed / non-ideal calculations (retained)

- `orca-pilot-bare-es-v1` (exit 4): duplicate `%tddft`/keyword conflict — corrected decks succeeded.
- First ES-opt batch (7 jobs, exit 55): native B3LYP TD-DFT gradients unsupported (B88 3rd derivative) →
  LibXC(B3LYP) reruns, all converged.
- Emission batch v2 (6 jobs, exit 4): comment lines starting with `!` — fixed in v3.
- `c1w_gs`: converged with one imaginary mode (−73 cm⁻¹) → superseded by `cm1w_gs` (zero modes, same species).
- `n1w_d` ES optimization: IROOT switched 1→2→3 with six "lambda equations have not converged" warnings →
  its geometry is reported as an unstable dark-hypersurface artifact, not a validated minimum.
- `analyze-final-v1…v5`: parser bugs (tuple/regex group errors), each traceback retained under the job dirs;
  v6 produced the consolidated tables used here.

## 7. Uncertainties and unresolved questions

- Static electronic-structure picture: no rates/yields computed; a bright S1 with f ≈ 0.04 is *allowed*, not
  proof of high quantum yield (e.g. the ~460 nm solution-film difference and 90 %-water maximum remain
  semi-quantitative).
- The B3LYP-vs-wB97X discrepancy for the hydrated neutral ordering (0.09 eV gap) leaves the exact bright/dark
  balance of n1w functional-dependent; the bare-molecule conclusion and the cation conclusion are unaffected.
- Explicit hydration limited to 1–2 waters in a continuum; larger clusters, PT pathways, conical intersections,
  decay dynamics, and the PVA matrix itself were out of scope and are not treated.
- Proton-transfer/tautomer (e.g. excited-state proton transfer from the H-bonded complex) was not searched;
  the model keeps the proton on the carbonyl in S1 (verified geometrically).

## 8. Reproducibility

Software: ORCA 6.1.1; RDKit + managed "core" Python runtime (model build, consolidated analysis).
Resource envelope 48 cores / 204800 MiB: all jobs PAL4/PAL6 ≤ 8 GB, serial/low-concurrency; ~45 managed jobs
total (computations + analysis), each within budget. Inputs are all under `code/orca/**.inp` with staged xyz
paths recorded in each job directory; the complete artifact index, hypotheses→investigations→evidence→
conclusions graph and every numerical quantity with units/conditions/definitions is in `report/results.json`.
Atom ordering follows the identity manifest (heavy atoms 1–19 in identity order; appended water O at index 32,
exchangeable proton at index 32/31 depending on model — see `manifest.json` and `geometry_table.csv`).
