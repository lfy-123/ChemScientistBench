# Which product family is kinetically favored from the N-allyl gem-difluoroenamine?

## Direct answer

**The bicyclic (azabicyclo[2.1.1]hexane) family is strongly kinetically favored.**

At the required comparison boundary (298.15 K, 1 M toluene reference, xTB-GFN2/ALPB(toluene) with harmonic thermochemistry):

| Route | Highest saddle (overall barrier, ΔG°‡) | kcal/mol |
|---|---|---|
| **Bicyclic** (stepwise polar [2+2]-type closure) | TS2, iminium → bicyclic ring closure | **12.7** (12.4 gas) |
| **Imine** (concerted aza-Claisen [3,3]) | 6-center sigmatropic TS | **29.1** (28.2 gas) |

ΔΔG‡(imine − bicyclic) ≈ **+16.4 kcal/mol** (gas: +15.8). At 298.15 K this corresponds to a predicted bicyclic:imine rate ratio of ~10^12; even at the 80 °C preparation temperature the ratio remains ~10^10. The bicyclic product is also the thermodynamic sink (ΔG°rxn ≈ −15.5 kcal/mol vs +3.0 kcal/mol for the imine), so no Curtin–Hammett scenario rescues the imine.

## Molecular identities and mapping

All species: C23H19F2N, neutral, singlet, 45 atoms. Atom indices below are 0-based in the substrate XYZ (`outputs/evidence/substrate_gfn2opt.xyz`, RDKit-derived order): F0, **C1 (CF2)**, F2, **C3 (C(Ph), enamine carbon)**, C4–C9 (Ph on C3), **N10**, C11–C16 (N-Ph), **C17 (CH2)**, **C18 (CH, allyl internal)**, **C19 (CH, allyl terminus)**, C20–C25 (cinnamyl Ph), H26–H44.

- **Bicyclic product** (`FC1(F)C2CN(Ph)C1(Ph)C2Ph`, azabicyclo[2.1.1]hexane): bridgeheads = C3 and C18; bridges = C1 (CF2), N10–C17, C19(Ph). Net change vs substrate: **two new σ bonds C18–C1 and C19–C3**; both π bonds (C1=C3, C18=C19) are saturated. This is a formal intramolecular [2+2] of the cinnamyl alkene across the gem-difluoroalkene.
- **Imine product** (`C=CC(Ph)C(F)(F)C(=NPh)Ph`): net change: **N10–C17 σ broken, C19–C1 σ formed**, π bonds shift to C3=N10 and C17=C18. This is the aza-Claisen ([3,3]-sigmatropic) rearrangement product.

## Action sequence, software, and parameters

| Stage | Action / software | Key parameters |
|---|---|---|
| 3D structures | `generate_3d_structure` (RDKit, ETKDG) | seed 42 (substrate), seed 7 (bicyclic) |
| Geometry optimization | `optimize_geometry` (xtb 6.7.1) | GFN2, normal level, charge 0, uhf 0 |
| Relaxed scans | `scan_reaction_coordinates` (pysisyphus 1.0.0) | bond scans, RFO optimizer, gau_loose, Fischer Hessian, ALPB(toluene) |
| TS searches | `locate_transition_state` (Sella 2.5.0, calculator=xtb GFN2) | internal coordinates, order-1 saddle, converged |
| Hessians / frequencies | `calculate_hessian` (xtb GFN2) + `derive_vibrational_modes` (internal_vibrations) | full exact Hessian |
| Thermochemistry | `derive_thermochemistry` (internal_thermochemistry) | 298.15 K, 101325 Pa, nonlinear, σ=1, spin 0, imaginary modes ignored |
| Solvation | native `xtb --alpb toluene` single points (submit_native_job) | GFN2, charge 0 |
| IRC validation | `trace_intrinsic_reaction_coordinate` (pysisyphus) | eulerpc, step 0.10–0.15 bohr·amu^½, hessian_init=calc |
| Analysis programs | `submit_analysis_program` (reaction runtime) | TS-guess builders, IRC h5 parser |

## Mechanistic findings (evidence)

### Bicyclic route: stepwise, polar, two TS + one intermediate

