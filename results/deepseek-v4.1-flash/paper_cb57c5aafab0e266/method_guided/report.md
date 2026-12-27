# Probe P: molecular and electronic basis of its bisulfite, peroxide and viscosity responses

## 1. Direct answer

Probe P is an N-benzyl-4-styrylquinolinium push-pull dye. Its visible absorption is a single intense intramolecular charge transfer from the pyran/aniline donor to the quinolinium acceptor, propagated through the planar E-styryl linker. Each of the three stimuli changes a different link in that same push-pull chain, which is why one qualitative descriptor covers all three responses but no single mechanism does.

- **Bisulfite** adds HSO3- across the styryl C34=C35 bond as a conjugate (1,4) addition. The dye(+1)/HSO3(-1) pair gives a net-neutral zwitterion (quinolinium N+, sulfonate SO3-). The C34-C35 bond goes from 1.381 A to 1.53-1.56 A and the linker twists out of plane (pyran-linker and linker-quinoline dihedrals 81 and 77 deg in the C35 isomer, -141 and 19 deg in the C34 isomer), so the donor-acceptor conjugation is physically broken. The 551 nm band disappears (in-window oscillator strength 1.167 -> 0.003 for the C34 isomer, -> 0.021 for the C35 isomer) and the strongest transition moves to 355-357 nm; the lowest state becomes a nearly complete charge transfer (CT 0.95-0.96) that is essentially dark. The new emitter is therefore far to the blue of the parent, consistent with a green channel.
- **Hydrogen peroxide** acts in two steps. Oxidation of the aryl boronate to phenol/phenoxide is optically almost silent (551.1 nm versus 551.3 nm), because B(pin) sits on the N-benzyl ring and is not part of the conjugation path. The step that matters is the phenoxide-driven N-benzyl 1,6-elimination, which releases a neutral N-unsubstituted quinoline: its main band is at 447.9 nm (-103 nm, +0.52 eV), it is brighter (f = 1.50) and its lowest state is much more localized (CT 0.27 versus 0.47). The co-product p-quinone methide absorbs nothing in 400-750 nm. This is the only response that changes the identity of the acceptor, which fits an orange channel.
- **Viscosity** needs no chemistry at all. The intact probe has two rotatable bonds along its conjugation path (pyran-linker, 7.7 deg; linker-quinoline, 12.1 deg) and one that is irrelevant to the band (amine-phenyl propeller). Freezing the pyran-linker bond at 45 deg barely moves the band (545.2 nm, f = 1.065); at 90 deg it blue-shifts to 467.3 nm and loses 84% of its intensity; freezing the linker-quinoline bond at 90 deg extinguishes the in-window intensity altogether (0.023 against 1.167). Twisting the amine to 90 deg changes nothing (550.7 nm, f = 1.182). The relaxed costs are 15.5, 57.7 and 51.7 kJ/mol - a shallow torsional potential, so glycerol can bias a thermal population toward the already-planar, strongly absorbing form. The red channel then follows from preserving the longest-wavelength emitter.

**How far one explanation reaches.** All three responses are governed by the same electronic descriptor - how well the pyran/aniline donor is coupled to the quinolinium acceptor, and how strong that acceptor is - so the ordering green (bisulfite adducts, bluest) < orange (neutral quinoline from the peroxide route) < red (intact probe held planar by glycerol) is a monotonic consequence of that descriptor. But the mechanisms are chemically different in kind: a new covalent adduct for bisulfite, removal of the acceptor and of the positive charge for peroxide, and pure conformational restriction for viscosity. A single electron-transfer step or a single frontier-orbital gap does not account for all three.

## 2. What was computed

### 2.1 Molecular models and bookkeeping

All species were built by textual substitution on the mapped SMILES in `data/molecules.json`, preserving every atom-map number, then embedded with RDKit ETKDGv3/MMFF94 (`code/build_species.py`, job `job_1eee883d5f374042afac5247cd61b9df`). Seven species: intact cation C55H50BN2O3+ (+1); two bisulfite adducts C55H51BN2O6S (0); phenol C49H39N2O2+ (+1); phenoxide C49H38N2O2 (0); released neutral quinoline C42H32N2O (0); p-quinone methide C7H6O (0). The mass balance of the elimination is exact: C49H38N2O2 = C42H32N2O + C7H6O.

For bisulfite the proton goes to the complementary linker carbon and the sulfonate to the attacked carbon in each regioisomer (C34-attacked and C35-attacked), so the two candidates differ only in regiochemistry, not in stoichiometry.

### 2.2 Electronic-structure methods

