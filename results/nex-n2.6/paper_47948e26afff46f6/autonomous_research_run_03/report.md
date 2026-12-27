# Local N/O bond-formation competition in the reaction of quinoxalin-2(1H)-one with methyl 2-diazo-2-phenylacetate

## Question

Under the experimental conditions (quinoxalin-2(1H)-one (A) 0.25 mmol + methyl 2-diazo-2-phenylacetate (B) 0.625 mmol in dichloromethane (2.5 mL), room temperature, air, 3 h, 40 W blue LED at 467 nm, no photocatalyst/additive), which candidate product connectivity is favored by the local bond-formation competition: P_N (N1-C bond, N-alkylated lactam) or P_O (O-C bond at the lactam oxygen, lactim ether)? The observed product identity is not supplied; this is a prediction from local free-energy barriers on a common reference.

## Common local precursor and models

Common local precursor: neutral quinoxalin-2(1H)-one (A, singlet lactam) + singlet carbene :C(Ph)CO2Me (the direct photolysis product of B after N2 extrusion). Both candidate channels are compared on this same precursor: the N-channel forms the N1-Ccarb bond first (TS ts_N1a, N1...C = 2.16 A); the O-channel forms the O1-Ccarb bond first (TS region at O1...C = 3.25 A from the relaxed scan).

Level of theory: omegaB97X-D3BJ/def2-SVP with SMD (dichloromethane), RIJCOSX, TightSCF for geometry optimization and frequencies; omegaB97X-D3BJ/def2-TZVP single points for the energy. Two-tier Gibbs free energies G = E(TZVP) + [G(SVP) - E(SVP)] at 298.15 K. Barriers are reported at both 1 atm and 1 M standard states (1 M = 1 atm value - RT ln(24.465) = -1.89 kcal/mol for these bimolecular steps).

## Key results

| quantity | value (kcal/mol) |
|---|---|
| dG(act) N1-C formation, ts_N1a (1 atm / 1 M) | 16.6 / 14.7 |
| dG(act) O1-C formation, scan maximum (1 atm / 1 M) | 11.0 / 9.1 |
| dG(O) - dG(N)  (negative = O favored) | -5.6 |
| electronic dE(act) N / O (TZVP) | 1.5 / -2.4 |
| G(P_N1) - G(P_O1) (negative = P_N stable) | -6.4 |
| O-ylide intermediate (vs A + carbene) | -12.8 |
| N-channel enol intermediate (vs A + carbene) | -33.7 |
| B -> carbene + N2 | 9.1 |
| carbene T - S gap | 2.5 |

## Answer

The local bond-formation competition favors the **O-connected product (P_O)**: the O1-C formation barrier is lower than the N1-C barrier by **5.6 kcal/mol** (dG(O) - dG(N), subtraction order O minus N; the sign is standard-state independent). Both barriers are small and dominated by the entropic cost of bimolecular association; electronically the O-attack maximum lies -2.4 kcal/mol below the separated fragments (TZVP), while the N-attack saddle lies 1.5 kcal/mol above them.

Thermodynamically, however, P_N is the more stable connectivity by 6.4 kcal/mol. The local model therefore predicts kinetic O-C bond formation with a thermodynamic preference for P_N; under the photochemical (effectively irreversible) conditions the initial connectivity distribution is expected to follow the formation barriers, while any reversible/rearranging regime would enrich P_N.

## Mechanistic picture and validation

- ts_N1a is a validated first-order saddle: exactly one imaginary frequency (280 cm-1), and an IRC run descends from it to the N1-Ccarb-bonded ylide region (monitored N1-C, N1-H, Ccarb-H distances).

- The O-channel relaxed scan (O1...Ccarb constrained 4.0 -> 3.1 A) rises from -6.4 to about -5.1 kcal/mol (SVP, vs separated fragments) at 3.2-3.3 A and then falls steeply; frequencies on the scan-maximum geometry give the entropic part of dG(act,O). The scan-optimized O-ylide minimum (O1-Ccarb = 1.444 A, N1-H intact, zero imaginary frequencies) lies -12.8 kcal/mol below the separated precursor.

- The N-channel ylide region relaxes to an enol (N1-Ccarb = 1.439 A with the N-H proton migrated to the ester oxygen), -33.7 kcal/mol below the separated precursor and ~50 kcal/mol below ts_N1a: after N-attack the system collapses decisively downhill, so bond formation (not proton transfer) is rate-limiting for the N-channel.

- Alternative models: triplet H-abstraction (targeted OptTS on the triplet surface) relaxes to a loose encounter complex without H transfer; direct N1 attack on the diazo carbon of B finds no bonded saddle; concerted N-H insertion collapses to the encounter complex (N1...Ccarb = 3.28 A). The singlet carbene lies -2.5 kcal/mol below the triplet (two-tier Gibbs), so the stepwise singlet ylide path governs.

## Scope and limitations

- The observed experimental product identity/yield is not supplied; the prediction is a local kinetic comparison plus thermodynamic context, not a full photochemical simulation.
- The O-attack transition state is very shallow; its free energy is a variational (scan-maximum) estimate and carries the largest numerical uncertainty in the comparison.
- Only one productive orientation per channel was fully characterized (the N1b and O1a scans stalled); other approach orientations could shift individual barriers by a few kcal/mol.
- Proton-transfer transition states connecting the ylide/enol intermediates to P_N and P_O were sought but are secondary to the formation comparison.
- No explicit solvent, no BSSE correction, single DFT functional; absolute association free energies carry ~2-4 kcal/mol method uncertainty (the N-attack electronic barrier changes sign between def2-SVP and def2-TZVP).
- Stereochemistry at the new stereocenter of the products is not addressed (substrate/products are achiral in the supplied data).

## Files

- results: `report/results.json` (this file's companion, schema `submission_schema.json`)
- geometries: `outputs/wave1_geoms/`, `outputs/wave2_geoms/`, `outputs/wave2b_geoms/`
- per-job logs: `outputs/execution_jobs/<job_id>/stdout.log` (see `evidence[].native_output` in results.json)
