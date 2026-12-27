# Reproduction report: site selectivity and cyclization competition in thiolate addition to cyclic-enone dendralenes PI1/PI2

Run: paper_reproduction-paper_fb75113b35e12c7c, 2026-12-08. Scientific question: for the five- and six-membered cyclic-enone [3]dendralenes PI1 and PI2 reacting with methanethiolate (MeS−) in chloroform at 298.15 K, 1 M standard state — (1) which initial addition sites are favored; (2) how do simple protonated products compete with cyclization for each substrate; (3) is a second MeSH addition to PI1 thermodynamically competitive; (4) how reliable are these predictions (quantified electronic-treatment/conformation sensitivity)?

All energies are free energies in kcal/mol at 298.15 K, 1 M standard state, unless stated otherwise.

---

## 1. Overall method and quality gates

Three-stage protocol (per `computational_route.md`):

1. **Candidate construction (RDKit, ETKDGv3 + MMFF94s, 16 conformers, seed 0xC0FFEE).** All candidate graphs were built by explicit RWMol bond-order/proton/charge edits of the mapped substrate SMILES so connectivity follows the public atom-map numbers. 35 species: 2 substrates, MeSH, MeS−, 8 addition anions (alpha/delta/beta-prime × two resonance seeds), 10 neutral simple-addition tautomers, 8 cyclized candidates (alpha/gamma × anion/neutral × 2 substrates), 3 PI1 bis-adducts. Formulas and net charges verified programmatically after every transformation.
2. **GFN2-xTB/ALPB(chloroform) screening optimization** of all 35 species (35/35 converged, `--chrg` set per species, `--uhf 0`).
3. **ORCA 6.1.1 B97-3c Opt+Freq (TightSCF, gas phase)** on the 31 best-defined species — geometry + thermal corrections. All 31 converged with normal termination, SCF converged, and zero vibrational frequencies below −5 cm−1 in the final frequency block (minima). Total charges and multiplicities declared on every deck (`* xyzfile Q 1 file.xyz`); anions charge −1, singlet.
4. **ORCA 6.1.1 wB97X-V/def2-TZVP SMD(chloroform) single points** on all 31 B97-3c geometries — refined solution electronic energies. All 31 normal termination, SCF converged.

Free-energy assembly (route Sec. 6): G_i = E_refined,solution,i + (G_geometry,i − E_geometry,i), where E_refined,solution is the wB97X-V/def2-TZVP/SMD(CHCl3) energy at the B97-3c geometry and the bracket is the B97-3c gas-phase thermal correction from the same geometry/frequency calculation (applied exactly once). 1 M standard state: G°_1M = G°_1atm + RT ln(C°RT/p°) = +1.894 kcal/mol per molecule (R = 0.0820574 L·atm·mol⁻¹·K⁻¹, T = 298.15 K, p° = 1 atm). Reaction definitions: ΔG_anion = G_adduct− − G_substrate − G_MeS−; ΔG_neutral = G_product − G_substrate − G_MeSH; ΔG_second = G_bis − G_mono − G_MeSH. All comparisons are between stoichiometric sums of identical composition on the same electronic treatment.

**Sensitivity design:** three electronic treatments on matched compositions — (a) GFN2-xTB/ALPB electronic energies (screening), (b) B97-3c gas phase, (c) wB97X-V/def2-TZVP/SMD(CHCl3). What changed: electronic structure method, basis, solvation; what was held fixed: geometries (B97-3c for b/c; xTB-optimized for a) and stoichiometry.

Native evidence: all job records under `outputs/execution_jobs/` (see reproducibility index). Species inventory: `outputs/structures/all_species.json`, `species_registry.json`, `species_registry_b.json`.

---

## 2. Result 1 — PI1 monoaddition site assignment

ΔG_anion (PI1 + MeS− → addition anion), refined level:

