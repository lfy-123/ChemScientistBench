# Catalyst-dependent cis/trans selectivity in the local hydride-reduction stage of D4/D5 hydrogenative cycloetherification

## Direct answer

Using GFN2-xTB calculations on the supplied oxocarbenium ions and triarylborohydrides:

1. **Catalyst molecular account.** B(C6F5)3 (A) has a computed gas-phase hydride affinity of **141.7 kcal/mol** and bis(pentafluorophenyl)(2,6-dichlorophenyl)borane (B) **127.5 kcal/mol** (isodesmic ΔG298 = **+14.71 kcal/mol** favoring A). The bis(tetrafluorophenyl) catalyst C is the weakest Lewis acid of the three by substitution. Product-complex binding follows the same order (A binds the reduced ether ~1.0–1.7 kcal/mol more strongly than B). In the supplied K4 performance screen this maps to **activity** (A 66% > B 48% > C 30% cyclic ether) but **anti-correlates with furan suppression** (A 31%, B 2%, C <1% furan): the strongest Lewis acid is the least chemoselective, while C is clean but barely activates the diketone. Affinity, activation and endpoint conversion are distinct quantities; the endpoint yields are 18 h NMR measurements, not rate constants.

2. **D4 cis enrichment (A and B).** The neutral products are computed nearly isoenergetic: ΔE(trans−cis) = **+0.464 kcal/mol** (electronic, cis lower) but ΔG298(trans−cis) = **−0.349 kcal/mol** (trans slightly favored). Product complexes with borane A or B differ by only **+0.263 (A)** and **−0.241 (B)** kcal/mol. Product thermodynamics therefore cannot explain the experimental 10:1 (A) and 20:1 (B) cis:trans ratios — **D4 selectivity is kinetically controlled by the hydride-delivery geometry**.

3. **A→B substitution effect on D4 discrimination.** The computed product-side contrast changes by only ~0.5 kcal/mol (and reverses sign for B), which is comparable to kT and not a robust reproduction of the 10:1→20:1 experimental change (≈0.4 kcal/mol at 353 K). The robust computed consequences of A→B substitution are the 14.7 kcal/mol drop in hydride affinity and weaker product binding. The extra experimental selectivity of B is attributed to a tighter, later hydride-transfer transition state enforced by its less acidic, more sterically encumbered borane — a transition-state effect we could not compute (see limitations).

4. **D4/D5 ring-size effect (A fixed).** The six-membered ring flips the thermodynamics: for D5, ΔG298(trans−cis) = **+1.807 kcal/mol** (cis favored ≈20:1 at 298 K, consistent with the experimental >20:1 lower bound) and the trans product complex is **+4.97 kcal/mol** above cis, whereas for D4 the corresponding values are −0.349 and +0.263 kcal/mol. The extra methylene of the tetrahydropyran ring relieves phenyl–phenyl steric strain in the cis-2,6-diphenyl arrangement; the trans-THP complex also binds borane A much more weakly (−10.90 vs −14.89 kcal/mol). For D5, both product stability and catalyst association favor cis.

**Formation vs product free energies.** Formation (reactant-complex → product-complex) exergonicities: D4+A −103.9 (cis) / −103.6 (trans); D4+B −57.3 / −57.5; D5+A −27.4 / −22.5 kcal/mol. These are reaction exergonicities of the association+transfer step, not activation barriers. The much smaller D5 values reflect a different association state (an O→B Lewis adduct, B–O 2.77 Å, was found for the D5 trans-seeded pair), so cross-ring comparison of this number is not meaningful; within D5 the cis complex is favored by 4.9 kcal/mol.

## Workflow, software, methods and parameters

| Stage | Tool | Settings |
|---|---|---|
| 3D embedding | RDKit 2025.03.6 (managed analysis runtime) | ETKDGv3, 16–64 conformers, MMFF/UFF minimization; graphs taken from the supplied SDF files |
| Optimizations | `optimize_geometry` Action, xtb 6.7.1 | GFN2-xTB, `tight` convergence (one `extreme` re-optimization for trans-THF), gas phase, charge/multiplicity declared (cations +1, borohydrides −1, neutral species 0; all singlets), 2 CPU cores, 4096 MB |
| Hessians | `calculate_hessian` Action, xtb 6.7.1 | GFN2, analytical Hessian, 4 cores, 8192 MB |
| Thermochemistry | xtb RRHO (via `calculate_hessian` stdout) | 298.15 K, 1 atm; GoodVibes 4.3.0 was tried for cross-checking but its parser rejects xtb g98 headers, so xtb's own RRHO values were used |
| TS searches | `locate_transition_state` Action, Sella 2.5.0 + xtb GFN2 | 6 two-face ion-pair guesses; internal coordinates, trust radius 0.1, max 400 steps — **all failed** (SCF non-convergence or drift) |
| Coordinate scans | `calculate_energy` Action, xtb GFN2 | 36 rigid C2–H scan points (1.2–2.2 Å, both faces) — **rejected** as a barrier estimate because rigid-fragment energies are dominated by arbitrary borohydride orientation |