- Ground states: ORCA 6.1.1, r2SCAN-3c (def2-mTZVPP, gCP, D4) with CPCM(DMSO), TightSCF, DefGrid2, geometry optimisation (TightOpt; LooseOpt restarts for three oscillating cases).
- Vertical excited states: CAM-B3LYP/def2-SVP with def2/J, RIJCOSX, TDA, CPCM(DMSO) non-equilibrium linear response, 30 singlet roots, NTO analysis, Loewdin per-MO populations printed. 12 roots for the torsional series, 4 for the S1 relaxations.
- Torsional series: rigid fixed-torsion single points (r2SCAN-3c) and constrained relaxations (dihedral frozen with a `%geom Constraints` C entry), followed by 12-root TD-DFT.
- S1 relaxations: CAM-B3LYP TDA LooseOpt with IRoot 1 (equilibrium CPCM).

### 2.3 The main-band definition used everywhere

I(E) = sum_k f_k exp[-(E - E_k)^2 / (2 sigma^2)] evaluated on a 7001-point grid over the **400-750 nm** window, sigma = 0.20 eV (also 0.12 and 0.30 eV). The main band is the global maximum of I(E) inside the window; when that maximum lands on a window edge the species has no genuine in-window band and is flagged. Every species has 30 roots reaching 204-229 nm, i.e. well below the 400 nm boundary, and all lower weak states are retained (`outputs/final_tables.json`).

## 3. Key intermediate results

### 3.1 Main bands (sigma = 0.20 eV)

| species | charge | main band | dominant state | f | in-window sum f | shift vs P |
|---|---|---|---|---|---|---|
| intact probe P | +1 | 551.3 nm | S1 | 1.167 | 1.167 | - |
| phenol PhOH | +1 | 551.1 nm | S1 | 1.129 | 1.129 | -0.2 nm |
| phenoxide PhO | 0 | 527.3 nm | S1 | 1.400 | 1.401 | -24.0 nm |
| neutral quinoline Qnl | 0 | 447.9 nm | S1 | 1.503 | 1.503 | -103.4 nm |
| bisulfite adduct BS_C34 | 0 | no in-window maximum (edge) | S2 (357.2 nm) | 1.183 | 0.003 | undefined |
| bisulfite adduct BS_C35 | 0 | no in-window maximum (edge) | S3 (355.4 nm) | 0.764 | 0.021 | undefined |
| p-quinone methide QM | 0 | no state in window | S3 (252.3 nm) | 1.095 | 0.000 | undefined |

The positions are stable to the broadening: 551.3/551.3/550.9 nm for P, 551.1/551.1/550.7 for PhOH, 527.3/527.3/527.1 for PhO and 447.9/447.9/447.4 for Qnl at sigma = 0.12/0.20/0.30 eV. The C34 adduct is edge-flagged at all three sigma values; the C35 adduct only shows an interior maximum (489.3 nm) at the narrowest broadening.

### 3.2 Spatial electronic character

Fragment-resolved hole/electron populations of the dominant configurations (`outputs/final_tables.json`), with CT = 1 - sum_fragments min(hole, electron):

| species | state | nm | f | CT | character |
|---|---|---|---|---|---|
| P | S1 | 551.3 | 1.167 | 0.47 | pyran (24%) + amine phenyls (16%) + amine N (12%) -> quinoline (47%) + pyran (26%) + linker (16%) |
| PhOH | S1 | 551.1 | 1.129 | 0.47 | same as P, unchanged |
| PhO | S1 | 527.3 | 1.400 | 0.43 | same pyran -> quinoline transfer, slightly stronger |
| Qnl | S1 | 448.0 | 1.503 | 0.27 | much more localized (pyran 38% -> pyran 32% + quinoline 34%) |
| BS_C34 | S1 | 432.6 | 0.003 | 0.96 | almost complete transfer, dark |
| BS_C34 | S2 | 357.2 | 1.183 | 0.25 | localized pyran pi-pi*, the bright state |
| BS_C35 | S1 | 489.4 | 0.021 | 0.96 | almost complete transfer, dark |
| BS_C35 | S3 | 355.4 | 0.764 | 0.25 | localized pyran pi-pi*, the bright state |
| QM | any | <=358 | <=1.095 | 0.00 | fully localized on the small ring, no CT |

This is the crucial state-resolved evidence: S1 stops being the main band exactly where the chemistry breaks the donor-acceptor path, and the surviving bright transition is no longer a charge transfer but a localized ring excitation.

### 3.3 Geometry of the responses

| species | C34-C35 (A) | pyran-linker (deg) | linker-quinoline (deg) | quinoline/pyran fold (deg) |
|---|---|---|---|---|
| P_cation | 1.381 | 7.7 | 12.1 | 23.0 |
| BS_C34 | 1.531 | -140.6 | 18.7 | 71.7 |
| BS_C35 | 1.565 | 81.0 | 76.6 | 22.0 |
| PhOH | 1.377 | 1.3 | 0.3 | 3.7 |
| PhO | 1.377 | 178.3 | -7.6 | 6.3 |
| Qnl | 1.360 | -178.1 | -15.2 | 17.9 |

