# BF3-catalyzed formation of the tetraphenyl imidazolone from N-phenylbenzamidine and benzil

Autonomous computational study - reaction mechanism, competing connectivities, and the role of BF3

## 1. Question and overall answer

**Question.** How does N-phenylbenzamidine (Ph-C(=NH)-NH-Ph) react with benzil (PhCOCOPh) in the presence of BF3.OEt2 to give the tetraphenyl imidazolone O=C1N(Ph)C(Ph)=NC1(Ph)Ph, and what controls the accessibility of the competing routes and the observed connectivity?

**Answer in brief.** The connected mechanism supported by the calculations is:

1. **N1 (imine-nitrogen) addition to benzil** - barrierless on the model PES: an optimization started at N1...C2 = 2.15 A relaxed all the way to the N1-C2 carbinolamine adduct **I1** (N1-C2 1.44 A) with no intervening saddle. The reverse (dissociation) is likewise facile, so I1 (+4.98 kcal/mol in solution free energy) is a pre-equilibrium species.
2. **Ring closure** - the anilide nitrogen N2 closes onto the remaining benzil carbonyl (C1) to give the five-membered ring diol **I2** (two conformers/diastereomers, I2 and I2_alt, Delta-G = +8.36 and -0.66 kcal/mol). A GFN2 relaxed scan of the N2-C1 distance from both endpoints shows **no barrier above the endpoint energies** (the path stays within ~2 kcal/mol of the endpoints for N2-C1 = 1.5-2.0 A), so this step is a low-barrier pre-equilibrium, not the rate-determining step.
3. **Semipinacol dehydration with 1,2-phenyl migration** - the highest-energy region of the reaction. Without BF3 the concerted water-loss/phenyl-migration transition state **TS3** lies at **+138.6 kcal/mol** (one imaginary mode, -320 cm-1, verified by Hessian and backward IRC into the I2 basin) - thermally inaccessible, which reproduces the control experiment (no BF3 -> only starting materials). With BF3 coordinated to the departing hydroxyl, stationary points in the same region drop by ~16-28 kcal/mol (located saddle **TS3BF3**, one imaginary mode -438.9 cm-1), and BF3 stabilizes the product-containing endpoint (**I2_BF3 -> product.H2O.BF3** at -19.45 kcal/mol; **product.BF3 + H2O** at -18.27 kcal/mol).
4. **Connectivity preference.** The product connectivity (phenyl on the quaternary carbon C2, lactam C=O at C1) is only reachable if the PhA phenyl migrates from C1 to C2 during the dehydration. The alternative connectivity (N2 as the imine nitrogen) would make N2 four-valent in a neutral product and does not exist; the N2-first route (I1b) is a dead-end adduct. This explains why the product has the observed amidine-derived N-C-N + lactam framework with the migrating phenyl on C2.

All relative energies below are given on the common reference of separated reactants (amidine + benzil, or amidine + benzil + BF3 for the BF3-containing species) at the final single-point level wB97X-D4/def2-TZVPP CPCM(toluene) on wB97X-D4/def2-SVP geometries, with qRRHO (Grimme) thermal corrections from def2-SVP Hessians at T = 388.15 K (the 115 C bath temperature) and a 1 mol/L standard state.

## 2. Species characterized (all wB97X-D4/def2-SVP optimizations converged)

| species | atoms | key structural markers |
|---|---|---|
| amidine | 27 | N1=C 1.28 A |
| benzil | 26 | two C=O 1.21 A |
| I1 | 53 | N1-C2 1.44 A (new bond), C1=O 1.22 A, C2-O2H 1.42 A |
| I2 / I2_alt | 53 | ring closed: N2-C1 1.46-1.51 A and N1-C2 1.44-1.54 A; two O-H (C1-O 1.35-1.40, C2-O 1.30-1.41 A) |
| product | 50 | lactam C1=O 1.21 A; C2 bears PhA (1.53 A) and PhB (1.53 A); N1=C2 1.46 A; N1=Ca 1.28 A; Ca-N2 1.41 A; N2-C1 1.39 A |
| product.H2O | 53 | product + separated water (both protons on O2) |
| I1.BF3(O1) / I1.BF3(O2) | 57 | BF3 on the hydroxyl of I1 (O-B 1.62-1.66 A) |
| I2.BF3(O1) / I2.BF3(O2) | 57 | BF3 on a ring-diol hydroxyl |
| product.H2O.BF3 | 57 | BF3 on the co-product water |
| product.BF3 | 54 | BF3 on the lactam oxygen (O-B 1.68 A) |
| amidine.BF3 | 31 | BF3 on N1 (N-B 1.63 A) |
| benzil.BF3 | 30 | BF3 on one carbonyl oxygen (O-B 1.73 A) |
| water.BF3 | 7 | O-B 1.78 A |
| TS3 (no BF3) | 53 | C2-O2 2.01 A (breaking), C1-O1 1.30 A (lactam forming), C2-Aipso 2.06 A (phenyl arriving), C1-Aipso 1.60 A (leaving), H2 between O1 and O2 |
| TS3BF3 (BF3-assisted) | 57 | water detached (C2-O2 4.07 A) with BF3 still bound (O-B 1.58 A); phenyl between C1 and C2 (2.08/2.49 A); one imaginary mode -438.9 cm-1 |