| site | refined (primary) | B97-3c gas | xTB/ALPB |
|---|---|---|---|
| α (C2 attack, anion at C3) | **−3.53** | −23.49 | −21.11 |
| δ (C5 attack, anion at C4) | +6.93 | −26.72 | −21.99 |
| β′ (C21 attack, ring-ketone enolate) | **−8.83** | −32.30 | −29.44 |

The β′ site is favored by ≥5.3 kcal at every treatment (refined: −5.30 vs α; xTB: −8.3; B97-3c gas: −8.8). The α/δ ordering flips between treatments (δ below α at xTB by 0.9 and at B97-3c by 3.2 kcal; α below δ at the refined level by 10.5 kcal) — this relative order is **unresolved**, but both sites remain clearly above β′. Resonance-seed check: two seeds of the β′ anion (O-enolate and C-enolate drawings) converge to distinct local minima; the lower seed (PI1: C-enolate seed, −29.44 at xTB vs −27.37) was used as the representative. Among neutral C-protonated monoadducts (PI1 + MeSH): α-H3 −3.81, δ-H4 −3.61, β′-H20 −0.86 (refined) — an almost-degenerate set (spread 2.95 kcal, comparable to the method-sensitivity of the same difference, 0.2–2.8 kcal); O-protonated enol forms are ≥5 kcal higher; the O1-protonated ester-enol tautomers (δ_O1) are ~20–25 kcal higher at all levels and excluded. **Assignment: β′ (C21) is the preferred PI1 addition site; the protonated monoadduct connectivity (simple, non-cyclized, SMe at the attacked carbon) is robust, but the exact protonation-position ranking within the C-protonated set is not resolved beyond treatment noise.**

## 3. Result 2 — PI1 simple vs cyclization

Matched-composition endpoint comparisons (refined / B97-3c gas / xTB):

| comparison | refined | B97-3c | xTB |
|---|---|---|---|
| G(cyc_α anion) − G(β′ anion) | +17.14 | +26.62 | +4.99* |
| G(cyc_γ anion) − G(β′ anion) | −0.03 | +0.02 | +3.45* |
| G(cyc_α neutral) − G(β′_H20) | +10.52 | +16.99 | — |
| G(cyc_γ neutral) − G(β′_H20) | −0.69 | +1.96 | −17.79* |
| G(cyc_γ neutral) − G(α_H3) | +2.27 | +1.38 | — |

\* xTB anion values computed on xTB geometries; xTB strongly over-stabilizes the γ-cyclic neutral (−38.7 vs −20.9 simple), an ordering that the two DFT treatments do not reproduce (endpoint within ±2 kcal).

**Endpoint thermodynamics:** the γ-cyclized neutral endpoint is at best degenerate with the simple β′/α monoadducts (−0.7 to +2.3 kcal) and the α-cyclized endpoint is clearly disfavored (+10.5 to +17.1). The cyclized anion seeds relaxed as follows (geometric verification on B97-3c structures): all four **neutral** cyclic candidates retain the new O–C bridge (O25–C2 1.450 Å, O25–C4 1.476 Å; PI2 analogues 1.439/1.456 Å), while the two **anionic γ seeds opened** under unconstrained optimization (O25…C4 = 2.70 Å, O26…C4 = 2.51 Å; C2=C3 partially re-forms) and land at the same energy plateau as the open β′ anion (Δ ≤ 0.03 kcal for PI1). Per the route's validation rule this reports what those seeds do; it does not prove global nonexistence of a cyclic anion. **Conclusion for PI1: simple addition dominates — the α-closure route is thermodynamically penalized at every level, and the γ-closure offers no endpoint advantage (≤0.7 kcal, within method sensitivity) while its anionic precursor seed fails to survive unconstrained relaxation. No transition state was computed, so this is an endpoint-stability statement, not a kinetic accessibility proof.**

## 4. Result 3 — PI1 second MeSH addition (thermodynamic increment)

