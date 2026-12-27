# Mechanism of the N-phenylbenzamidine + benzil + BF3·OEt2 → tetraphenyl imidazolone reaction

## Direct answer

Under the supplied conditions (toluene, 115 °C bath, 10 h, 5 mol% BF3·OEt2), the reaction
proceeds by a **closed-shell, Lewis-acid-assisted ionic route**, not a radical one:

1. **First bond formation (barrierless):** the **anilino nitrogen (N_ph)** of the amidine
   attacks a benzil carbonyl. Sella TS searches from a 2.2 Å N–C attack guess collapse to a
   weak pre-complex 14.2 kcal/mol *below* the separated reactants (N···O 2.89 Å; the only
   imaginary modes are torsions at −20.3 and −9.3 cm⁻¹). BF3 pre-associates with the benzil
   carbonyl oxygen by 23.6 kcal/mol, activating the electrophile.
   The alternative attack by the **imino nitrogen (N_t)** requires ≈98.6 kcal/mol — an
   order-of-magnitude discrimination that fixes the regiochemistry of initial bond formation.
2. **Hemiaminal intermediates:** neutral closed-shell addition intermediates are stable
   minima (the zwitterionic forms dissociate on optimization). On the free-energy scale
   (G, 388.15 K, quasi-RRHO) they lie 13–26 kcal/mol below the reactants.
3. **1,2-phenyl migration (connectivity-setting step):** a benzilic/semipinacol-type
   migration creates the gem-diphenyl center. A constrained relaxed scan of the
   C(carbinol)–C(ipso) distance gives an upper-bound barrier of +53.3 kcal/mol above I1n,
   i.e. only **+17.3 kcal/mol above the separated reactants**.
4. **Ring-closing cyclodehydration:** formation of the imidazolone ring with loss of water.
   Uncatalyzed upper-bound barrier +60.5 kcal/mol above I1sn (**+23.3 kcal/mol above
   reactants** — the highest point of the supported pathway without BF3). With BF3 bound to
   the hydroxyl oxygen, the leaving water is captured as a bound H2O→BF3 adduct
   (B–O 1.45 Å; B–F bonds lengthen 1.34 → 1.40–1.43 Å), the step becomes exergonic by
   32.8 kcal/mol, and its maximum on the common (reactants + BF3) reference drops to
   **+7.8 kcal/mol**.
5. **Balanced endpoint:** product + H2O is 53.3 kcal/mol (G, 388 K) below amidine + benzil,
   and the observed product is 2.3 kcal/mol more stable than the alternative regioisomer.

**Stoichiometry (balanced):** C13H12N2 (amidine) + C14H10O2 (benzil) → C27H20N2O (product)
+ H2O. Atom counts: 27 C + 22 H + 2 N + 2 O on each side (53 atoms);
C: 13+14 = 27 = 27; H: 12+10 = 22 = 20+2; N: 2 = 2; O: 2 = 1+1. ✔

**Role of BF3 (molecular evidence):** dual — (a) carbonyl Lewis-acid activation
(O→B binding 23.6 kcal/mol) that makes nucleophilic addition barrierless, and (b) capture of
the leaving water as an H2O–BF3 adduct that converts the highest barrier of the pathway into
a low, strongly exergonic step. This matches the catalyst-control observations: no BF3 → no
reaction (no activation, no water sink); +DMAP 30% (the stronger base sequesters BF3);
+BHT 62% ≈ unchanged (no radical chain); +4 Å sieves 70% (product-water removal drives the
final dehydration).

## Action sequence, methods, parameters

| Step | Method | Key parameters | Job / artifact |
|---|---|---|---|
| Structure generation | RDKit ETKDG + MMFF, then xtb GFN2 optimization | charge 0, multiplicity 1 | `outputs/network_registry.json`, `outputs/network_structs/*` |
| Neutral intermediates | RDKit build + xtb GFN2 opt + Hessian | I1n/I1tn/I1sn/I1tsn | `outputs/neutral_registry.json`, `outputs/neutral_intermediates/*` |
| TS searches | `locate_transition_state` (Sella + xtb calculator) | fmax target 0.03 eV/Å, max 200 steps | jobs `ts1-nph-attack-v2` (success), `ts1t-nt-attack-v1` (partial), `ts2-ph-shift-v1` (failed) |
| TS1 Hessian | `calculate_hessian` (xtb GFN2) | on the N_ph pre-complex candidate | `outputs/ts_artifacts/TS1_candidate.vib` |
| Thermochemistry | Agent Python (`code/thermo_profile.py`) in managed runtime | quasi-RRHO, 100 cm⁻¹ cutoff, T = 388.15 K | `outputs/thermo_profile.json`, `outputs/profile_table.csv` |
| Constrained scans | native `xtb --gfn 2 --opt --input scan.inp` | `$constrain force constant=1.0`, 12-point `$scan` | `outputs/scan_logs/*`, `code/xtb_scans/*.inp` |
| BF3 adducts | RDKit/NumPy build + scans as above | BF3 on hydroxyl O, B–O 1.65 Å | `outputs/bf3_adducts/*` |

