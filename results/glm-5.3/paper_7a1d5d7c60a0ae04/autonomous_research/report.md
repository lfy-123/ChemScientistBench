# Catalyst-dependent cis/trans selectivity in hydrogenative reductive cycloetherification: a computational account of the local hydride-transfer stage

## Scope and question

Starting from the supplied cyclic oxocarbenium ions (D4: 5-membered, D5: 6-membered) and triarylborohydride donors (A = [HB(C6F5)3]-, B = [HB(C6F5)2(C6H3Cl2)]-, C = [HB(C6HF4)2(C6H3Cl2)]-), this report explains (i) the cis/trans formation selectivity of the cyclic ethers, (ii) its relation to independent product stability across ring sizes, (iii) the A -> B substitution change in stereochemical discrimination, and (iv) the borane performance ordering from the K4 screen, using the computed molecular evidence in `research/final_evidence.json`. All quantitative work is B97-3c DFT (ORCA 6.1.1); the reaction stage boundary is cation + borohydride -> cyclic ether + borane.

## Direct answers

**1. Catalyst performance (K4 screen: A 66% ether / 31% furan; B 48% / 2%; C 30% / <1%).**
The computed fluoride-ion affinities of the three boranes, `dE = E([Ar3B-F]-) - E(Ar3B) - E(F-)` at B97-3c, are:

- A (B(C6F5)3): **-106.16 kcal/mol**
- B (B(C6F5)2(C6H3Cl2)): **-96.01 kcal/mol**
- C (B(C6HF4)2(C6H3Cl2)): **-91.66 kcal/mol**

The ordering A > B > C tracks both the cyclic-ether yield and the aromatic-furan byproduct ordering. The 2,6-dichlorophenyl ring is less electron-withdrawing than C6F5 (A -> B, -10.15 kcal/mol) and the para-H tetrafluorophenyl ring is less withdrawing than C6F5 (B -> C, -4.35 kcal/mol), so each substitution reduces Lewis acidity and hydride-transfer activity. A's stronger acidity also promotes the dehydrating aromatization channel (furan formation) that B and C suppress. Fluoride affinity is used because isolated-anion B97-3c hydride affinities are SCF-pathological (the excess hydride localizes on a fluoroaryl ring); it is a clean, energy-additive charge-0 probe of the same acidity trend. Endpoint yields are not rate constants, so only orderings are claimed.

**2. D4 cis enrichment is kinetic, not thermodynamic.**
Competing-channel formation energies (constrained B97-3c relaxations of the charge-0 cation + borohydride pair with the forming C2-H distance frozen at 1.55 A; anti-face delivery -> cis product, syn-face delivery -> trans product) give the channel splittings `dE = E(syn channel) - E(anti channel)`:

- D4 + A: **+2.95 kcal/mol** -> predicted cis:trans = 67:1 at 353.15 K
- D4 + B: **+7.19 kcal/mol** -> predicted 2.8e4:1
- D4 + C: **+2.98 kcal/mol**
- D5 + A: **+8.56 kcal/mol** -> predicted 2.0e5:1

In contrast, the neutral product free-energy difference at 298.15 K is `dG = G(trans) - G(cis) = +0.06 kcal/mol` for 2,5-diphenyltetrahydrofuran (i.e. the trans isomer is marginally *more* stable, within noise; dE(opt) = -0.20 kcal/mol), which is the wrong sign and two orders of magnitude too small to explain a 10:1 cis:trans ratio. Selectivity is therefore set at hydride delivery: the bulky triarylborohydride approaches the oxocarbenium from the face opposite the C5-phenyl substituent, delivering the hydride anti to it and leaving the new C2-Ph cis to C5-Ph.

**3. A -> B substitution change in D4 stereochemical discrimination.**
Replacing one C6F5 of A by the 2,6-dichlorophenyl ring increases the discrimination by **+4.23 kcal/mol** (2.95 -> 7.19 kcal/mol). Experimentally cis:trans rises from 10:1 to 20:1, which needs only +0.44 kcal/mol; the computed increment has the right sign and is an overestimate in magnitude. The mechanism is steric: the ortho-chlorinated aryl of borohydride B collides with the substrate on the crowded syn face, while its Lewis acidity drops by ~10 kcal/mol, explaining the simultaneous yield loss (31% vs 94%).

