# BF3-catalyzed condensation of N-phenylbenzamidine with benzil: mechanism, route accessibility and connectivity selection

## Direct answer

N-phenylbenzamidine reacts with benzil in the presence of BF3·OEt2 by a **BF3-assisted imidazolone-forming condensation** whose productive sequence is:

1. **BF3 delivery and carbonyl activation.** BF3·OEt2 ↔ BF3 + OEt2 (computed BF3·OEt2 binding +0.91 kcal/mol, i.e. easily reversible at 115 °C). BF3 coordinates benzil: `benzil·BF3 + OEt2 + amidine` sits at only **+0.98 kcal/mol** on the assisted reference.
2. **Amidine N-attack.** An amidine nitrogen attacks the activated carbonyl. On the GFN2-xTB surface the unassisted attack scan rises **~50–70 kcal/mol**, while the BF3-assisted attack is essentially **barrierless** after complexation.
3. **Carbinolamide adducts.** Both inequivalent amidine nitrogens were tested: the **amine-N (N2) attack adduct I1_N2 is a true minimum (+17.23 kcal/mol)**; the **imine-N (N1) attack adduct I1_N1 is a first-order saddle (+12.18 kcal/mol, ν = −65 cm⁻¹)** and cannot accumulate. Both branches connect onward to the cyclic-diol framework.
4. **Ring closure (cis/trans).** Intramolecular second-N attack forms the five-membered cyclic diol. Certified saddles TS2_ring_cis/trans (ν = −1649.6/−1630.7 cm⁻¹) give local barriers **39.1/35.3 kcal/mol** above I1_N2 on the unassisted surface; the cis/trans diol minima are near-degenerate (**+11.61/+12.94 kcal/mol**). An alternative N-branch closure (TS2_ring_n1b, −987.9 cm⁻¹) lies at +41.58.
5. **BF3-assisted semipinacol rearrangement — the selectivity-determining step.** From the BF3-bound diols D_bf3_a/D_bf3_b (+14.54/+15.68 kcal/mol, the **highest common-reference region of the observed route**), coupled C–OH departure / phenyl migration / carbonyl reformation proceeds **without a barrier on the observed route** (saddle TS3_obs, ν = −151.4 cm⁻¹, lies **12.2 kcal/mol below** its precursor; local barrier ≤ 0), delivering `product + H2O·BF3 + OEt2` at **−9.47 kcal/mol**. The unassisted rearrangement, by contrast, has a **20.6 kcal/mol DFT barrier** (41.4 kcal/mol at xTB level) from diol_cis.
6. **Catalyst regeneration.** H2O·BF3 (+1.13 kcal/mol binding) and benzil·BF3 (+1.89 kcal/mol) are nearly isoenergetic, so BF3 can be handed back to a new benzil molecule; turnover is thermodynamically plausible (a full turnover cycle is not modelled).

**Connectivity preference.** The observed imidazolone connectivity is selected during step 5: the alternative C_b–O_b cleavage (BF3 on O_b, TS3_alt, ν = −188.0 cm⁻¹) carries an **8.1 kcal/mol local barrier** and sits **21.5 kcal/mol higher** on the common reference (+23.77 vs +2.32 kcal/mol), and the alternative endpoint is 1.8 kcal/mol less stable (−7.66 vs −9.47 kcal/mol; unassisted −7.88 vs −9.69). Cis/trans diol stereochemistry does *not* control connectivity — both channels converge to the same rearrangement outcome.

**Role of BF3.** BF3 is not just a carbonyl activator — its decisive role is to make the rearrangement barrierless (ΔΔG‡ ≈ 21–33 kcal/mol vs unassisted). Its binding free energies explain every control: **BF3·DMAP −18.74** (DMAP 7 mol% sequesters the catalyst → 30% yield), **BF3·BHT +9.92** (BHT does not bind competitively and does not inhibit → 62% ≈ 64% standard; no radical pathway), **BF3·H2O +1.13** (water only mildly antagonizes BF3 → molecular sieves give a modest 70%), **BF3·amidine −13.27** (catalyst resting state) vs **BF3·benzil +1.89** (substrate activation), and without BF3 the unassisted manifold stays at +41 to +56 kcal/mol in its highest region → **no reaction**.

## Methods and parameters

- **DFT:** ORCA 6.1.1, B3LYP-D3BJ/def2-SVP, RIJCOSX + def2/J, CPCM(SMD, toluene), charge 0 / multiplicity 1 declared on every deck, `%pal nprocs 8`, `%maxcore 3000`. Minima: `Opt Freq` (MaxIter 125). Transition states: `OptTS Freq`, `InHess XTB2`, `Recalc_Hess 10`, MaxIter 200. Single points: def2-TZVP.
- **Final energies:** G_final = E_elec,TZVP + (G_SVP − E_elec,SVP); every profile row is TZVP//SVP-consistent (SVP-only fallbacks are flagged and excluded).
- **Standard states:** 1 M correction ΔG(1 M) = ΔG(1 atm) + 1.89 × dn, dn = net moles lost relative to the reference. Unassisted reference: G(amidine_E) + G(benzil). Assisted reference: G(amidine_E) + G(benzil) + G(BF3·OEt2), with **separated OEt2 ledgered alongside every BF3-bound assembly**. All assemblies are neutral contact assemblies (charge 0); no separate ionic fragments were required.
- **Semiempirical:** GFN2-xTB (xtb 6.7.1) conformer screening and constrained relaxed scans (`$constrain`/`$scan`) for attack, ring closure and rearrangement coordinates; low-strain scan frames seeded the DFT TS searches.
- **Validation:** every claimed saddle has exactly one imaginary frequency whose displacement involves the bonds of the claimed step (`ts_modes.json`); an IRC was run from TS3_obs (forward branch converges toward product + H2O·BF3; backward branch stalled and was stopped).