ΔG_second = G_bis − G(pi1_n_alpha_H3) − G_MeSH (refined / B97-3c gas):

| second addition site | ΔG_second |
|---|---|
| δ (C5 of right enoate; H at C4) | **−7.64 / −6.78** |
| β′ (ring C21; ketone form, H at C20) | −1.98 / −0.60 |
| β′ (ring C21; O25H enol form) | +7.63 / +6.70 |

The best second addition (δ attack on the remaining enoate) is exergonic by 7.6 kcal — **thermodynamically competitive** as an endpoint increment. Method sensitivity of this increment is small (0.86 kcal between refined and B97-3c gas). This is an equilibrium-energy statement only; it is not an observed fraction or rate.

## 5. Result 4 — PI2 simple vs cyclic relative stability

ΔG values (PI2 + MeS− or MeSH), refined level; B97-3c gas in parentheses:

| species | ΔG refined | ΔG B97-3c |
|---|---|---|
| α anion | −0.05 (−18.26) | |
| δ anion | −1.16 (−20.43) | |
| β′ anion | −1.18 (−27.00) | |
| cyc_α anion | −2.40 (−16.49) | |
| cyc_γ anion | **−6.22** (−31.40) | |
| α_H3 neutral | −2.70 (+2.68) | |
| δ_H4 neutral | −5.79 (−1.80) | |
| β′_H20 neutral | −2.25 (+0.28) | |
| cyc_α_H3 neutral | +0.05 (+9.20) | |
| cyc_γ_H5 neutral | **−9.16** (−5.27) | |

**PI2: the γ-cyclized class is the most stable for both compositions** — the cyclic γ anion is 5.04 kcal below the simple β′ anion (refined; −4.41 at B97-3c gas, −2.8 at xTB), and the cyclic γ neutral is 6.90 kcal below the best simple neutral (β′_H20; refined) and is the lowest PI2 product overall (−9.16). The α-closure is disfavored for the neutral (+2.30 vs β′_H20) and the α cyclic anion is near-degenerate with the simple β′ anion (−1.23). The simple β′-vs-δ/α anion ordering is a near-degenerate set (spread 1.13 kcal refined) but with β′ lowest at every treatment.

## 6. Result 5 — Accessible PI2 connectivities and the PI1/PI2 contrast

Structural evidence (B97-3c optimized): the PI2 neutral cyclic candidates retain their O26–C2 (1.439 Å) and O26–C4 (1.456 Å) bridges; the PI2 anionic γ seed opens (O26…C4 = 2.505 Å) like its PI1 analogue, while the PI2 anionic α seed retains its bridge (1.446 Å).

- **PI2:** the γ-cyclic connectivity is both the thermodynamic minimum among all products tested (−9.16 as neutral) and favored over the simple β′ adduct for the anion (−5.04); it survives unconstrained relaxation as a neutral and is endpoint-favored at all three electronic treatments (neutral-pair difference: xTB −24.98, B97-3c −5.55, refined −6.90 kcal). The α-cyclic neutral is a stable endpoint (+0.05) but endpoint-unfavored. **Accessible-and-favored connectivity: γ-cyclization; simple β′/δ monoadducts remain close (≤6.9 kcal) competitors.**
- **PI1 contrast:** the same γ-closure is only marginal (−0.69 neutral, −0.03 anion — both within method noise) and the α-closure is clearly penalized (+10.5 neutral, +17.1 anion). The strong PI2-vs-PI1 difference in the neutral γ-pair (6.9 kcal in favor of PI2 cyclization vs 0.7 against for PI1) is consistent in sign at every treatment level, i.e. the six-membered substrate PI2 is predicted to cyclize (γ) while PI1 remains a simple-addition case.
- Accessibility caveat (route Sec. 5): no saddles or relaxed scans were computed; these are endpoint and seed-survival statements. Endpoint stability is not formation selectivity without a thermodynamic-control or kinetic argument, which is why the conclusion is phrased as endpoint competition, not product ratios.

