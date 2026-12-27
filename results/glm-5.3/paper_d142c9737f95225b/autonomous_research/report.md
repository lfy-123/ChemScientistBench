# case_11 — Ligand effects in Mn(I) tricarbonyl transfer hydrogenation of acetophenone

## Direct answer to the research question

**How does the ligand environment of the Mn(I) tricarbonyl precursors (NNS: HL_Me, HL_tBu; NN control: HL_0) control the reactivity and stereochemistry of acetophenone transfer hydrogenation in basic isopropanol?**

1. **Active-species formation (Result 1).** The NNS precursors [Mn(HL_R)(CO)3]+ must lose one CO to reach the 5-coordinate dicarbonyl [Mn(HL_R)(CO)2]+; this is *endergonic* by +29.8 (Me) and +28.4 kcal/mol (tBu). The neutral NN precursor [Mn(HL_0)Br(CO)3] loses CO with Br retained *downhill* (−37.8 kcal/mol), and subsequent Br/OiPr ligand exchange is exergonic (−25.4 kcal/mol): the NN system walks into its alkoxide active form without any uphill step. Alcohol binding is exergonic for all (Me −19.1, tBu −19.6, NN −23.7 kcal/mol), and isodesmic alkoxide formation from the alcohol adduct + OiPr− is exergonic for all (Me −119.1, tBu −115.2, NN −141.7 kcal/mol; gas-phase numbers meaningful only as charge-balanced comparisons).

2. **iPrOH oxidation half-reaction, NN vs NNS (Result 2).** Referenced to the alkoxide [Mn(L)(CO)2(OiPr)] with matched (constrained-scan, upper-bound) Gibbs activation energies, the β-H elimination requirement is +16.5 (Me), +9.6 (tBu) and +21.1 kcal/mol (NN). The step is endergonic for all (+14.6, +13.4, +26.4 kcal/mol), so the hydride is the least stable minimum on the cycle. Active states were chosen independently (dicarbonyl alkoxide/hydride); CO and proton inventories are balanced in every expression (base enters as OiPr−, one proton per step).

3. **Acetophenone reduction half-reaction, NN vs NNS (Result 3).** Referenced to the hydride + acetophenone donor state (inner-sphere hydride transfer, four-membered Mn–H–C=O motif, ketone at the open site), the matched d(H–C_carbonyl)=1.55 Å constrained barriers are: Me S-face 8.8 / R-face 8.3; tBu S 5.6 / R 9.5; NN S 5.9 / R 11.0 kcal/mol. The dicarbonyl count emerged from the activation analysis; none was imposed. Once formed, all three hydrides transfer hydride to acetophenone with single-digit (lowest-face) barriers.

4. **Effective activation requirement and the harder half-reaction (Result 4).** Referenced to the alkoxide (the last state shared by both half-reactions): oxidation needs +16.5/+9.6/+21.1 and reduction needs dG(β-H elimination) + dG‡(hydride transfer) = +22.9/+19.0/+32.3 kcal/mol (Me/tBu/NN, lower face). **The reduction half-reaction is the harder one for every catalyst** because the endergonic hydride formation carries into it. Integration with the observation that the NN control performs slightly better: NN combines *fully downhill precursor activation* (CO loss −37.8, Br/OiPr exchange −25.4, strongest iPrOH binding −23.7 kcal/mol) with the low 5.9 kcal/mol lowest-face hydride-transfer barrier — its advantage lies in active-species formation, not in lower intrinsic barriers (its own barriers are in fact the highest).

5. **Face-specific S/R preference (Result 5).** For the computed configuration of each catalyst, ΔΔG‡ = dG‡(S) − dG‡(R) is +0.45 (Me: R marginally favored, ≈36% ee at 298 K), −3.94 (tBu: S favored, ≈99% ee), −5.18 kcal/mol (NN: S favored, ≈99.9% ee). By mirror symmetry, each mirror-image catalyst configuration is degenerate in energy and delivers the *opposite* enantiomer with the same magnitude of preference; an unenriched (racemic) ensemble of precursor configurations therefore gives racemic 1-phenylethanol, though each individual configuration is highly enantioselective. No mirror-pathway calculation was needed.

---

## Action sequence (what was actually done)