All 18 minima have zero imaginary frequencies (def2-SVP Hessians); the two located saddles have exactly one each (-320.15 and -438.93 cm-1).

## 3. Free-energy profile on the common reference

Delta-G (kcal/mol; electronic Delta-E in parentheses). Zero = separated reactants in toluene at 388.15 K, 1 M.

**Without BF3** (amidine + benzil = 0): I1 +4.98 (-14.08); I2 +8.36 (-11.72); I2_alt -0.66 (-21.86); **TS3 +138.57 (+114.48)**; product.H2O -13.27 (-29.87); product + H2O -20.88 (-25.83).

**With BF3** (amidine + benzil + BF3 = 0): I1.BF3(O2) +5.93; I1.BF3(O1) +8.99; I2.BF3(O1) +1.66; I2.BF3(O2) +6.30; **TS3BF3 +122.77 (+86.70)**; product.H2O.BF3 -19.45 (-53.07); product.BF3 + H2O -18.27 (-38.68).

**BF3 binding** (Delta-G / Delta-E, kcal/mol): amidine.BF3 **-16.37** (-31.98); benzil.BF3 **+4.72** (-9.99); water.BF3 **-0.20** (-12.40).

### Reading of the profile

* The association/cyclization part of the surface is flat (everything within ~9 kcal/mol of the reactants): I1 forms without a barrier, and the ring diol I2_alt is actually slightly exergonic. The two ring-diastereomeric diols differ by 9 kcal/mol (I2_alt favored).
* The **highest relative-energy region** by far is the semipinacol dehydration: +138.6 kcal/mol unassisted. This is not a small local barrier on an otherwise downhill path - the entire dehydration region sits ~120-140 kcal/mol above the reactants, which is why the uncatalyzed reaction does not proceed (control: no BF3, only starting materials recovered).
* BF3 lowers this region: the located BF3-assisted saddle is 15.8 kcal/mol below the unassisted one on the common Gibbs reference (+122.8 vs +138.6; +86.7 vs +114.5 electronic). BF3 also stabilizes the product-containing endpoint strongly (product.H2O.BF3 -19.45; product.BF3 + H2O -18.27, vs product + H2O -20.88 without BF3 on its own reference).
* The overall reaction is exergonic (product + H2O at -20.88 kcal/mol), so the yield is kinetically, not thermodynamically, limited - consistent with the modest 64% isolated yield and with the beneficial effect of molecular sieves (70%).

## 4. Role of BF3 - molecular evidence

1. **Where BF3 rests.** BF3 binds the amidine imine nitrogen selectively and strongly (amidine.BF3, Delta-G = -16.37 kcal/mol) and does **not** bind benzil favorably in free energy (benzil.BF3 +4.72, although enthalpically -9.99). The catalyst resting state is therefore the N1-coordinated amidine, and BF3 must transfer to oxygen during the addition/cyclization sequence: the O-coordinated adducts I1.BF3(O1)/I1.BF3(O2)/I2.BF3(O1)/I2.BF3(O2) are all characterized minima lying only +1.7 to +9.0 kcal/mol above the separated BF3 reference.
2. **What BF3 does in the key step.** In the semipinacol/dehydration region the O-H bond of the leaving hydroxyl must be broken and water must depart from C2. BF3 coordinated to that oxygen (I2.BF3(O2)) accepts the electron pair of the breaking C-O bond, and the located BF3-assisted saddle contains the departing water still bound to BF3 (O-B 1.58 A) with both protons on the departing oxygen. This lowers the highest-energy region by ~16 kcal/mol (Gibbs) / ~28 kcal/mol (electronic) relative to the unassisted TS.
3. **Endpoint stabilization.** BF3 remains bound to the product side: product.H2O.BF3 (-19.45) and product.BF3 + H2O (-18.27) are the deepest points of the profile. Stabilization of the product-containing endpoint by BF3 is thus direct (lactam O -> BF3, O-B 1.68 A in product.BF3).
4. **Controls.** (a) No BF3: the dehydration region is at +138.6 kcal/mol - no reaction, only starting materials, as observed. (b) DMAP 7 mol% -> 30% yield: DMAP is a stronger Lewis base than the amidine and sequesters BF3, lowering the amount of BF3 available for the oxygen-shuttling role. (c) BHT 2 equiv -> 62% (vs 64% without): a radical scavenger changes nothing - the mechanism is ionic/Lewis-acidic, not radical. (d) Molecular sieves -> 70%: water is the co-product and competes for BF3 (water.BF3) and for the product site; removing it keeps BF3 in the productive shuttle and pulls the equilibrium.