## Intermediate results (common-reference Gibbs profile, kcal/mol)

| Species / row | Unassisted ref | Assisted ref |
|---|---|---|
| separated reactants (+ BF3·OEt2) | 0.00 | 0.00 |
| benzil·BF3 + OEt2 + amidine | — | +0.98 |
| amidine·BF3 + OEt2 + benzil (sequestered) | — | −14.17 |
| I1_N1 carbinolamide (saddle, −65 cm⁻¹) | +12.18 | — |
| I1_N2 carbinolamide (minimum) | +17.23 | — |
| TS ring closure cis (−1649.6 cm⁻¹) | +56.32 | — |
| TS ring closure trans (−1630.7 cm⁻¹) | +52.53 | — |
| TS ring closure N1-branch (−987.9 cm⁻¹) | +41.58 | — |
| diol_cis / diol_trans | +11.61 / +12.94 | — |
| diol·BF3 (O_a) / (O_b) + OEt2 | — | +14.54 / +15.68 |
| TS rearrangement unassisted (−669.9 cm⁻¹) | +32.17 | — |
| TS rearrangement observed (−151.4 cm⁻¹) | — | +2.32 |
| TS rearrangement alternative (−188.0 cm⁻¹) | — | +23.77 |
| product + H2O (+ H2O·BF3 + OEt2 assisted) | **−9.69** | **−9.47** |
| alt-connectivity product endpoint | −7.88 | −7.66 |

Local forward barriers G(TS) − G(preceding minimum): ring closure cis 39.08, trans 35.30; unassisted rearrangement 20.57; assisted rearrangement observed **−12.22** (no barrier), alternative **+8.10** kcal/mol.

BF3 binding free energies (1 atm): DMAP **−18.74**, amidine **−13.27**, benzil +1.89, OEt2 +0.91, H2O +1.13, BHT +9.92 kcal/mol.

## Stoichiometric arithmetic

Net organic reaction (atom-balanced, verified for every computed assembly):

```
C13H12N2 (N-phenylbenzamidine) + C14H10O2 (benzil) -> C27H20N2O (tetraphenyl imidazolone) + H2O
C: 13 + 14 = 27   H: 12 + 10 = 20 + 2   N: 2 = 2   O: 2 = 1 + 1
```

Assisted inventories additionally carry BF3 and OEt2 on both sides (e.g. `amidine + benzil + BF3·OEt2 -> imidazolone + H2O·BF3 + OEt2`), so every row is atom- and charge-balanced. Experimental scale: 0.3 mmol amidine + 0.3 mmol benzil, BF3·OEt2 5 mol% = 0.015 mmol, toluene, 115 °C, 10 h; at the observed 64% yield: 0.3 × 0.64 = 0.192 mmol × 388.47 g/mol ≈ **74.6 mg** product.

## Uncertainties and limitations

- DFT attack-step transition states (stepwise and concerted, ± BF3) could not be validly located — all searches collapsed to spurious stationary points and were cancelled; the attack step rests on xTB scans and located adduct minima.
- TS3_obs is a shallow post-cleavage saddle below its precursor; the backward IRC stalled, so the observed rearrangement is "barrierless-or-near-barrierless" rather than pinned to a precise barrier.
- Ring-closure TSs were located only on the unassisted surface.
- BF3·BHT retains a residual −29.8 cm⁻¹ mode (flat B–O coordinate); its binding energy is approximate. The first BF3·DMAP optimization dissociated (B–N 3.65 Å) and was rebuilt from a bonded B–N 1.65 Å guess (final B–N 1.613 Å, true minimum).
- Thermochemistry at 298.15 K vs 115 °C experiment; B3LYP-D3BJ carries several kcal/mol uncertainty on barriers/bindings of this size. Rankings, not absolute rates, are the output; no branch fractions or turnover predictions are made.

## Actual resource use

Wall-clock ≈ 30 h of the 96 h budget. 64 terminated ORCA native jobs (opt+freq, OptTS+freq, IRC, TZVP single points) plus ~15 programmable analysis/structure jobs, all through the managed toolbox (native + programmable layers only; no shell execution of science). Typical DFT allocation 8 cores / 32 GB per job (within the 48-core / 204800 MiB task budget); cumulative CPU time recorded across all job executions ≈ **744 core-hours**. All raw ORCA outputs are packaged in `code/orca_outputs.tar.gz`; parsed tables in `outputs/.../dft_analysis/`; the assembled profile in `outputs/.../profile/`.

## Artifacts

- `report/results.json` — structured submission (hypotheses, investigations, evidence, conclusions, limitations, reproducibility)
- `outputs/execution_jobs/job_900c9a4617da4901b1af4ee64266d8e2/outputs/profile/profile.json` / `profile.csv` — final balanced free-energy profile
- `outputs/execution_jobs/job_819f63e9344b4e8fa16ba2f920b37d9a/outputs/dft_analysis/energies.json` / `energies.csv` / `ts_modes.json` — parsed DFT table and TS mode analysis
- `code/orca_outputs.tar.gz` — raw ORCA stdout/Hessian files for all 64 terminated jobs (with manifest)
- `code/gen_orca_inputs.py`, `code/orca_manifest_wave*.json` — deck generation; `code/assemble_profile.py`, `code/analyze_dft.py`, `code/build_orca_tarball.py` — analysis pipeline
- `code/build_structures.py`, `code/build_ts_guesses*.py`, `code/build_additives.py`, `code/build_bf3_adducts_v2.py` — structure/TS-guess construction
- `outputs/xtb_geoms/` — xTB geometries and scan energies; `outputs/final_geoms/` — final optimized BF3 adduct geometries
