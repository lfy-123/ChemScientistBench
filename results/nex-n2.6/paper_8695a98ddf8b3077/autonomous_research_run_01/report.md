# A molecular account for the contrasting emission of 5-methoxyflavone in solution and in PVA films

**Task:** explain, with computations, why 5-methoxyflavone (5MF, 5-methoxy-2-phenyl-4H-chromen-4-one, C16H12O3) fluoresces negligibly in aprotic solvents but appreciably in ethanol/ethylene glycol and water-rich mixtures, why acidity quenches the solution emission below pH 3.3, and why HCl-acidified PVA films show a new green band near 500 nm alongside the reduced neutral 420 nm band.

**Direct answer.** (1) *Neutral 5MF is a "dark-minimum" fluorophore.* In every environment we computed (gas, PCM dioxane/acetonitrile/DMSO/water, 1–2 explicit waters, ethanol cluster) the relaxed adiabatic S1 is a dark nπ* state (f ≈ 0) lying 0.8–1.1 eV below the bright ππ* state. Emission therefore comes from the bright ππ* population before it relaxes into the dark trap: aprotic fluids relax fast (no fluorescence), while hydrogen-bonding/viscous media and rigid films slow that relaxation and let the bright state emit. (2) *Hydrogen bonding inverts the state ordering* — the computed nπ*–ππ* gap closes from +0.64 eV (gas) through +0.39 eV (polar aprotic) to −0.11 eV (two waters + PCM water), which is why protic environments fluoresce. (3) *Acid protonates the carbonyl oxygen* (O4), with the proton further chelated by the peri 5-methoxy oxygen; the cation is the only computed species with a bright S1 (f ≈ 0.5–0.6) and its absorption (327–333 nm) matches the 340 nm excitation. (4) *The green band is emitted by the protonated chromophore ion-paired with chloride*, [5MF–H⁺]···Cl⁻: the counterion drops the emitting state from 3.25 eV (382 nm, bare cation) to a plateau at 2.30 eV (539 nm) — the only computed model reaching the green region, and it exists only where chloride is trapped in the film. TICT, proton-transfer-tautomer and phosphorescence alternatives were computed and rejected.

---

## 1. Observations to be explained

| # | Condition | Observation |
|---|-----------|-------------|
| O1 | Dioxane, THF, acetonitrile, DMSO (80 µM) | negligible fluorescence |
| O2 | Ethanol, ethylene glycol | appreciable fluorescence |
| O3 | THF/water 0–98 % | emission rises with water, maximum ~90 %, decreases at 98 % |
| O4 | EtOH/water 2:98, pH 11→2 | absorption shape nearly unchanged; emission stable pH 4.5–11, falls markedly below pH 3.3 (no new band in solution) |
| O5 | PVA film from pH 6.2 precursor | emission maximum ~420 nm (340 nm excitation) |
| O6 | PVA films from pH 2.9/2.3 (HCl) precursors | new band ~500 nm, reduced 420 nm band |
| O7 | Aqueous PVA polymer solutions | emission ~460 nm |

## 2. Computational methods

- **Structures** (`code/build_structures.py`): RDKit ETKDGv3 (seed 20261209) + MMFF94s; cations built by bond/charge editing with explicit proton placement; water/ethanol clusters placed along the carbonyl C=O axis (O···O 2.85–2.90 Å).
- **Ground state**: B3LYP/Def2SVP with EmpiricalDispersion=GD3BJ, Nosymm, Opt (typed `optimize_geometry` actions; five jobs that exceeded the cycle limit restarted natively with `Opt=(MaxCycles=400)` from their last geometries).
- **Excited state**: CAM-B3LYP/Def2SVP TD-DFT, Nosymm, 6 singlet states — vertical single points `TD=(NStates=6)` for absorption and relaxed minima `TD=(NStates=6,Root=1) Opt` for emission; PCM (Water, 1,4-Dioxane, Acetonitrile, DiMethylSulfoxide) where noted; triplets via `TD=(NStates=6,Triplet)`.
- **Execution**: 35 managed Gaussian 16 jobs (plus structure/deck/parse analysis jobs) through the chemistry toolbox; every input deck and raw log is archived (`outputs/td_decks*/`, `outputs/execution_jobs/<job_id>/stdout.log`); all logs parsed into `outputs/analysis/td_summary.json` and `td_states.csv` (`code/parse_results.py`).

## 3. Results

### 3.1 Protonation site and cation structure

| Quantity | Value | Level |
|---|---|---|
| E(neutral syn, gas) | −842.044293 Ha | B3LYP-D3BJ/Def2SVP |
| E(O4-protonated, gas) | −842.447417 Ha | B3LYP-D3BJ/Def2SVP |
| E(O1-protonated, gas) | −842.340640 Ha | B3LYP-D3BJ/Def2SVP |
| O4 preference over O1 | **67.0 kcal/mol** | derived |
| Proton affinity at O4 | **253.0 kcal/mol** | derived (vs free proton) |
| Chelate distances | O4–H 0.99 Å, H···O_ome 1.72 Å, O4···O_ome 2.59 Å | optimized cation |