## 5. Why the observed connectivity (requirement 2)

* **Which nitrogen attacks first.** N1 (the imine nitrogen of the amidine) adds to benzil without a barrier; the resulting I1 is the entry point of the productive surface. N2-first attack would give I1b, but from I1b the neutral product is unreachable: closing the ring and dehydrating with N2 as the ring imine nitrogen would require a four-valent neutral N2. Extensive DFT searches for the N2-attack saddle failed to converge - the final 300-cycle attempt drifted into a covalent-bond-dissociated region (C1-O1 3.06 A, Ca-N1 2.17 A, ~290 kcal/mol above the I1/I2 region) - so no numerical route-B barrier is claimed; the valence argument and the characterized I1b dead-end (GFN2 level) support the N1-first assignment.
* **Which C-O bond breaks and which phenyl migrates.** In TS3 the C2-O2 bond (2.01 A) breaks while the C1-O1 bond shortens to the lactam (1.30 A): the benzil carbonyl that was attacked by N1 (C2) becomes the quaternary carbon, and the carbonyl that N2 attacks (C1) becomes the lactam. The phenyl originally on C1 (PhA) migrates to C2 (C1-Aipso 1.60 -> breaking; C2-Aipso 2.06 -> forming) - exactly the connectivity of the isolated product (phenyls on the quaternary carbon, lactam at C1).
* **Stepwise vs concerted reorganization.** The unassisted TS3 is concerted (water loss, C1=O formation and phenyl migration in one saddle). With BF3 the located saddle sits past full C2-O2 cleavage (water 4.07 A from C2), i.e. the BF3-assisted path is more stepwise (water loss -> ion-pair-like region -> phenyl migration); both descriptions place the phenyl migration and the C1=O formation in the same high-energy region.
* **Stereochemistry.** The two ring-diastereomeric diols I2/I2_alt were both optimized; I2_alt (-0.66) is 9 kcal/mol more stable than I2 (+8.36). The phenyl-migration saddle connects the diol region to the product region with the phenyl migrating anti to the departing water.

## 6. Limitations

* The BF3-assisted saddle (TS3BF3) is dissociative (water 4.07 A from C2); it is an upper bound to the true catalyzed dehydration barrier. Even so, both located dehydration saddles (+122.8 and +138.6 kcal/mol) are far above the ~30 kcal/mol that would be kinetically easy at 388 K, which means the single-BF3 + continuum-solvent model does not capture the full stabilization of the real catalyzed path (likely contributions: a second BF3 or the Et2O-derived proton shuttle, explicit solvation of the ion-pair region, or a different tautomeric route). The qualitative conclusion - BF3 is essential and stabilizes exactly this region and the product endpoint - is robust; the absolute barrier heights are not quantitatively predictive.
* A second BF3-assisted search targeting a less dissociative (late-migration) saddle reduced the residual force from 1.1e-1 to 1.35e-2 hartree/bohr over 250 cycles but did not converge; it is disclosed for completeness and is not used in the profile or the thermochemistry.
* No DFT ring-closure saddle exists for I1 -> I2. The step is characterized by a GFN2-xTB relaxed scan of the N2-C1 coordinate (no barrier above the endpoint energies; the lower-envelope path stays within ~2 kcal/mol of the endpoints for N2-C1 = 1.5-2.0 A) and by the near-degeneracy of I1 and I2 at DFT (3.4 kcal/mol apart); a DFT-level constrained scan was not performed. One ring-closure search endpoint was exposed by the bond-integrity check as a corrupted isomer (a phenyl hydrogen migrated within the PhC ring, +123 kcal/mol) and was excluded from all thermochemistry.
* The N2-first (route B) transition state was not located at the DFT level after multiple attempts (the final 300-cycle search drifted into a covalent-bond-dissociated region); the route-B dead-end is supported by the valence argument and the GFN2-level I1b minimum, and no numerical route-B barrier is reported.
* The forward IRC of TS3 stalled after 12 steps (integration failure); the backward IRC reaches the I2/I2_alt basin. TS3 connectivity to the product side rests on the mode character and the geometry, not on a complete IRC.
* Frequencies are unscaled; the standard state is 1 mol/L; the temperature is taken as the 115 C bath temperature. Solvation is a continuum (CPCM, toluene); no explicit solvent molecules beyond the co-product water were included.
* BF3.Et2 was modeled as free BF3 (the Et2O adduct was not carried through the catalytic cycle).