**4. Ring-size effect with A fixed (D4 vs D5).**
Moving from the 5-membered (furan) to the 6-membered (pyran) ring increases the channel splitting by **+5.61 kcal/mol** (2.95 -> 8.56 kcal/mol), consistent with the experimental jump from 10:1 to >20:1 (a lower bound). For the pyran products the cis isomer is also the slightly *more* stable one (`dG(trans) - dG(cis) = -0.35 kcal/mol` at 298 K, opposite sign to furan), so in D5 weak product stability reinforces the kinetic preference; in D4 the two act against each other and the kinetic term (2.95 kcal/mol) overwhelms the thermodynamic one (-0.20 kcal/mol). In both systems the formation preference (2.95-8.56 kcal/mol) is an order of magnitude larger than the product free-energy difference (<= 0.35 kcal/mol), so formation selectivity dominates everywhere.

## Method summary

- **Structure generation** (managed jobs `job_d118a74b4f5b4d93a4b341e670277b01`, `job_a2d1280cb6aa43548dd33fc86a6f6ad8`): mapped SMILES -> RDKit AddHs -> ETKDGv3 embedding -> MMFF/UFF relaxation for all minima and products; 24 TS guesses (2 faces x 3 rolls x 4 systems) refined geometrically (C2-H 1.55 A, B-H 1.30 A, 5-degree roll scan maximizing the minimum heavy-atom interfragment contact). A Rodrigues-formula bug that mis-rotated some trans-face borohydrides was found and fixed.
- **Electronic structure**: ORCA 6.1.1, B97-3c (B97-G/def2-mTZVP with D3(BJ)+ATM), %pal nprocs 4, %maxcore 3000. Single points (`B97-3c SP`) for cations (+1), borohydrides/adducts (-1), boranes, products, F- and combined pairs (0); full optimizations (`B97-3c Opt`) for boranes and the four products; analytic frequencies (`B97-3c Freq`, 298.15 K) confirming all four products are minima (0 imaginary modes); constrained optimizations (`%geom Constraints` freezing C2-H at 1.55 A) for the eight hydride-delivery channels.
- **Face convention**: normal of the C2 trigonal plane pointing toward the C5-phenyl = syn face; anti-face hydride delivery -> cis product, syn-face -> trans product; verified by geometric classification of the final constrained geometries (`research/final_ts_classification.json`).
- **Temperatures**: selectivity ratios evaluated at 353.15 K (80 C, D4/D5 conditions); product G values are 298.15 K harmonic (ORCA default). K4 screen conditions (323.15 K, diisopropyl ether) are context only; no solvation corrections.
- **Consolidation**: managed analysis job `job_0a97c5112f6c41b5b90d34e0174ccc5d` (`code/final_analysis.py`) re-parsed the Freq outputs and assembled `research/final_evidence.json`.

## Key intermediate results

| quantity | value | source |
|---|---|---|
| F- affinity A / B / C | -106.16 / -96.01 / -91.66 kcal/mol | `research/fluoride_affinity.json` |
| channel splitting D4+A / D4+B / D4+C / D5+A | 2.953 / 7.185 / 2.976 / 8.559 kcal/mol | `research/ts_cstr_energies.json` |
| product dE(trans-cis) furan / thp (opt) | -0.199 / +0.158 kcal/mol | `research/orca_opt_energies.json` |
| product dG(trans-cis) furan / thp (298 K) | +0.062 / -0.346 kcal/mol | `research/product_thermo.json` |
| A->B discrimination change (D4) | +4.232 kcal/mol | `research/final_evidence.json` |
| D4->D5 discrimination change (A) | +5.606 kcal/mol | `research/final_evidence.json` |

### Stoichiometric expressions and arithmetic

All energies in hartree (Eh), 1 Eh = 627.5094740631 kcal/mol.

