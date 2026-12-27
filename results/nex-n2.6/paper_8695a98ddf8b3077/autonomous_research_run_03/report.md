# Photophysics of 5-methoxyflavone: a molecular account of solvent-, water-content- and acidity-dependent emission

**System:** 5-methoxy-2-phenyl-4H-chromen-4-one (5-methoxyflavone, C16H12O3)
**Question:** What molecular account reconciles (a) negligible fluorescence in aprotic solvents, (b) strong emission in ethanol/ethylene glycol, (c) the water-content dependence in THF/water, (d) the pH-dependence in EtOH/water 2:98, and (e) the two emission bands (420 / 500 nm) of neutral vs acidified PVA films?

**Answer in one paragraph.** Neutral 5-methoxyflavone has a dark, carbonyl-centered n→π* lowest excited state (S1 = 3.84 eV, f = 0.0007 in the gas phase), so aprotic environments quench fluorescence. Protic, hydrogen-bonding environments selectively stabilize the bright π→π* state and — in sufficiently polar surroundings such as water — invert the ordering, making S1 bright (f = 0.44 in SMD water; relaxed emission 356 nm, f = 1.0). This is a *collective* solvation effect: one explicit water only blue-shifts the dark state, two waters narrow the dark/bright gap from 0.64 to 0.37 eV without inverting it, and an isolated 1:1 bright-state complex runs away to a dark, C=O-elongated state. Below pH ≈ 3, protonation at the C4 carbonyl (computed pKa of the conjugate acid = 2.58) produces a flavylium-type cation whose lowest state is bright in every environment and whose emission is red-shifted by 0.36–0.43 eV (380–406 nm computed vs 356 nm for the neutral), matching the appearance of the new ~500 nm band in acidified PVA films and the emission drop below pH 3.3. The PVA matrix acts as a protic-like environment for the neutral molecule (420 nm band) and, when acidified, hosts the cation (500 nm band).

All numbers below come from the parsed ORCA outputs in
`outputs/execution_jobs/job_d07c154e481b45669b243b774731e5aa/outputs/analysis/` (`orca_summary.json`, `summary_table.csv`).

---

## 1. Models and methods

| Layer | Setting |
|---|---|
| Structure building | RDKit ETKDGv3 (100 conformers) + MMFF94; graph-based atom identification; explicit water clusters at the C4=O / methoxy acceptor sites |
| Pre-optimization | GFN2-xTB |
| S0 geometries, frequencies | PBE0-D4/def2-mTZVP (opt), PBE0-D4/def2-TZVP (freq) |
| Excited states | TD-DFT CAM-B3LYP-D4/def2-TZVP, TDA off, TightSCF, nroots 8 (vertical, NTO) / 6 (relaxed); SMD(THF), SMD(ethanol), SMD(water) where stated |
| Electronic-state policy | Every job declares charge and multiplicity (neutral: 0/1; cations: 1/1) |
| Emission definition | Vertical S0←S_n energy from the **final** TD block of each relaxed-optimization output (λ = 1239.84/E) |
| pKa | Thermodynamic cycle: PBE0-D4/def2-TZVP gas Gibbs energies + SMD(water) single points, G_gas(H⁺) = −6.28, ΔG_hyd(H⁺) = −262.4 kcal/mol, 2.303RT = 1.3646 kcal/mol (298 K) |

Conformer screen (PBE0-D4): the planar conformer (OMe torsion 0.3°) is the global minimum; the ±120° methoxy rotamers lie +2.06/+2.07 kcal/mol higher; harmonic frequencies show **0 imaginary modes**. All excited-state work uses the planar neutral geometry. The methoxy-protonated cation input relaxes to the same C4-protonated structure as direct C4 protonation; the ring-O1-protonated isomer is +65.4 kcal/mol and is excluded.

## 2. Why aprotic solvents do not fluoresce (H1)

Vertical TD-DFT at the neutral S0 geometry:

| Environment | S1 (eV) | f(S1) | character | bright ππ* (eV, f) |
|---|---|---|---|---|
| gas | 3.840 | 0.0007 | dark nπ* | 4.476, 0.339 |
| SMD(THF) | 4.000 | 0.0022 | dark nπ* | (5.258, 0.52) |
| SMD(ethanol) | 4.238 | 0.071 | mixed | (5.251, 0.48) |
| SMD(water) | 4.253 | **0.436** | bright ππ* | — |