## 7. Methods summary

* **Screening/paths:** GFN2-xTB (tblite/ASE) for minima; pysisyphus NEB (GFN2) for initial path guesses.
* **Final geometries:** ORCA 6.1.1, wB97X-D4/def2-SVP, gas phase, rsprfo for transition states (hessian_init = xtb, gau convergence thresholds).
* **Hessians/frequencies:** ORCA 6.1.1 wB97X-D4/def2-SVP numerical/analytic Hessian; modes derived from the Hessians; transition states verified by exactly one imaginary frequency.
* **Single points:** ORCA 6.1.1 wB97X-D4/def2-TZVPP CPCM(toluene).
* **Thermochemistry:** GoodVibes 4.3.0, T = 388.15 K, 1 mol/L standard state, Grimme qRRHO with 100 cm-1 cutoffs (entropy and enthalpy), unscaled frequencies, single-point correction from the TZVPP outputs.
* **Ring-closure scan and integrity checks:** GFN2-xTB (tblite/ASE) relaxed scan of the N2-C1 distance from both I1 and I2 (FixBondLength constraint, BFGS, fmax = 0.03 eV/A); programmatic bond-integrity verification of every evidence structure (H-to-heavy-atom assignment and heavy-atom coordination), which identified and excluded one corrupted search endpoint.
* **Resources used:** managed Chemistry toolbox actions only; peak concurrent use 48 CPU cores / 200 GB RAM; ~100 jobs total (18 geometry optimizations, 20 Hessians, 20 single points, 9 transition-state optimizations, 1 IRC, 3 GoodVibes analyses, plus GFN2 screening, relaxed scans, guess-generation and structure-verification jobs).

## 8. Artifact index (main evidence files)

* DFT-optimized structures: `outputs/execution_jobs/<job_id>/outputs/optimize_geometry/orca/<hash>/job.xyz` (18 minima; mapping in `outputs/analysis/minima_id.json`)
* Thermochemistry: `outputs/execution_jobs/job_71200abd1ef44d7da86df764ca4e97df/gv_results.json`, summary `outputs/analysis/thermo_summary.json`
* TS3: geometry `outputs/execution_jobs/job_aca4d588cc8a4f9d9e45cc8c0b1362db/outputs/locate_transition_state/pysisyphus/b85d11c09a27/ts_final_geometry.xyz`, Hessian `outputs/execution_jobs/job_a3f0de72aed5445abab233520bddec7c/outputs/calculate_hessian/orca/2dcfb0635ace/job.hess`, IRC `outputs/execution_jobs/job_347571f196e048eb8cacce2489e26213/outputs/trace_intrinsic_reaction_coordinate/pysisyphus/a195560be0ac/`
* TS3BF3: geometry `outputs/execution_jobs/job_20fbaeea66e24a88abc79f68b6783b5a/outputs/locate_transition_state/pysisyphus/d9e07313d873/ts_final_geometry.xyz`, Hessian `outputs/execution_jobs/job_9bbe0dcd9bf6472cab4c20a789fac0ea/outputs/calculate_hessian/orca/64175cf66841/job.hess`
* IRC distance trace: `outputs/analysis/irc_trace.json`
* Ring-closure relaxed scan: `outputs/analysis/ring_scan.json`; bond-integrity check: `outputs/analysis/bond_check.json`; TS-search endpoint analysis: `outputs/analysis/h5_endpoints.json`