1. Read the supplied inputs (molecules.json, precursor_definitions.json, facts_and_conditions.json) and set up the species inventory: NNS Me/tBu series, the NN control kept chemically distinct (no sulfur arm), plus small-molecule references.
2. Built 3D initial geometries for 26 species (precursors, 5-coordinate dicarbonyls, alcohol adducts, alkoxides, hydrides, small molecules, anions) with an RDKit-embedded + hand-placed octahedral Mn fragment builder (`code/build_species.py`/`code/build_wave1.py`).
3. Ran ORCA 6.1.1 B3LYP-D3BJ/def2-SVP Opt+Freq for all 26 species (wave 1; several rebuild rounds after two geometry-generation bugs — see *Failed attempts*).
4. Assembled the balanced reaction-energy table (`outputs/wave3_energetics.json`), checking atom and charge balance explicitly for every expression.
5. Attempted full OptTS transition-state searches; they slid along the flat reaction coordinate into product-like regions, so **constrained relaxed scans** were adopted instead: oxidation at fixed d(Cα–H)=1.35 Å, reduction at fixed d(H–C_carbonyl)=1.55 Å, 27 decks (`code/orca_scan/`).
6. Collected scan endpoints; where the scan jobs lacked a frequency block (MaxIter cap or Opt-only decks), ran dedicated Freq jobs at the exact endpoint geometries (freq2 series, `code/orca_freq/`).
7. Rebuilt improved NN S/R reduction start geometries (c variants) after the first NN S scan collapsed to a CO-formyl side-product; re-ran those scans to chemically correct endpoints (hydride bridging Mn and ketone C).
8. Computed all metrics, wrote `report/results.json` and this file; validated against `submission_schema.json`.

## Method and parameters

- **Electronic structure:** ORCA 6.1.1, B3LYP-D3BJ/def2-SVP, closed-shell singlet (Mn(I) d6), gas phase; `%pal nprocs 8`, `%maxcore 2000`.
- **Geometry optimizations:** `InHess Almloef`, `Trust -0.1`, MaxIter 300 (species) or 120 (constrained scans); analytic frequencies on converged geometries.
- **Thermochemistry:** G at 298.15 K, 1 atm, rigid-rotor/harmonic with ORCA's default low-frequency treatment; Hartree→kcal/mol factor 627.5094740631.
- **Approximate TSs:** constrained optimization at fixed reaction-coordinate distance; the endpoint Gibbs energy is an *upper bound* to the true TS Gibbs energy. Constraints written as `%geom Constraints { B i j d C } end end` with zero-based ORCA atom indices.
- **Charge/multiplicity per species:** recorded in `report/results.json` `states` (q = +1 cations for NNS species without anion ligands, 0 for neutral NN precursors/alkoxides/hydrides, −1 for the OiPr−/Br− references; all singlets).

## Intermediate results and numerical derivations

All values G(298.15 K, 1 atm, gas). Subtraction order as written (reactants → products).

### Formation/conversion energetics (Result 1)

| expression | dG (kcal/mol) |
|---|---|
| cat3_Me → cat2_Me + CO | +29.79 |
| cat3_tBu → cat2_tBu + CO | +28.38 |
| cat3_NN → catBr_NN + CO | **−37.83** |
| catBr_NN → cat2_NN + Br− | +140.00 (gas-phase artifact) |
| catBr_NN + OiPr− → alk_NN + Br− | **−25.36** |
| cat2_Me + iPrOH → catiPrOH_Me | −19.10 |
| cat2_Me_alt + iPrOH → catiPrOH_Me_alt | −22.58 |
| cat2_tBu + iPrOH → catiPrOH_tBu | −19.61 |
| cat2_NN + iPrOH → catiPrOH_NN | −23.65 |
| cat2_Me_alt → cat2_Me (open-site isomer) | −4.05 |
| catiPrOH_Me_alt → catiPrOH_Me | −0.58 |
| catiPrOH_Me + OiPr− → alk_Me + iPrOH | −119.12 |
| catiPrOH_tBu + OiPr− → alk_tBu + iPrOH | −115.22 |
| catiPrOH_NN + OiPr− → alk_NN + iPrOH | −141.72 |
| alk_Me → hyd_Me + acetone | +14.59 |
| alk_tBu → hyd_tBu + acetone | +13.38 |
| alk_NN → hyd_NN + acetone | +26.44 |
| acetophenone + iPrOH → 1-phenylethanol + acetone | +0.78 |

Example arithmetic (CO loss, Me): G(cat2_Me) + G(CO) − G(cat3_Me) = (−2252.39819367) + (−113.18757338) − (−2365.633233) = +0.04745 Eh × 627.509 = **+29.79 kcal/mol**. All others follow the same pattern; every expression is atom- and charge-balanced (verified by composition counts).

The open-site isomer with the vacancy trans to S is favored over trans-to-N3 by 4.05 kcal/mol, and the alcohol adduct follows the same preference; all subsequent NNS species use the trans-S-vacant branch.

### Activation energies (Results 2–3, constrained-scan upper bounds)

Oxidation, referenced to the alkoxide: dG‡ = G(TS_ox) − G(alk):