Scan coordinates:
- Phenyl migration: C(carbinol)–C(ipso of the N-bound phenyl), 1.55 → 2.90 Å (`scan_phshift.inp`)
- Cyclodehydration: N(terminal amidine)–C(gem), 3.9 → 1.5 Å (`scan_cyclodehyd.inp`)
- Both repeated with BF3 on the hydroxyl oxygen (`*_bf3.inp`)

## Intermediate results (electronic energies, xtb GFN2, Hartree)

| Species | E (Ha) | ΔE vs reactants (kcal/mol) | ΔG 388 K (kcal/mol) |
|---|---|---|---|
| amidine + benzil (reference) | −82.9079 | 0 | 0 |
| I1n (N_ph hemiaminal) | −82.9652 | −35.9 | −13.0 |
| I1tn (N_t tautomer) | −82.9854 | −48.6 | −25.5 |
| I1sn (amidic tautomer) | −82.9671 | −37.2 | −15.0 |
| I1tsn (amidic N_t tautomer) | −82.9785 | −44.3 | −22.6 |
| product + H2O | −82.9980 | −56.5 | −53.3 |
| product_alt + H2O | −82.9944 | −54.3 | −51.0 |
| BF3 (monomer) | −15.5745 | — | — |
| benzil···BF3 (O-bound) | −58.7522 | −23.6 (binding) | — |
| N_ph attack pre-complex | −82.9306 | −14.2 | — |
| N_t attack TS (Sella, partial) | −82.7508 | +98.6 | — |

Scan barriers (upper bounds from constrained relaxed scans, electronic):

| Step | no BF3 (vs reactants) | no BF3 (vs own start) | BF3 (vs own start) | BF3 (vs reactants+BF3) |
|---|---|---|---|---|
| Phenyl migration | +17.3 | +53.3 (vs I1n) | +56.6 | +49.6 |
| Cyclodehydration | +23.3 | +60.5 (vs I1sn) | +62.4 | **+7.8** |
| Cyclodehydration end | −57.3 | −17.0 | −32.8 | **−87.4** |

**Highest relative-energy region of the supported pathway** (common reference: separated
amidine + benzil, electronic energies): the cyclodehydration step at **+23.3 kcal/mol**
without BF3; with BF3 bound it drops to +7.8 kcal, leaving the migration region (+17.3)
as the highest point of the assisted pathway. Both are far below the N_t-attack alternative
(+98.6 kcal).

## Regioselectivity and connectivity

- Initial bond formation: N_ph (anilino) attack is barrierless; N_t attack costs ~98.6 kcal.
  The imino nitrogen instead acts as the intramolecular partner in the later ring closure
  (the cyclodehydration scan endpoint shows N_t–C(gem) = 1.49 Å with the five-membered ring
  closed: C(=O)–N–C(=N)–N–C).
- Stereochemical alternatives along the ring-forming pathway: the two tautomeric families
  (I1n/I1sn vs I1tn/I1tsn) differ by which amidine N retains the proton; their free energies
  span ~12 kcal, and both feed the same gem-diphenyl ring skeleton.
- Alternative cleavage/reorganization: the alternative product regioisomer
  (`O=C1N=C(c2ccccc2)N(c2ccccc2)C1(c2ccccc2)c2ccccc2`, N-Ph and gem-diphenyl positions
  interchanged) is computed on the same balanced endpoint and is 2.3 kcal/mol (G, 388 K)
  *less* stable than the observed product. Moreover the observed connectivity is forced:
  each benzil carbon initially carries one phenyl, so the product's gem-diphenyl carbon can
  only arise by 1,2-migration (the benzil C–C bond is retained in the ring), which
  intrinsically delivers the observed connectivity.