1. **TS1 — C18–C1 bond formation** (`outputs/evidence/ts_c18c1_form.xyz`, E = −71.2433 Eh gas): the internal allyl carbon C18 attacks the electrophilic CF2 carbon C1. Geometry: C18···C1 = 1.924 Å; both π bonds already weakened (C1=C3 1.399 Å, WBO 1.29 vs 1.64 in substrate; C18=C19 1.383 Å, WBO 1.44 vs 1.85). **Single imaginary mode −385.8 cm⁻¹.** IRC forward restores both π bonds → substrate; IRC backward breaks both π bonds → cyclized **iminium intermediate**. Electronic evidence: Mulliken charge on C1 = **+0.30** in the TS (vs +0.28 substrate), C18 ≈ −0.03; the forming C18–C1 Wiberg bond order is 0.43.
2. **Iminium intermediate** (`outputs/evidence/int_c18c1_opt.xyz`, E = −71.2480 Eh, +11.3 kcal/mol gas): 5-membered ring C1–C3–N10–C17–C18 with a developing C3=N10 iminium bond (1.372 Å); true minimum (no imaginary frequencies).
3. **TS2 — C19–C3 ring closure** (`outputs/evidence/ts_22_bicyclic_sella.xyz`, E = −71.2408 Eh gas): the allyl terminus C19 closes onto the iminium carbon C3, completing the bicyclo[2.1.1]hexane. C18–C1 already formed (1.529 Å), C19···C3 = 2.83 Å, C3=N10 partially consumed (1.368 Å). **Single imaginary mode −205.3 cm⁻¹.** IRC backward reaches the iminium intermediate; forward shows C19···C3 contracting (2.69→2.41 Å) toward the bicyclic product. A relaxed C19–C3 scan from the iminium (`outputs/evidence/scan_c19c3_from_iminium.json`) is downhill after a ≤2 kcal local maximum, and unconstrained optimization of its endpoint reproduces the bicyclic product (all ring bonds present, E within 0.12 kcal of the independently optimized bicyclic minimum).
4. **Bicyclic product** (`outputs/evidence/bicyclic_product_opt.xyz`, E = −71.3021 Eh, **−22.7 kcal/mol** gas electronic; −21.7 ALPB): true minimum (no imaginary frequencies), all six ring σ bonds WBO 0.90–0.98.

**Overall bicyclic barrier** = highest saddle on the route = TS2: **15.8 kcal/mol (gas electronic), 16.1 (ALPB electronic), 12.4 kcal/mol (gas ΔG°‡ 298 K), 12.7 kcal/mol (solvated ΔG°‡ 298 K)**.

### Imine route: concerted aza-Claisen, one high TS

- **TS-Claisen** (`outputs/evidence/ts_azaclaisen_sella.xyz`, E = −71.2153 Eh gas): 6-center [3,3] arrangement N10–C17–C18–C19–C1–C3. N10···C17 = 1.807 Å (breaking, WBO 0.52), C19···C1 = 1.753 Å (forming), C3–N10 = 1.348 Å (imine forming, WBO 1.31), C17–C18 = 1.392 Å (new C=C forming). **Single imaginary mode −452.0 cm⁻¹.** IRC forward returns to the substrate (N–C17 bond restored, π bonds intact); IRC backward proceeds to the imine (N10–C17 → 2.78 Å broken, C3=N10 → 1.265 Å, C19–C1 → 1.575 Å formed).
- **Imine product** (`outputs/evidence/imine_product_opt.xyz`, E = −71.2619 Eh, +2.6 kcal/mol gas): true minimum (no imaginary frequencies).

**Overall imine barrier**: **31.8 kcal/mol (gas electronic), 32.7 (ALPB electronic), 28.2 kcal/mol (gas ΔG°‡ 298 K), 29.1 kcal/mol (solvated ΔG°‡ 298 K)**.

## Electronic/bonding origin of the selectivity

1. **Polarity matching favors the stepwise polar route.** The gem-difluoroenamine is strongly polarized: the CF2 carbon C1 carries **+0.30 e** and the adjacent C3–N10 bond already has significant iminium character (WBO 1.08, N lone-pair donation). The cinnamyl alkene is a soft nucleophile at C18. A polar, asynchronous cyclization (TS1) exploits this built-in donor–acceptor alignment at low cost; the concerted [3,3] route cannot use this charge separation because it must move six atoms synchronously through a cyclic array with substantial aromatic-type π reorganization (the two original π bonds plus the N lone pair must all partially break at once, WBO evidence: N10–C17 0.52, C1–C3 1.13, C18–C19 1.21 at the TS).
2. **The iminium intermediate is a productive, low-lying trap.** After TS1, the zwitterion relaxes only 4.5 kcal to a 5-ring iminium (N⁺=C3). This intermediate is *pre-organized* for the second C–C bond: C19 is held near C3 by the 5-ring, so TS2 needs to close a short distance at a carbon that has *increased* electrophilicity (iminium). By contrast, the Claisen TS must pay the full ~29 kcal/mol of a pericyclic rearrangement in a single step.
3. **Fluorine's role.** The two F atoms keep C1 electron-poor (+0.30), making the CF2 terminus the acceptor of the polar cyclization; the same electron withdrawal strengthens the C3=N10 iminium character that drives the second ring closure. In the Claisen TS, in contrast, F withdrawal must be compensated while the C1=C3 π bond is being destroyed and a C19–C1 σ bond is being built at the fluorinated carbon — a high-strain, poorly matched event (TS charge on C1 rises to +0.32 with no compensating bond formation).
4. **Thermodynamics seals the outcome.** The bicyclic converts two π bonds into two σ bonds and a fused strain-tolerant ring (−15.5 kcal/mol ΔG°); the imine conserves the number of π bonds and is nearly thermoneutral (+3.0 kcal/mol). Under the thermal (80 °C, N2, toluene) conditions the kinetically opened iminium channel funnels irreversibly to the bicyclic.