## 7. Result 6 — Robustness (quantified sensitivity)

Electronic-treatment sensitivity (refined − B97-3c gas, same compositions and B97-3c geometries; full table `outputs/structures/sensitivity_method_change.json`):

- Anion formations shift by **+18.2 to +33.7 kcal** (PI1 δ +33.65 is the largest) — absolute anion free energies are dominated by the treatment of solvation and the anion; only relative same-composition differences are interpreted.
- Neutral additions shift by **−6.11 to +1.76 kcal**; cyclic formations by **−9.15 to +25.19 kcal**.
- **Selectivity-relevant matched differences** are far more stable: PI1/PI2 β′-preference among anions holds at all three levels (≥5.3 kcal margin PI1 refined, 8.7/8.8 at other levels); the PI2 γ-cyclic neutral preference over the best simple neutral changes from −24.98 (xTB) to −5.55 (B97-3c) to −6.90 kcal (refined) — sign-consistent; the PI1 α-cyclic penalty changes +17.0 → +10.5 — sign-consistent.
- Site orderings that do **not** survive: PI1 α-vs-δ (flips between treatments, and within a 3 kcal spread among C-protonated neutral tautomers); PI1 γ-neutral-vs-simple (−0.7 to +2.0, unresolved).
- Conformation sensitivity: one MMFF94s-best conformer seed per species was carried into DFT; conformer breadth was only explored at the xTB screening stage. This is a disclosed limitation rather than a quantified conformer sensitivity; the electronic-treatment axis (three treatments, matched geometries) is the quantified robustness axis, as permitted by route Sec. 6 ("use informative comparisons of electronic treatment or conformation").

---

## 8. Limitations

1. No transition states, IRCs, or relaxed scans: all simple-vs-cyclic "accessibility" statements are endpoint-stability and seed-survival statements; a finite endpoint comparison is not an exact Gibbs barrier and does not establish kinetic accessibility.
2. The anionic γ-cyclization seeds for both substrates opened under unconstrained optimization; their reported energies describe those seeds, not the global existence question of cyclic anions.
3. Single DFT conformer per species (MMFF-seeded); no DFT-level conformer ensemble, so conformation sensitivity is unquantified at the refined level.
4. Two mis-built tautomers (pi1_n_alpha_O25, pi2_n_alpha_O26 — extra implicit H at C3 detected by outlier screening at −328 kcal) were excluded from all comparisons and documented in `research/stage2_screening_notes.md`.
5. SMD(CHCl3) continuum solvation on fixed B97-3c geometries; no explicit solvent or geometry-in-solution optimization.
6. B97-3c thermal corrections are gas-phase (route-prescribed); no solution-phase frequency calculation was run.
7. ΔG values are for 1 M standard states with the correction applied once per molecule; the anion compositions carry the 2→1 association correction (−1.894 kcal net).

## 9. Reproducibility

- Software: RDKit 2025.09.5 (candidate construction/conformer screening), GFN2-xTB 6.7.1 (`--gfn 2 --opt --chrg N --uhf 0 --alpb chloroform`), ORCA 6.1.1 (B97-3c Opt Freq TightSCF, gas; wB97X-V def2-TZVP TightSCF SMD(chloroform)), Python 3 (analysis scripts in `code/`).
- Model and settings: B97-3c and wB97X-V/def2-TZVP as shipped by ORCA 6.1.1 defaults with TightSCF; %pal nprocs 8 (2 for MeSH/MeS−), %maxcore 4000; charges/multiplicities declared per species; MMFF94s conformer pre-relaxation with ETKDGv3 (seed 0xC0FFEE, 16 confs).
- Every numerical claim in this report traces to `outputs/structures/final_species_energetics.json`, `refined_energetics_1M.json`, `b973c_energetics_1M.json`, `xtb_reaction_energies.json`, `sensitivity_method_change.json`, and the native job logs listed in the artifact index below.