| catalyst | dG‡ (kcal/mol) |
|---|---|
| Me | +16.52 |
| tBu | +9.59 |
| NN | +21.12 |

Reduction, referenced to hydride + acetophenone: dG‡ = G(TS_red) − G(hyd) − G(acetophenone):

| catalyst | S-face | R-face | ΔΔG‡ (S−R) |
|---|---|---|---|
| Me | 8.77 | 8.32 | +0.45 |
| tBu | 5.60 | 9.54 | −3.94 |
| NN | 5.85 | 11.03 | −5.18 |

Reduction example (NN, S): G(TS) − G(hyd_NN) − G(acetophenone) = (−2200.16370952) − (−1815.86591516) − (−384.30710996) = +0.00933 Eh × 627.509 = **+5.85 kcal/mol**.

Endpoint geometry validation: in every reduction endpoint the hydride bridges Mn (1.60–1.66 Å) and the ketone carbonyl C (1.55 Å, the constraint), with the ketone O not coordinated (Mn···O 3.3–3.7 Å); in every oxidation endpoint the α-H is held at 1.35 Å from the isopropoxide α-C, with H···O(alkoxide) ≈ 2.25 Å.

### Effective activation requirement (Result 4)

Referenced to the alkoxide (last common intermediate):

| catalyst | eff-ox = dG‡ox | eff-red = dG(β-H) + dG‡red (lower face) | harder |
|---|---|---|---|
| Me | 16.52 | 14.59 + 8.32 = 22.91 | reduction |
| tBu | 9.59 | 13.38 + 5.60 = 18.98 | reduction |
| NN | 21.12 | 26.44 + 5.85 = 32.28 | reduction |

Referenced to the alcohol-bound resting state + OiPr− (isodesmic, includes the strongly downhill alkoxide formation; absolute values dominated by gas-phase ion-pair energetics): eff-ox = −102.6 (Me), −105.6 (tBu), −120.6 (NN); eff-red = −95.8/−96.2/−109.4 kcal/mol (Me/tBu/NN, lower face). These are reported for completeness; the alkoxide-referenced table is the physically meaningful comparison.

## Output file paths

- `report/results.json` — structured submission (models, states, metrics, claims, evidence, unresolved)
- `report/report.md` — this file
- `outputs/wave1_results/*.json` — per-species Opt+Freq records (E, G, H, ZPE, imaginary counts, job ids)
- `outputs/opt_geoms/*.xyz` — optimized geometries of all minimum-energy species
- `outputs/scan_results/*.json` — constrained-scan endpoint records
- `outputs/scan_geoms/*.xyz` — constrained-scan endpoint geometries (approximate TSs)
- `outputs/wave3_energetics.json`, `outputs/metrics_final.json`, `outputs/final_barriers.json` — derived tables
- `outputs/execution_jobs/<job_id>/` — full native ORCA job directories (input.inp, stdout.log, trajectories, Hessians) for every calculation cited in `evidence`
- `code/` — all builder, deck-generator and collector scripts

## Failed attempts (retained)

- **OptTS saddle-point searches** for both half-reactions slid along the flat reaction coordinate into product-like regions (energies below the products); replaced by constrained relaxed scans.
- **First geometry builds** of the iPr-containing species were affected by a substituent-direction bug (directions 56° apart instead of 109.5°) that fused the isopropyl methyls (C···C 1.43 Å); several wave-1 jobs "converged" to these invalid minima with 0 imaginary frequencies. Fragments were rebuilt with the correct tetrahedral construction and all species re-optimized; final geometries pass bond-length sanity checks (methyl–methyl 2.5+ Å).
- **Trajectory parsing bug**: an earlier collector split on a character absent from ORCA trajectories, so "optimized" geometries extracted were actually inputs; fixed and all geometries re-extracted. Energies were always parsed from stdout and unaffected.
- **First NN S-face reduction scan** collapsed to a formyl side-product (hydride on a CO carbon, H–C(CO) 1.18 Å, apparent barrier +66.9 kcal/mol). Improved start geometries (c variants) built by transplanting the Me ketone orientation gave chemically correct endpoints; the formyl pathway remains noted in `unresolved`.
- **tBu reduction scans** hit the 120-iteration cap before tight convergence; frequencies obtained from dedicated Freq jobs at the final constrained geometries.

## Limitations

See `unresolved` in `report/results.json`: constrained-scan upper bounds for all barriers; gas-phase references with Coulomb artifacts (only charge-balanced differences interpreted); single coordination configuration per catalyst (mirror images handled by symmetry); no solvent, K+ or Br− ion pairing; no alternative spin states; product-release barrier not computed; absolute catalyst configuration not supplied, so S/R labels and the ee sign are conditional on the computed configuration.