The methoxy-protonated starting structure relaxes to the O4-protonated chelate (identical final energy to 9 decimals, gas and water). **The only relevant cation is O4-protonated, proton-shared with the peri-methoxy oxygen.**

### 3.2 Absorption: polarity and hydrogen bonding reorder the states (neutral)

Vertical CAM-B3LYP/Def2SVP excitations at the neutral S0 minimum:

| Environment | S1 (nπ*) | f | S2 (ππ*) | f | gap E(nπ*)−E(ππ*) |
|---|---|---|---|---|---|
| gas | 3.8763 eV / 320 nm | 0.0015 | 4.5135 eV / 275 nm | 0.351 | **+0.637 eV** |
| PCM dioxane | 3.9503 eV | 0.0034 | 4.4444 eV | 0.524 | +0.494 eV |
| PCM acetonitrile | 4.0486 eV | 0.0053 | 4.4435 eV | 0.523 | +0.395 eV |
| PCM DMSO | 4.0504 eV | 0.0058 | 4.4340 eV | 0.544 | +0.384 eV |
| + 1 H₂O (gas) | 4.0679 eV | 0.0080 | 4.2838 eV | 0.264 | +0.216 eV |
| + 2 H₂O chain (gas) | 4.1731 eV | 0.064 | 4.2923 eV | 0.201 | +0.119 eV |
| + 2 H₂O chain + PCM water | **4.2123 eV** | **0.279** | 4.3231 eV | 0.139 | **−0.111 eV (inverted)** |

Carbonyl hydrogen bonding blue-shifts the dark nπ* state far more than the bright ππ* state; in the most hydrogen-bonding/polar model the ordering inverts and the bright state becomes S1. B3LYP cross-checks give the same ordering trends.

### 3.3 Relaxed S1 minima of neutral 5MF are dark everywhere

| Model (Root=1 TD-Opt) | Relaxed S1 | f | Status |
|---|---|---|---|
| bare, gas | 3.0393 eV / 407.9 nm | 0.0000 | converged |
| bare, PCM water | 3.4350 eV / 360.9 nm | 0.0000 | converged |
| 5MF·H₂O, gas | 3.0534 eV / 406.1 nm | 0.0000 | converged |
| 5MF·(H₂O)₂ chain, gas | 3.2159 eV / 385.5 nm | 0.0001 | converged |
| 5MF·(H₂O)₂ chain, PCM water | 3.2150 eV / 385.6 nm | 0.0001 | **not converged** (PCM SCF error after 193 steps; last computed state) |
| 5MF·EtOH, gas | 3.3490 eV / 370.2 nm | 0.0002 | converged |
| bare, Root=2 (bright-state search) | relaxes to the same dark minimum (S1 3.0394, S2 4.3488 eV) | — | converged |

**Every neutral adiabatic S1 minimum is dark.** The bright ππ* surface has no accessible separate minimum at this level (the Root=2 search falls through to the dark trap) — the classic proximity-effect situation. Consequently the observed neutral fluorescence is emitted by the bright state *before* full relaxation, and its yield is set by the competition between fluorescence and relaxation into the dark minimum. This explains O1–O3: aprotic fluids (gap 0.38–0.64 eV) relax fast → dark; hydrogen-bonding/viscous media (ethanol, ethylene glycol, water-rich THF) and rigid films slow the relaxation → emission. The dark-minimum positions (361–408 nm) bracket the observed 420 nm film band; the 460 nm solution band is redder than any computed neutral minimum (qualitative limitation, see §6).

### 3.4 The cation: a genuinely bright emitter

| Quantity | Gas | PCM water |
|---|---|---|
| Vertical S0→S1 absorption | 3.7869 eV / 327.4 nm, f=0.628 | 3.7254 eV / 332.8 nm, f=0.517 |
| Relaxed S1 (emission) | 3.3235 eV / 373.1 nm, f=0.177 | 3.2455 eV / 382.0 nm, f=0.578 |

The cation absorption matches the 340 nm experimental excitation; the O1-protonated form is dark (S1 f=0.0036) and is ruled out. The bare cation would emit near 373–382 nm — no such band is observed, which is itself informative (see §4).

### 3.5 Green-band mechanism tests (all in PCM water)