## Stoichiometry and arithmetic

Both routes are unimolecular isomerizations with identical molecular inventory (no particles exchanged):

- bicyclic: C23H19F2N (enamine) → C23H19F2N (azabicyclo[2.1.1]hexane)
- imine: C23H19F2N (enamine) → C23H19F2N (Claisen imine)

Barrier arithmetic (solvated ΔG, 298.15 K, reference = substrate G):

- ΔG‡(bicyclic) = G(TS2) − G(substrate) = (−1930.806105 − (−1931.342241 + ΔG_solv(TS2)−ΔG_solv(substrate)))·23.0605 eV→kcal = **12.67 kcal/mol**
- ΔG‡(imine) = G(TS-Claisen) − G(substrate) = **29.06 kcal/mol**
- ΔΔG‡ = 29.06 − 12.67 = **16.39 kcal/mol**
- Rate ratio at 298.15 K: exp(16.39/0.5922) ≈ **10^12**; at 353.15 K: exp(16.39/0.7004) ≈ **10^10**.

Reaction energies: ΔG°(bicyclic) = −15.51 kcal/mol; ΔG°(imine) = +2.95 kcal/mol (solvated, 298.15 K).

## Limits of the model

- All stationary points were located with xTB-GFN2, a tight-binding method; absolute barriers carry multi-kcal/mol uncertainty, and the stepwise bicyclic route in particular can be biased by GFN2's tendency to overstabilize zwitterionic/polar intermediates. The ~16 kcal/mol gap is, however, far larger than expected method error, so the qualitative prediction (bicyclic favored) is robust.
- Thermochemistry used the ideal-gas (1 atm) harmonic standard state corrected to the 1 M toluene comparison boundary only through the ALPB solvation model; explicit solvent and conformational averaging (the substrate has several low-lying conformers) were not sampled.
- The E allyl geometry of the starting isomer was preserved throughout; no Z-isomer pathways or stereoisomeric TSs were enumerated separately (stereocentres are not encoded in the supplied connectivities).
- Extrapolation to experimental selectivity/yields assumes the supplied thermal model (no radical initiation, no impurities, no photochemistry). No identity-matched experimental rate or yield was used anywhere in this analysis, as required.

## Evidence paths

- Reaction profile summary: `outputs/evidence/reaction_profile_summary.json`
- Substrate: `outputs/evidence/substrate_gfn2opt.xyz`
- TS1: `outputs/evidence/ts_c18c1_form.xyz` (Hessian/frequencies: `outputs/execution_jobs/job_66da9529984743b4ba6859f9aeecc2c5/`)
- Iminium intermediate: `outputs/evidence/int_c18c1_opt.xyz` (`outputs/execution_jobs/job_4b7f5500038a432fac282d1c4199a101/`)
- TS2: `outputs/evidence/ts_22_bicyclic_sella.xyz` (`outputs/execution_jobs/job_800344f8887549908d6dca1042ebcbbd/`)
- TS-Claisen: `outputs/evidence/ts_azaclaisen_sella.xyz` (`outputs/execution_jobs/job_d90304d9b8b14705a27d1312f669932f/`)
- Bicyclic product: `outputs/evidence/bicyclic_product_opt.xyz` (`outputs/execution_jobs/job_03c2a7a58b16463289153bd59f36ab80/`)
- Imine product: `outputs/evidence/imine_product_opt.xyz` (`outputs/execution_jobs/job_fa29b14dca544153abd571cc34de04eb/`)
- C18–C1 relaxed scan from substrate: `outputs/evidence/scan_c18c1_from_substrate.json`
- C19–C3 relaxed scan from iminium: `outputs/evidence/scan_c19c3_from_iminium.json`
- IRC runs: `outputs/execution_jobs/job_db1337517fd842cf8c954def022d0fdf/` (TS1), `outputs/execution_jobs/job_7cad8151fa234447bdd52581227c8fd3/` (TS2 backward), `outputs/execution_jobs/job_76b29b8dc2664ba88a2ed70d1691c99f/` (TS-Claisen)
- Thermochemistry outputs: `outputs/execution_results/85ab12e15724ea524db87571c5bbaed5d8cb2cc6d040a8e0601ff45989f9837a.json` (substrate) and the batch noted in `outputs/reaction_profile_summary.json`
- ALPB toluene single points: `outputs/execution_jobs/job_1d5f607981ff4f74825dedefb9987748/` (+ 6 sibling native jobs)