- Fluoride affinity (A): E(adduct_AF) - E(borane_A) - E(F-) = (-2307.447829144137) - (-2207.481289817028) - (-99.797361201520) = -0.16917812 Eh = **-106.16 kcal/mol** (analogously B, C).
- Channel splitting (D4, A): E(trans channel) - E(cis channel) = (-2901.697086783922) - (-2901.701792759562) = +0.004705975640 Eh = **+2.953 kcal/mol**.
- Predicted ratio: exp(dE / (R*T)) with R = 1.9872041e-3 kcal/(mol K), T = 353.15 K: exp(2.953 / 0.701737) = 67.2.
- Product stability (furan): G298(trans) - G298(cis) = (-693.98613974) - (-693.98623889) = +9.915e-5 Eh = **+0.062 kcal/mol**.
- Balanced local reaction (charge 0 set): oxocarbenium+ + [Ar3BH]- -> cyclic ether + Ar3B; channel endpoint energy dE = E(product) + E(borane) - E(constrained endpoint), e.g. D4/A cis: (-694.220499819366) + (-2207.494380993511) - (-2901.701792759562) = -0.01308804 Eh = -8.21 kcal/mol (all channels exothermic; see `research/final_evidence.json` `reaction_energy_kcal_mol`).

## Resource use and job map

88 managed jobs total (~779 MB evidence under `outputs/execution_jobs/`); typical B97-3c single-point ~1 min, product optimization ~1-2 h, constrained channel optimization 2-8.3 h (200-cycle cap on the trans channels; see `research/trans_job_convergence.md` for why those energies are nevertheless converged to <0.2 kcal/mol). Key jobs:

- structures: `job_d118a74b4f5b4d93a4b341e670277b01`; TS refinement: `job_a2d1280cb6aa43548dd33fc86a6f6ad8`
- F- SP: `job_36995d9780a84f3c9ce211daed32440f`; adducts: `job_822e0b7198dc4090abe43d9626e78c39` (A), `job_53e3dbf368ec498fb04037d02e722243` (B), `job_8623836626c644e29084127434b2b068` (C)
- product opt: furan cis `job_53182f30d20a45aa8d29f9ad77388364`, furan trans `job_8ec5f32cd5c245a3bb793df9ee0f7991`, thp cis `job_3feae2d4eceb4e20873fc655efd14a09`, thp trans `job_1fb3182b69ce4b75b4e0968c675044c6`
- product freq: `job_060cd3b86b3b4f52974c69aba6ed29ee`, `job_720898f8ec5b47ab8136732fdcb0e08d`, `job_1bb87fa6215b406bb35b271c58f154f5`, `job_f91811d2bd8e467db7ce865f6276a63a`
- constrained channels: cis D4-A `job_1561d972580e40b780718d0a55fc235e`, trans D4-A `job_9f7115a3c3a041aeb399b01a6379899a`, cis D4-B `job_c7e1ac3d7f8d490baba0c71d4cefa26c`, trans D4-B `job_b7ae8f5b02cf4684a3c7e48b59898431`, cis D4-C `job_3e3fd1eb126e4af08a417e20be67a895`, trans D4-C `job_774ad40a029948878c97ae62e0917fc9`, cis D5-A `job_2e6b289607cf4224bb48054c3e790f69`, trans D5-A `job_be6db9728de049208c1173fc03e552e0`
- final consolidation: `job_0a97c5112f6c41b5b90d34e0174ccc5d`

Discarded approaches (documented, not silently dropped): pysisyphus xtb TS searches did not converge and followed the wrong mode; xTB energetics of separated fragment pairs are non-additive by up to +1394 kcal/mol at 8 A and were abandoned in favor of B97-3c; isolated-anion borohydride SCFs collapse to ring-reduced states, so all reported energies come from charge-0 combined systems plus isolated F-.

## Output files

- `report/results.json` - structured submission (hypotheses, investigations, evidence, conclusions, limitations, reproducibility)
- `report/report.md` - this document
- `research/final_evidence.json` - all computed quantities with definitions
- `research/product_thermo.json`, `research/ts_cstr_energies.json`, `research/fluoride_affinity.json`, `research/orca_sp_energies.json`, `research/orca_opt_energies.json`, `research/final_ts_classification.json`, `research/trans_job_convergence.md`, `research/refined_ts_manifest.json`, `research/orca_inputs/` (all ORCA decks)
- `code/build_structures.py`, `code/refine_ts_guesses.py`, `code/final_analysis.py`
- native job evidence at `outputs/execution_jobs/job_*/` (stdout.log, input.inp, trajectories)

## Limitations

Constrained stationary points rather than frequency-verified TSs (splittings overestimate ratios); trans channels ring-flipped toward cis-like conformations under the constraint, making them upper bounds; no solvent or 353 K thermal corrections on products; single-conformer treatment; B97-3c as the only level; endpoint yields are not rate constants. Full list in `report/results.json` `limitations`.