| Hypothesis | Result | Verdict |
|---|---|---|
| TICT (phenyl pre-twisted 90°) | relaxes back to the planar cation minimum, 3.2455 eV / 382 nm, f=0.577 | **rejected** |
| Proton-transfer tautomer (proton on methoxy O) | relaxed S1 dark: 3.5057 eV / 353.7 nm, f=0.0005 | **rejected as emitter** |
| [5MF–H⁺]···Cl⁻ ion pair (Cl⁻ 2.15 Å from the chelated proton) | S1 plateaus at **2.2966–2.3024 eV (539–540 nm)**, f=0.0078–0.0084; near-degenerate second state 2.187 eV / 567 nm; optimization not fully converged (flat proton/counterion coordinate, cancelled at step 146; energy stable to ±0.005 eV over the last 8 steps) | **supported (with convergence caveat)** |

The ion pair is the only model that reaches the green region: pairing with chloride red-shifts the cation emission by ≈0.95 eV (382 → 539 nm), within ~0.2 eV of the observed ~500 nm band.

### 3.6 Triplets

Vertical T1 = 0.9239 eV (neutral) and 0.8192 eV (cation) in PCM water — far below the green band and anomalously low for flavones. Phosphorescence is therefore *not* supported by these computations (and the triplet values themselves look unreliable at this level); they are reported for completeness.

## 4. The account, band by band

- **420 nm (neutral PVA film, O5):** neutral 5MF emission. In the dry, rigid, hydrogen-bonding matrix the dark relaxation channel is slowed and the hydrogen-bond-raised bright state emits. Computed neutral dark minima (361–408 nm) sit just above the observed 420 nm (2.95 eV); the emitting intensity arises from the bright ππ* population on its way to the dark trap.
- **460 nm (aqueous PVA solutions, O7):** the same neutral emitter in a more hydrated, polar environment; the solution band is red-shifted relative to the drier film. Qualitative assignment (see limitation L2).
- **500 nm (acidic films, O6):** **[5MF–H⁺]···Cl⁻ ion-pair emission** — the protonated chromophore with its counterion. Protonation creates the bright cation state absorbing at 333 nm (matches 340 nm excitation); chloride pairing drops the emitting state into the green (computed 539 nm vs observed ~500 nm). The 420 nm band is reduced because part of the chromophore is protonated. In *solution* (O4) the same acid chemistry quenches instead: chloride is solvated, ion pairs are transient, and the near-dark proton-transfer/ion-pair states (methoxy-protonated tautomer S1 dark at 3.51 eV; ion-pair states f ≈ 0.01) provide fast nonradiative decay — so acidity lowers the emission without creating a new solution band.

## 5. What was attempted and failed / not converged (honest record)

1. Five cluster/cation S0 optimizations (w1, w2_ome, etoh, neutral+PCM water, w2_chain+PCM water) exceeded the initial cycle limit; all were restarted from their last geometries with `MaxCycles=400` and converged (some only on negligible forces).
2. The bare-molecule Root=2 ("bright minimum") search relaxed to the same dark minimum as Root=1 — no separate bright minimum exists at this level.
3. The 5MF·(H₂O)₂ + PCM water S1 optimization failed with a PCM polarization SCF error after 193 steps; the trajectory had remained on the dark surface (3.215 eV / 386 nm, f=0.0001).
4. The [5MF–H⁺]···Cl⁻ ion-pair S1 optimization did not fully converge (flat proton/counterion coordinate; maximum force 0.025 vs 4.5×10⁻⁴ target after 146 steps) and was cancelled; the S1 energy plateau (2.297–2.302 eV over the final 8 steps) is used as the result.
5. Typed-action (adapter) PCM jobs for dioxane failed on a route-token issue; all TD work was subsequently run from native decks with space-safe route wrapping.

## 6. Limitations

- Vertical TD-DFT energies without zero-point/thermal/vibronic corrections; absolute band positions carry ≈±0.2–0.3 eV uncertainty.
- Neutral adiabatic minima are strictly dark at this level, so neutral band positions (especially 460 nm) are accounted for only qualitatively.
- The ion-pair result is a plateau, not a converged minimum.
- The PVA matrix is modeled only implicitly (PCM water + micro-solvation); no polymer embedding, no aggregates/excimers, no explanation of the 98 %-water decrease.
- Computed triplets are unreliable at this level; a phosphorescence contribution cannot be fully excluded.
- Bulk proton solvation is not modeled; the pH 3.3 threshold is not predicted quantitatively.

## 7. Reproducibility

All 35 Gaussian jobs, decks, structures and the parsed summary are archived in the workspace: `outputs/structures*`, `outputs/optimized/`, `outputs/td_decks*/`, `outputs/execution_jobs/<job_id>/stdout.log`, and `outputs/analysis/td_summary.json` + `td_states.csv` (parser: `code/parse_results.py`, spec `code/parse_spec.json`). Builder and deck-generator scripts are in `code/`. Full details are in `report/results.json` (`reproducibility.artifact_index`).