Resource use: ~60 managed jobs total (optimizations, Hessians, single points, 6 failed TS searches), each 1–4 CPU cores within the 48-core/200-GB envelope; total compute roughly 2 h wall time.

## Key intermediate results

Electronic energies (Eh): D4 cation −45.542721649; D5 cation −48.706138050; BH_A⁻ −111.513157744; BH_B⁻ −98.495464357; borane A −110.676593531; B −97.681564356; C −89.265430956; cis-THF −46.472305861; trans-THF −46.471567028; cis-THP −49.640805925; trans-THP −49.639238519; H⁻ −0.610746695. Full table with H and G at 298.15 K: `outputs/thermo_summary.json`.

Ion-pair structural findings (`outputs/pair_analysis.json`): the "cis-face" seeds relaxed to separated ion pairs (C2···H 4.36 Å for D4+A), the "trans-face" D4+A seed collapsed barrierlessly to the hydride-transferred product complex (C2–H 1.13 Å), D4+B trans-seed transferred the hydride (C2–H 1.10 Å), and D5+A trans-seed formed an O→B adduct (B–O 2.77 Å) with the hydride still on boron. The hydride-transfer step is strongly exergonic on the GFN2 surface from these starting points.

## Stoichiometry and arithmetic

Hydride-transfer reaction (per product complex):
`[D4-oxocarbenium]+ + [Ar3B–H]⁻ → (cis/trans-THF)···Ar3B` (overall neutral).
Example (D4+A, cis): ΔE = E(complex) − E(cation) − E(BH_A⁻) = −157.172920563 − (−45.542721649) − (−111.513157744) = −0.117041 Eh = **−73.4 kcal/mol** relative to separated fragments; relative to the optimized separated ion-pair complex (−157.007382439) it is −0.165538 Eh = **−103.9 kcal/mol**. Hydride affinity: E(B) + E(H⁻) − E(BH⁻); for A: −110.676593531 + (−0.610746695) − (−111.513157744) = +0.225817 Eh = **141.7 kcal/mol** exergonic. Isodesmic A/B comparison: [E(BH_B⁻)+E(A)] − [E(BH_A⁻)+E(B)] = +0.022664 Eh = **+14.22 kcal/mol**. Product selectivity: ΔG298(trans−cis) = G(trans) − G(cis); for D5: −49.381029830 − (−49.383909594) = +0.002879764 Eh = **+1.807 kcal/mol** → cis:trans = exp(1.807/0.5925) ≈ **21:1**.

## Evidence trail

- Optimized geometries and job records: `outputs/execution_jobs/job_*/` (native xtb outputs, `xtbopt.xyz`, hessian `stdout.log`, `g98.out`, `vibspectrum`).
- Thermochemistry summary: `outputs/thermo_summary.json`; frequency files for GoodVibes: `outputs/gv/`.
- Product-complex analysis: `outputs/product_complex_analysis.json`; ion-pair analysis: `outputs/pair_analysis.json`; scan energies (rejected): `outputs/scan_energies.json`.
- Scripts: `code/build_pairs.py`, `code/build_products.py`, `code/analyze_pairs.py`.
- Working notes: `research/plan_and_state.md`, `research/decision_log.md`, `research/thermo_results.md`, `research/final_numbers.md`, `research/scan_status.md`.
- Failed TS searches retained: `outputs/execution_jobs/job_303f77dc84974364b753effb374dc478/`, `job_28d0256229924fb48759735e32d06d41/`, `job_27dbee944e374e89b57cf0d909cfc4cd/`, `job_75bea8951ca6498885a42e463b9dad28/`, `job_edbedab2595b48ffac78e143dcea3630/`, `job_7af98cf820b2496087230ab81b7a485b/`.

## Limitations and honesty statement

- **No transition states were localized.** All six Sella/xtb TS searches failed (xtb SCF non-convergence on distorted ion pairs with short F···C contacts, or drift to separated fragments/distorted geometries). The rigid-coordinate scans were discarded because they do not follow the minimum-energy path. Consequently **no formation barriers (ΔG‡) are reported**; the selectivity conclusions rest on product thermodynamics, product-complex thermodynamics, hydride affinity and the disclosed failure of the kinetic leg. Hypothesis H5 (TS localizable with Sella) is recorded as falsified in `report/results.json`.
- Gas-phase calculations; CPME/diisopropyl ether solvation and 100 bar H₂ are not modeled; ion-pair association energies in solution will differ.
- Single-conformer treatment per stereoisomer; ion pairs have 14–24 cm⁻¹ low-frequency modes, so association free energies carry a few kcal/mol of conformational/entropy uncertainty (standard-state choices for ion association are avoided by reporting bound-state differences only).
- trans-THF needed an `extreme`-level re-optimization to clear two ~2 cm⁻¹ imaginary phenyl-rotation modes found at `tight` convergence; the final hessian is clean (0 imaginary frequencies for all reported minima).
- Catalyst C has no supplied borohydride, so its hydride affinity could not be placed on the same isodesmic scale as A and B.