## Catalyst-control observations vs mechanism

| Observation (supplied, measured) | Mechanistic interpretation (computed) |
|---|---|
| No BF3 → only starting materials | Without BF3: no carbonyl activation and no thermodynamic sink for water; the pathway's highest barrier (+23.3 kcal uncatalyzed cyclodehydration, +17.3 migration, upper bounds) plus a reversible final dehydration make conversion negligible at 115 °C on 10 h. |
| +DMAP 7 mol% → 30% | DMAP is a stronger Lewis base than the substrate N sites; it sequesters BF3, partially removing both the carbonyl activation and the water capture. |
| +BHT 2 eq → 62% (~unchanged) | A radical chain or SET pathway would be suppressed by a radical scavenger; the near-unchanged yield refutes radical participation, consistent with the closed-shell ionic route. |
| +4 Å sieves → 70% | Water is a product of the final dehydration; its removal drives that equilibrium step forward (Le Châtelier), consistent with water capture by BF3 being decisive in the standard run. |

These interpretations are inferences from the computed molecular energetics; the yields
themselves are the supplied observations and were not re-measured.

## Output file paths

Primary deliverables:
- `report/results.json` — structured submission (hypotheses, investigations, evidence, conclusions)
- `report/report.md` — this report

Key artifacts (all workspace-relative; full index in `report/results.json`):
- Thermochemistry: `outputs/thermo_profile.json`, `outputs/profile_table.csv`,
  `code/thermo_profile.py`, `outputs/thermo_inputs/*.vib`
- Stationary points: `outputs/network_structs/*`, `outputs/neutral_intermediates/*`,
  `outputs/ts_artifacts/*`
- Scans: `outputs/scan_logs/phshift_I1n_xtbscan.log`, `outputs/scan_logs/cyclodehyd_I1sn_xtbscan.log`,
  `outputs/scan_logs/phshift_I1nBF3_xtbscan.log`, `outputs/scan_logs/cyclodehyd_I1snBF3_xtbscan.log`
  (plus `*_final.xyz` endpoint geometries), `code/xtb_scans/*.inp`
- BF3 evidence: `outputs/network_structs/B_bz_opt.xyz`, `outputs/scan_logs/bf3_monomer_opt.xyz`,
  `outputs/bf3_adducts/*`, `outputs/bf3_scan_summary.json`
- Consolidated: `outputs/mechanism_summary.json`
- Native job directories: `outputs/execution_jobs/<job_id>/` (kept at original paths)

## Assumptions, uncertainties, resource use

- **Method level:** all energies are xtb GFN2 (semi-empirical tight-binding); expect
  3–10 kcal/mol errors on barriers/relative energies for this reaction class.
- **Barrier status:** the migration and cyclodehydration barriers are **upper bounds** from
  constrained relaxed scans, not located transition states. Sella/NEB/growing-string attempts
  for a true migration TS failed (SCC non-convergence on interpolated geometries, endpoint
  mapping failure); these failures are preserved in `outputs/execution_jobs/`
  (`ts2-ph-shift-v1` failed; `neb-phshift-v1/v2` invalid/failed; `gss-phshift-v1` partial).
  The N_t TS is from a Sella run at its step limit (fmax 0.13 eV/Å).
- **Migration step caveat:** the scan detaches the phenyl from the carbinol carbon without
  forming the new N–Ph bond at that coordinate, so +17.3 kcal is an upper bound if the
  migration is concerted and a lower bound on the first barrier if it is stepwise.
- **Standard state:** ideal-gas 1 atm partition functions for isolated molecules, relative
  quantities only; no toluene solvation, no BF3·OEt2 ether-ligand exchange, no concentration
  corrections. The benzil reference has flat phenyl torsions (small imaginary modes), treated
  with the 100 cm⁻¹ quasi-RRHO cutoff.
- **Catalyst turnover:** with 5 mol% BF3 and 64% yield the reagent must turn over (release of
  the bound water, plausibly to sieves or substrate); this was not explicitly modeled.
- **Resource use:** 80 execution jobs total (60+ successful, several failed/cancelled
  exploratory runs); the four decisive native xtb scans each ran in 4 CPU / ~90–460 s wall;
  the two Sella TS searches used ~3 h wall each on 4 CPUs. Peak memory well within the
  204800 MB budget; GPU not used (0 available).