Relaxed minima (gas): the dark S1 emits at **383.1 nm with f = 1.9×10⁻⁵** — radiative decay is effectively forbidden (El-Sayed), so non-radiative decay wins → negligible fluorescence in dioxane, THF, MeCN, DMSO.

## 3. Why protic solvents and water-rich mixtures fluoresce (H2)

Polarity + H-bond donation stabilize the ππ* state more than the nπ* state. The ordering **inverts** in water (S1 bright, f = 0.436), with ethanol intermediate (f = 0.071) — matching the observed aprotic/aprotic vs protic emission contrast and the rise of emission with water content in THF/water.

Relaxed bright-state emission in SMD(water): **356.1 nm, f = 1.01** (Stokes shift 0.77 eV from the 291.5 nm vertical absorption). The bare bright state (S2) relaxed in the gas phase emits at 313.8 nm (near-UV) — so even the bright state of the *bare* molecule cannot produce the observed blue bands; the environment is essential.

**Explicit-water test (collective vs local solvation):**
- 1 water H-bonded to C4=O: S1 (dark) 3.892 eV (gas) / 4.130 eV (+SMD water), f ≤ 0.009 — no inversion.
- 2 waters: S1 3.988 eV (f = 0.0022), S2 4.357 eV (f = 0.130); gap 0.369 eV vs 0.636 eV bare — narrowed, still not inverted.
- Isolated 5mf+H2O bright-state relaxation: **did not converge** (102 cycles) and collapsed to a dark state at 0.706 eV with C4=O stretched to 1.343 Å — an isolated complex is not the emissive species; the full H-bond network (continuum) is what stabilizes the emissive state.

*Unresolved:* the observed maximum near 90% water and the drop at 98% water likely reflect aggregation/cluster effects outside these models.

## 4. Why acidic conditions create a new, redder band (H3)

- Protonation site: C4 carbonyl oxygen (O1-protonated +65.4 kcal/mol; OMe-protonated relaxes to C4).
- The cation's S1 is **bright in every environment** (vertical f = 0.58 gas, 0.49 SMD-water) — no dark-trap state.
- Relaxed cation emission: 380.4 nm (gas, f = 0.15) → 397.6 nm (SMD water, f = 0.65) → 406.3 nm (with explicit water).
- Thermodynamic cycle: **pKa(conjugate acid) = 2.58** (ΔG_prot = −3.52 kcal/mol; ΔG_solv: neutral −9.92, cation −42.83 kcal/mol).

The computed pKa matches the observed emission drop below pH ≈ 3.3 in EtOH/water 2:98: below this pH the carbonyl-protonated cation forms and, being brightly emissive but red-shifted, changes the spectrum. The computed cation-vs-neutral emission separation in water (3.482 → 3.118 eV = 0.36 eV; 0.43 eV with explicit water) agrees with the observed 420-vs-500 nm film separation (0.47 eV) to ~0.1 eV.

## 5. Films vs solutions (H4)

One account covers both: the PVA matrix is a polar, H-bonding environment that (like water/ethanol) stabilizes the bright ππ* state of the neutral molecule → the ~420 nm film band and ~460 nm solution emission; acidic precursors generate the C4-protonated cation, whose bright lowest state emits further to the red → the ~500 nm film band with concomitant loss of the 420 nm band.

## 6. Uncertainties and limitations

- Absolute emission energies are ~0.3–0.5 eV bluer than experiment (typical TD-CAM-B3LYP bias, no polymer matrix, no vibronics); **relative** orderings, oscillator strengths and cation-vs-neutral separations are the robust outputs.
- The polymer is represented only by continuum analogues; no explicit PVA segments, Cl⁻ counterions, ion exchange or morphology (out of scope).
- The isolated 1:1 bright-state complex optimization failed to converge (reported honestly; used only qualitatively).
- Quantum yields, decay rates, proton-transfer trajectories and CI searches were excluded by scope.
- The 90%/98% water-content asymmetry remains unexplained by these calculations.
- Cycle-based pKa uncertainty ~0.5–1 pH unit; only monoprotonated/neutral species considered.

## 7. Resource use

31 characterized quantum jobs (9 S0 optimizations, 10 vertical TD-DFT, 2 frequencies, 2 SMD single points, 7 relaxed excited-state optimizations) plus a dedicated 2-water S0 optimization and 1 confirmatory vertical job — ≈300 core-hours, ~18 h wall time on the 48-core / 204800 MB budget (largest single job: 16.2 h on 8 cores). All inputs, outputs and logs remain at their original `outputs/execution_jobs/<job_id>/` paths (see `reproducibility.artifact_index` in `report/results.json`).