The N-C4 bond stays about 5.70-5.71 A in every species and the N-CNC sum stays 359.7-360.0 deg, so the diarylamine stays planar/trigonal in all cases - the amine is not the switch.

### 3.4 Torsional control (viscosity evidence)

| conformer | dihedral (deg) | relaxed cost (kJ/mol) | S1 (nm) | f(S1) | main band | in-window sum f |
|---|---|---|---|---|---|---|
| planar parent | 7.7 / 12.1 | 0 | 551.3 | 1.167 | 551.3 | 1.167 |
| pyran-linker 45 (relaxed) | 45.0 | 15.5 | 545.3 | 1.065 | 545.2 | 1.065 |
| pyran-linker 90 (relaxed) | 90.0 | 57.7 | 467.4 | 0.185 | 467.3 | 0.185 |
| pyran-linker 90 (rigid) | 90.0 | 87.1 | 574.3 | 0.019 | edge | 0.019 |
| linker-quinoline 90 (relaxed) | 90.0 | 51.7 | 456.4 | 0.023 | edge | 0.023 |
| amine-phenyl 90 (rigid) | 90.0 | n/a | 550.7 | 1.182 | 550.7 | 1.182 |

The 45 deg point shows the response is not all-or-nothing: a modest twist costs only 15.5 kJ/mol and barely changes the spectrum, while the 90 deg region both costs more and kills the band. That is exactly the shape needed for a thermally populated torsional distribution whose population shifts with microviscosity. The amine-phenyl rotation is the negative control: identical spectrum, so the styryl axis, not the propeller, is the rotor.

### 3.5 Indicative emission indicators (not converged, qualitative only)

| species | S1 at Franck-Condon | S1 at relaxed geometry | shift | converged? |
|---|---|---|---|---|
| P_cation | 607.8 nm | 676.6 nm (f 1.185) | -0.208 eV | no (7 cycles) |
| BS_C34 | 432.8 nm | 581.9 nm (f 0.000) | -0.734 eV | no (6 cycles) |
| PhO | 580.2 nm | 658.4 nm (f 1.434) | -0.254 eV | no (11 cycles) |
| Qnl | 480.2 nm | 599.5 nm (f 1.548) | -0.514 eV | yes |

These runs used equilibrium CPCM and three of four stopped before convergence, so the absolute numbers are not comparable with the vertical absorption table; they only show that every species emits to the red of its absorption and that the C34 adduct's lowest state stays dark after relaxation.

## 4. Scientific account, response by response

**Bisulfite (green).** Conjugate addition saturates the styryl bond and twists the two aryl systems apart. The parent's 551 nm charge-transfer band vanishes because there is no longer a conjugated donor-acceptor path; what remains is a localized pyran-centred absorption near 356 nm plus a dark, nearly complete charge-transfer state at 433-489 nm. The species therefore cannot emit where the parent emits; its bright state sits far to the blue, which is the molecular basis of a green channel. This holds for both regioisomers, so the optical conclusion does not depend on which carbon is attacked. Regiochemistry is not resolved: the C35 isomer is 22.8 kJ/mol lower in electronic energy, a weak static preference only.

**Peroxide (orange).** Boronate oxidation alone is a spectator transformation: B(pin) is a saturated substituent on the N-benzyl ring, off the conjugation path, and replacing it with OH changes the main band by 0.2 nm. The optically decisive event is the 1,6-elimination that removes the benzyl group from the quinolinium nitrogen. That does two things at once: it removes the formal positive charge and it converts the strong cationic acceptor into a neutral quinoline. The band moves 103 nm to the blue, becomes brighter and more localized, and the excited state relaxes much further (-0.51 eV), so the emission moves markedly relative to the intact probe. The co-product p-quinone methide is colourless in the visible window. This is the only one of the three responses that changes the identity of the acceptor, which is why it produces a distinct (orange) channel rather than merely attenuating the red one.

**Viscosity (red).** Nothing is made or broken. The probe already has a shallow torsional potential along its styryl conjugation path, with the planar form being both the most strongly absorbing (f = 1.167) and the one that survives to the longest wavelength. Glycerol restricts that rotation, shifting the population toward the planar form and suppressing the twisted, weakly absorbing conformers. The computed torsional costs (15.5-57.7 kJ/mol) and the collapse of intensity at 90 deg provide the structural and electronic basis for that interpretation. This is a static molecular account; it does not constitute a viscosity law or a kinetic model, and no non-radiative rate, lifetime or quantum yield was computed.

**Scope of a common explanation.** The shared element is the electronic descriptor - donor-acceptor coupling along the styryl path and the strength of the quinolinium acceptor. That descriptor orders the three responses consistently (bisulfite destroys the coupling and blue-shifts most; peroxide removes the acceptor and blue-shifts moderately; viscosity only modulates the coupling and preserves the longest-wavelength form). The shared element is not a shared mechanism: three chemically distinct perturbations act on one chromophore.

## 5. Assumptions and limitations

1. Bromide is omitted; the dye is an isolated cation (or neutral molecule) in a polarisable continuum, i.e. an implicit solvent-separated ion pair.
2. The experiments are pH 7.4 PBS with 50% DMSO, but the calculations use CPCM with one DMSO dielectric. Buffer ions, explicit water, the mixed dielectric and pH speciation (HSO3- versus SO3(2-), phenol versus phenoxide) are assumptions, not results.
3. All energies are electronic, without ZPE or thermal correction. No frequencies were computed, so structures are gradient-stationary but not classified as minima. Total energies are compared only within one composition, never as reaction free energies, and no barrier or rate is derived.
4. All ground-state geometries converged by gradient criterion, but no vibrational frequencies were computed, so none is certified as a minimum and no ZPE or thermal correction is included. The C35-vs-C34 preference (22.8 kJ/mol) is a static electronic difference only, with no barrier computed and no regiochemical assignment drawn from it.
5. Vertical absorption only: TDA, CAM-B3LYP/def2-SVP, 30 roots, linear-response CPCM; no vibronics, no triplets, no spin-orbit. The 0.20 eV broadening is a declared convention, checked at 0.12 and 0.30 eV.
6. The S1 relaxations are indicative: three of four unconverged, equilibrium CPCM regime, not comparable in absolute wavelength with the vertical table, and not used for any rate or yield.
7. Rigid single points at large angles carry geometric artefacts (180 deg linker-quinoline costs 201.6 kJ/mol); only constrained-relaxation costs are interpreted physically.
8. CT amounts depend on the fragment partition; the partition is documented in `outputs/final_tables.json` and the qualitative contrast (delocalized parent-like versus near-complete CT adduct states) is robust to it.
9. Band comparison uses summed oscillator strengths, not molar absorptivity; the observed channels are treated only as relative spectral regions.
10. Outside scope and not performed: reaction mechanisms/kinetics, quantum yields, lifetimes, electron-transfer rates, viscosity laws, excited-state torsional surfaces, trajectories, transition-state searches. No biological or therapeutic claim.

## 6. Reproducibility and resources

**Software.** ORCA 6.1.1 for all electronic structure; Python 3 + NumPy for all analysis (managed jobs only); RDKit for model construction and fixed-torsion generation.

**Settings.** Ground state r2SCAN-3c (def2-mTZVPP, gCP, D4) CPCM(DMSO), TightSCF, DefGrid2, TightOpt (LooseOpt restarts noted). Excited states CAM-B3LYP/def2-SVP + def2/J, RIJCOSX, TDA, CPCM(DMSO), 30 roots (12 torsional, 4 S1). Main band = maximum of the 0.20 eV Gaussian envelope in 400-750 nm, edge-flagged. All computation was run as managed jobs; every native job directory is at `outputs/execution_jobs/<job_id>/`.

**Key artifacts.** Note that after the C35 bisulfite adduct finally converged (59 LooseOpt cycles, E = -3110.040302 Eh, 22.8 kJ/mol below the C34 isomer) its spectrum was recomputed on the converged minimum, so the values in `outputs/spectra_final.json` and `outputs/final_tables.json` for BS_C35 supersede the earlier intermediate-geometry numbers; `outputs/models/BS_C35_opt_final.xyz` is the geometry actually used. `report/results.json` (full structured record); `outputs/final_tables.json` (bands, character, shifts, torsion series, emission indicators); `outputs/spectra_final.json` (complete per-state spectra for all species); `outputs/torsion_table.json` and `outputs/torsion_energetics.json`; `outputs/geometry_table.json`; `outputs/s1_relaxation.json`; `outputs/models/P_species_models.json` (species, atom maps, labels) and the optimised geometries under `outputs/models/`; the ORCA input decks under `code/orca/` and the analysis programs under `code/`. The job-to-species mapping used for the final analysis is `research/jobmap_td_final.json`.

**Actual resource use (evaluator-recorded, all jobs).** 67 managed jobs: 55 success, 6 cancelled (three oscillating ground-state optimisations and four S1 relaxations stopped after the science they were meant to inform was settled), 6 failed analysis attempts that were repaired and re-run. Aggregate wall time about 52 h and about 310 CPU-hours across all jobs, with a peak single-process RSS of about 21.6 GB (the 30-root TD-DFT on the 116-atom bisulfite adducts). The largest single reservation was 8 cores / 33 GB per job; concurrency was capped by the 48-core, 200 GB task budget.
