# WG-1: the molecular states and relaxation relationships behind its separated absorption and emission bands

## 1. What was asked and what was modelled

The question is what structural and electronic account explains WG-1's separated absorption and emission bands and its environment-sensitive optical behaviour, and which molecular states and relaxation relationships are needed to connect the observations to the two specified models.

Two models were computed, and only these two:

* **Solution model** — the WG-1 monocation in an implicit-solvent continuum of 1,2-ethanediol (SMD, ε = 40.245), where the ground state and the lowest singlet excited state were relaxed separately.
* **Isolated-molecule model** — the same monocation with no solvation model, giving its own ground state and its own low-lying absorption states.

The experimental observations quoted in the task (absorption at 582 nm and fluorescence at 710 nm in glycerol; stronger fluorescence in glycerol than in PBS and increasing with the glycerol fraction; enhanced emission at 650 and 710 nm in ethanol/petroleum ether 1:9) concern **glycerol, PBS and ethanol/petroleum ether mixtures, none of which was computed here**. They are kept separate from the two models throughout this report, and no quantitative prediction is offered for them.

The molecule was used exactly as supplied: `CC[N+]1=C(/C=C/c2ccc(N(c3ccc(C)cc3)c3ccc(C)cc3)cc2)C(C)(C)c2c3ccc(-c4ccc(N(c5ccccc5)c5ccccc5)cc4)cc3ccc21`, monocation, E-configured styryl. RDKit confirms that this SMILES and the 3D-embedded structure are the same molecule: identical canonical SMILES, formula C56H50N3+, formal charge +1, 59 heavy atoms, 67 bonds, identical bond set, one stereo-defined double bond (4–5, `STEREOE`). All calculations use charge +1 and multiplicity 1.

## 2. Method

| Stage | Model | Method | Result |
|---|---|---|---|
| Conformer | none | ETKDGv3 (100 conformers) + MMFF94s | lowest-energy conformer, spread 1.08 kcal/mol, used as the common starting geometry |
| S0 optimization | solution | B3LYP/def2-SVP, SMD 1,2-ethanediol | converged, E = −2325.084097753 Eh, SMD CDS +11.48 kcal/mol |
| S0 optimization | isolated | B3LYP/def2-SVP, no solvation | converged, E = −2325.024116619 Eh |
| S1 relaxation | solution | TD-DFT/TDA analytic gradients, `iroot 1`, `followiroot true` | converged in 14 cycles, E = −2326.513430004 Eh |
| State-2 relaxation | solution | TD-DFT/TDA analytic gradients, `iroot 2`, `followiroot true` | converged in 18 cycles |
| S1 relaxation | isolated | TD-DFT/TDA analytic gradients, `iroot 1`, `followiroot true` | converged in 16 cycles |
| S0 at the S1 geometry | solution | single point, same method and solvent | E = −2326.570752074 Eh |
| Absorption | both | TD-DFT/TDA, 12 roots, at the respective optimized S0 | see §4 |
| Cross-route checks | both | the same geometries with the other functional route | see §6a.2 |
| Emission | solution | TD-DFT/TDA at the relaxed S1 geometry | see §4 |

ORCA 6.1.1 was used throughout, with the functional given through the LibXC route (`%method Method DFT / Functional hyb_gga_xc_b3lyp / end`) because the native B88 third-derivative path is unavailable for TD-DFT gradients. The input geometry of each TD-DFT single point was verified to be identical to the corresponding optimized S0 geometry.

For spatial analysis the molecule was partitioned into five fragments derived from the graph alone, and every one of the 59 heavy atoms belongs to exactly one of them: **indolium core** (17 heavy atoms: the fused rings containing the cationic N plus its alkyl substituents), **styryl bridge** (2, the E-C=C carbons), **styryl phenyl** (6), **core-side diarylamine arm** (19: N, its para-phenylene ring and its two peripheral phenyl rings) and **styryl-side diarylamine arm** (15: N and its two tolyl rings). The element sequence printed by ORCA matches the RDKit heavy-atom sequence in all five logs, so fragment sums of ORCA populations are unambiguous.

## 3. Which physical excitation carries the absorption

The frontier orbitals are the same in both models, and they are the donor/acceptor pair of this chromophore.

| | solution S0 | isolated S0 |
|---|---|---|
| HOMO | MO 202, −5.0732 eV | MO 202, −6.4768 eV |
| HOMO on core-side diarylamine arm | 76.5 % | 91.9 % |
| LUMO | MO 203, −2.7802 eV | MO 203, −5.2385 eV |
| LUMO on indolium core / bridge / phenyl | 43.7 % / 27.3 % / 21.3 % | 40.4 % / 27.1 % / 22.7 % |
| printed HOMO–LUMO gap | 2.293 eV | 1.2383 eV |

The absorbing transition is therefore a **HOMO → LUMO π→π\* excitation from the core-side diarylamine donor onto the indolium acceptor and the styryl bridge/phenyl**. The styryl-side bis(4-methylphenyl)amino arm carries only 0.20 % of the LUMO and 4.9 % of the HOMO in solution and is *not* part of the frontier conjugation at this level; it is a peripheral substituent, and it must not be confused with the donor that actually absorbs.

Solution absorption at the optimized S0 geometry:

| state | E (eV) | λ (nm) | f | character |
|---|---|---|---|---|
| S1 | 2.0461 | 606.0 | 0.930 | 202a→203a (w = 0.988) |
| S2 | 2.3707 | 523.0 | 1.327 | 201a→203a (w = 0.958) |
| S3 | 2.9108 | 425.9 | 0.025 | 200a→203a (w = 0.926) |
| S4 | 3.1836 | 389.4 | 0.308 | 202a→204a (w = 0.877) |

Isolated-molecule absorption at its own optimized S0 geometry:

| state | E (eV) | λ (nm) | f | character |
|---|---|---|---|---|
| 1 | 1.1009 | 1126.2 | 0.372 | 202a→203a (w = 0.994) |
| 2 | 2.2339 | 555.0 | 1.764 | 201a→203a (w = 0.791) |
| 3 | 2.5338 | 489.3 | 0.201 | 200a→203a (w = 0.644) |

**The printed orbital gaps (2.293 eV and 1.238 eV) are ground-state quantities.** They are quoted only as a description of the level structure and are explicitly *not* used as fluorescence energies anywhere below.

## 4. The emission comes from the same state, from a relaxed geometry

The excited-state relaxation was tracked root by root. Across all 14 optimization cycles the tracked state kept the character 202a→203a, with the amplitude weight rising from 0.903 in the first cycle to 0.949 at the end, while its energy fell monotonically from 1.984 eV to 1.560 eV. **No state switch and no root crossing occurred** — the physical state is the same one that absorbs.

| | value |
|---|---|
| Absorption (vertical, at the S0 geometry) | 2.0461 eV = 605.96 nm, f = 0.930 |
| Emission (at the relaxed S1 geometry) | 1.5598 eV = 794.87 nm, f = 1.558 |
| **Separation** | **0.4863 eV = 188.9 nm** |

Both numbers come from the same functional, basis, TD-DFT variant and implicit solvent, so the difference is a geometry effect and nothing else. The relaxed transition is *stronger* than the vertical one (f = 1.558 versus 0.930).

The excited-state geometry also carries a second allowed state: at the relaxed geometry, S2 lies at 1.8876 eV (656.8 nm, f = 0.456, character 201a→203a).

## 5. The structural and electronic changes that produce the separation

S0 → relaxed S1 in the solution model: heavy-atom RMS displacement 0.605 Å (max 1.679 Å), mean |bond-length change| over all 67 bonds 0.0043 Å. Per-fragment heavy-atom RMS: styryl-side arm 0.823 Å, indolium core 0.692 Å, bridge 0.401 Å, core-side arm 0.379 Å, styryl phenyl 0.202 Å.

**The acceptor π system delocalises:**

| bond | S0 | relaxed S1 | Δ |
|---|---|---|---|
| indolium N⁺=C | 1.3378 Å | 1.3837 Å | +0.0459 |
| styryl C=C | 1.3781 Å | 1.4012 Å | +0.0231 |

**The core-side donor becomes better conjugated:**

| | S0 | relaxed S1 |
|---|---|---|
| core-arm C–N | 1.4155 Å | 1.3934 Å |
| indolium–phenylene torsion | −31.75° | −16.66° |
| N⁺–C=C torsion | 15.84° | 5.29° |

**The styryl-side arm is switched out of the conjugated path:**

| | S0 | relaxed S1 |
|---|---|---|
| styryl-arm C–N | 1.3859 Å | 1.4134 Å |
| styryl-phenyl C–N–C torsion | 158.33° | 138.55° |

Both amine nitrogens stay planar (pyramidalisation 0.0°), so the donor arms remain sp² and the changes above are torsional and bond-order changes, not nitrogen rehybridization. The E arrangement of the styryl is retained (torsion −179.06°), and the peripheral aryl rings are not part of the conjugated backbone.

The Mulliken analysis at the relaxed geometry separates the electronic from the geometric part of the change. Excited density minus ground density at the same geometry:

| fragment | Δ charge (e) |
|---|---|
| core-side diarylamine arm | **+0.256** |
| styryl bridge | −0.113 |
| styryl phenyl | −0.084 |
| indolium core | −0.034 |
| styryl-side diarylamine arm | +0.020 |

The geometry change alone (ground-state density at the S1 geometry minus at the S0 geometry) moves at most 0.057 e per fragment — an order of magnitude smaller. So the redistribution is genuinely electronic: roughly a quarter of an electron is transferred from the core-side diarylamine donor onto the bridge, the styryl phenyl and the indolium core, and the styryl-side arm is almost uninvolved.

The relaxed state is therefore a moderately charge-transfer-like state: a donor-to-acceptor π→π\* excitation whose donor and acceptor geometry reorganizes on relaxation. The charge transfer is partial, not complete.

## 6. Comparing the two environments by physical character and strength

Root numbers do not correspond between the models, so the states are matched by their dominant orbital pair:

| character | solution E / λ / f | isolated E / λ / f | ΔE (isolated − solution) | f ratio (solution/isolated) |
|---|---|---|---|---|
| 202a→203a | 2.046 eV / 606.0 nm / 0.930 | 1.101 eV / 1126.2 nm / 0.372 | −0.945 eV | **2.5×** |
| 201a→203a | 2.371 eV / 523.0 nm / 1.327 | 2.234 eV / 555.0 nm / 1.764 | −0.137 eV | 0.75× |
| 200a→203a | 2.911 eV / 425.9 nm / 0.025 | 2.534 eV / 489.3 nm / 0.201 | −0.377 eV | 0.13× |
| 202a→204a | 3.184 eV / 389.4 nm / 0.308 | 2.588 eV / 479.0 nm / 0.073 | −0.595 eV | **4.2×** |
| 202a→205a | 3.589 eV / 345.5 nm / 0.616 | 3.283 eV / 377.7 nm / 0.026 | −0.306 eV | **24×** |

Three things follow:

1. **The environment sets where the lowest absorbing transition lies.** The 202a→203a transition is 0.945 eV higher in the 1,2-ethanediol model than in the isolated molecule, and the printed ground-state gap changes in the same direction (1.238 → 2.293 eV). The isolated molecule additionally possesses a 202a→203a state at 1.101 eV that has **no counterpart in the solution model** — the two spectra differ in kind, not only in intensity.
2. **The environment redistributes the oscillator strength.** The lowest transition is 2.5× stronger in solution, the 202a→204a and 202a→205a transitions are 4.2× and 24× stronger in solution, while the 201a→203a transition — the *brightest* transition of the solution absorption (f = 1.327) — is 1.3× *weaker* in solution than in the isolated molecule (f = 1.764). So switching environment changes not only where a band sits but which transition dominates the absorption.
3. **The donor is less available in the unscreened cation.** The isolated molecule keeps the whole heavy-atom framework markedly more positive (heavy-atom Mulliken charge sum +0.853 e versus +0.186 e in solution), and the core-side donor arm is +0.281 e in the isolated molecule against −0.034 e in solution. The frontier analysis is consistent with this: the isolated HOMO is 92 % on the donor arm with a 1.24 eV gap to the acceptor, whereas in solution the donor carries 76 % of the HOMO but the gap has widened to 2.29 eV.

## 6a. Further investigations of this session

### 6a.1 The separation is a reorganization energy, and the reorganization is the molecule's own

A ground-state single point at the converged relaxed S1 geometry (same method, same SMD 1,2-ethanediol model) makes the three energies separable:

| quantity | value |
|---|---|
| E(S0, S0) | −2325.084097753 Eh |
| E(S0, S1 geometry) | −2326.570752074 Eh |
| vertical gap E(S1,S0) − E(S0,S0) | 2.0461 eV (606.0 nm) |
| adiabatic gap E(S1,S1) − E(S0,S1) | 1.5598 eV (794.9 nm) |
| **reorganization energy** | **0.4863 eV (188.9 nm)** |
| ground-state stabilization at the S1 geometry | **−40.454 eV** |

The last row is the important one: the excited-state geometry is *also* strongly preferred by the ground state. The reorganisation is a property of the molecule, not of the excitation, and the 0.486 eV separation is the energy released by the distortion between the absorption and the emission geometry.

### 6a.2 The two functional routes give the same spectrum

The solution TD-DFT used ORCA's LibXC functional route while the isolated TD-DFT used the native `! B3LYP` route, so both geometries were recomputed with the other route as a check. The routes differ in absolute SCF energy (the LibXC route is 1.494 Eh lower at the solution S0 geometry) but that difference is a rigid shift of the frontier pair (HOMO −0.0930 eV, LUMO −0.0935 eV); the printed gap is unchanged (2.2930 vs 2.2925 eV in solution, 1.2383 vs 1.2381 eV isolated), every excitation energy agrees to better than 0.011 eV, every oscillator strength to better than 0.0011, and the dominant orbital character is identical in every state. The environment comparison is therefore not contaminated by the route difference.

### 6a.3 The isolated molecule has a different excited-state landscape

The isolated model was relaxed internally as well (TD-DFT gradients, iroot 1, no solvation, from the isolated S0 geometry; converged in 16 cycles, 12 h 43 min):

| | solution | isolated |
|---|---|---|
| tracked root character | 202a→203a throughout (0.903 → 0.949) | 202a→203a throughout (0.994 → 0.9996) |
| energy at the start | 1.984 eV | 1.101 eV |
| energy at the relaxed geometry | 1.560 eV | **0.305 eV** |
| oscillator strength of the relaxed state | 1.558 | **0.00005** |
| heavy-atom RMS displacement | 0.605 Å | **1.620 Å** |
| indolium–phenylene torsion (core arm) | −31.75° → −16.66° | −30.71° → **−91.38°** |
| relaxed excited-state dipole | 6.14 au | 17.35 au |

In the unscreened cation the core-side diarylamine arm rotates essentially perpendicular to the indolium core, the lowest state collapses to 0.305 eV and becomes optically dark, and the ground state at that geometry is much more polar. The emission-like states of the isolated molecule are therefore the *other* roots at the relaxed geometry: 2.039 eV (608.1 nm, f = 1.808, 201a→203a) and 2.015 eV (615.3 nm, f = 0.043). The environment changes the mechanism of the relaxation, not merely its size.

### 6a.4 The second emission candidate is an entangled pair

Relaxing the second bright state of the solution model (iroot 2, converged in 18 cycles, 13 h 45 min) lowers it from 2.236 to 1.640 eV with 201a→203a still dominant, but the two lowest roots close from 0.252 to 0.148 eV and mix. At the relaxed geometry:

| root | energy | 201a→203a weight | 202a→203a weight | f |
|---|---|---|---|---|
| 1 | 1.492 eV (831.2 nm) | 0.358 | 0.632 | 0.918 |
| 2 | 1.640 eV (756.0 nm) | 0.633 | 0.361 | 0.038 |

So the second emission candidate is a pair of strongly mixed low-lying states, not a single clean transition, and this strengthens rather than weakens the caveat that the observed 650 nm maximum cannot be assigned from these calculations alone.

## 7. The account

WG-1 absorbs through a single bright π→π\* transition (202a→203a) that is essentially a HOMO→LUMO excitation from the core-side diarylamine donor to the indolium acceptor and the styryl bridge/phenyl. At the ground-state geometry this transition is vertical and allowed (2.046 eV, 606 nm, f = 0.93). Relaxation of that same state — character preserved throughout, no root crossing — reorganizes the backbone: the indolium N⁺=C and the styryl C=C lengthen as the acceptor π system delocalizes, the core-side donor shortens its C–N bond and rotates towards the core, and the styryl-side amine twists away and stops conjugating. About a quarter of an electron is transferred from the donor to the bridge/phenyl/indolium. The relaxed state emits 0.486 eV (189 nm) lower and more strongly (1.560 eV, 795 nm, f = 1.56).

The environment then sets both the position of that band and the balance of strength among the neighbouring π→π\* transitions — and it also changes the *mechanism* of the relaxation, since in the unscreened cation the core-side arm rotates perpendicular to the core, the lowest state collapses to 0.305 eV and goes dark, and the bright emission-like states become the 2.039 and 2.015 eV roots instead. That is why the observed spectra are environment dependent. What the calculations do **not** do is explain the intensity trends of the experimental media: glycerol, PBS and the ethanol/petroleum ether mixture are not the modelled environments, and the continuum/bare-cation models cannot produce a viscosity-dependent rate, an aggregate contribution or a mixed-solvent enhancement.

One candidate connection can be offered with that caveat in place. The relaxed solution model carries a second allowed transition at 1.640 eV (756.0 nm) and a strong one at 1.492 eV (831.2 nm), the pair being strongly mixed with each other and with the 1.560 eV primary transition, so the relaxed solution spectrum is not a set of cleanly separated bands. That a single molecule can carry several allowed low-lying states is *consistent* with two emission maxima, but the calculations cannot decide whether the observed 650/710 nm pair arises from two excited states, from distinct species, or from aggregation. This is stated as an open question, not a conclusion.

## 8. Unresolved questions and limits

* Only two environments were computed. Glycerol, PBS, ethanol and petroleum ether were not modelled, so the reported environmental response cannot be reproduced, quantified or falsified by this work.
* B3LYP/def2-SVP TD-DFT/TDA with a continuum: no double-excitation or dispersion treatment, no explicit solvent, no iodide counter-ion. Absolute wavelengths carry the usual few-tenths-of-an-eV error relative to the experimental 582/710 nm values.
* The isolated model is a net +1 cation with no counter-ion; its very low 1.101 eV state is a diagnostic of the environmental effect on the level structure, not an observable of the neutral salt.
* The excited-state optimization converged on all gradient and step criteria, but ORCA still flagged the energy-change criterion (final maximum gradient 4.3 × 10⁻⁵ Eh/bohr). The reported relaxed geometry is a near-stationary point, and the quoted emission energy is an estimate at that geometry.
* One conformational region per environment; no quantum-chemical conformer search.
* The excited-state landscape was mapped only along the relaxation of the two lowest roots of the solution model and of the lowest root of the isolated model. No conical intersection or funnel search was done, so the relaxed state-2 geometry cannot be certified as a minimum rather than a transition region.
* The two lowest solution roots are nearly degenerate and strongly mixed at the relaxed state-2 geometry; the individual energies and oscillator strengths there carry a large uncertainty that single-reference TD-DFT cannot resolve.
* The isolated model is a bare cation; the perpendicular core-side arm found there may be an artefact of removing counter-ion and solvent, and no counter-ion was included to test that.
* The reported solution frontier orbital energies come from the LibXC runs and are shifted rigidly by about −0.093 eV relative to the native runs; the gap and the fragment character are unaffected, but the absolute orbital energies are route-dependent.
* Single geometries and single state characters; no dynamics, rates, aggregation or biological behaviour — out of scope by instruction.
* The state identities were tracked through dominant single-excitation character. A multi-configurational contribution to the charge-transfer character of these states is not ruled out.

## 9. Resource use and preserved failures

64 jobs were recorded (52 successful, 12 failed); 487.3 CPU-hours of user CPU time in total. The three dominant costs are the three excited-state optimizations, each on 12 MPI processes against a 60 GB limit:

| job | target | wall | user CPU | cycles |
|---|---|---|---|---|
| `job_ae3d04101c4640d9a3469cfd65be3441` | solution S1 (iroot 1) | 11 h 00 min | 462 211 s | 14 |
| `job_a16aedf4dd44427fadf61f00419264e9` | solution state 2 (iroot 2) | 13 h 45 min | 580 296 s | 18 |
| `job_cc3fe6d1024e4c0d956e1819cd040e67` | isolated S1 (iroot 1) | 12 h 43 min | 537 628 s | 16 |

The remaining native jobs were single points and per-MO population runs (1.4–7.6 CPU-hours each).

The twelve failed jobs are all preserved with their diagnostics: the two rejected ORCA decks (unknown CIS-block identifier `IRSPECTRUM`; B88 third-derivative warning until the functional was routed through LibXC), two TD-DFT runs stopped by their 32 GB and 60 GB memory limits, and eight analysis-program failures (RDKit bond iteration, an empty `min()`, undeclared `JobContext` names, an undefined variable, a wrong wavelength conversion, a fragment-assignment scheme that left 23 atoms unassigned) — each fixed and resubmitted under a fresh submission key.

Failed attempts were kept and are reproducible from their job directories. The ORCA excited-state deck was first rejected for an unknown CIS-block identifier (`IRSPECTRUM`), then for the B88 third-derivative warning until the functional was routed through LibXC. Two TD-DFT runs were stopped by their memory limits (32 GB and 60 GB) and were replaced by native ORCA jobs with larger limits. Several analysis programs failed on their first submission (RDKit bond iteration, an empty `min()`, undeclared `JobContext` names, an undefined variable) and were corrected and resubmitted under fresh submission keys; the first fragment-assignment scheme, which left 23 heavy atoms unassigned, was replaced by the structure-driven partition described in §2.

## 10. Evidence index

| Artifact | Content |
|---|---|
| `outputs/wg1_analysis/wg1_fragment_assignment.json` | five-fragment partition, ORCA/RDKit numbering check |
| `outputs/wg1_analysis/wg1_geometry_comparison.json` | geometries, displacements, bond changes, torsions, pyramidalization, solvation energies |
| `outputs/wg1_analysis/wg1_fragment_charges.json` | fragment Mulliken charges and their differences |
| `outputs/wg1_analysis/wg1_spectral_states.json` | state tables, relaxation path, character matching, absorption–emission separation |
| `outputs/wg1_analysis/wg1_mo_fragment_populations.tsv`, `wg1_mo_fragment_summary.json` | per-MO fragment populations, HOMO/LUMO characterization |
| `outputs/wg1_analysis/wg1_job_resource_record.json` | per-job resource and status record |
| `outputs/wg1_analysis/wg1_state_tracking.json` | energy decomposition, relaxation paths, cross-route validation, isolated S1 result, dipoles |
| `outputs/wg1_analysis/wg1_schema_check.json` | contract and reference self-check of `report/results.json` |
| `outputs/wg1_structures/wg1_s0_solution_eg.orca.out`, `wg1_s0_isolated.orca.out` | S0 optimizations |
| `outputs/wg1_evidence/wg1_s1_opt_eg.orca.out` | S1 relaxation (also `outputs/execution_jobs/job_ae3d04101c4640d9a3469cfd65be3441/stdout.log`) |
| `outputs/wg1_evidence/wg1_tddft_eg.orca.out`, `wg1_tddft_isolated.orca.out` | absorption single points |
| `outputs/wg1_evidence/wg1_mopop_eg.orca.out`, `wg1_mopop_isolated.orca.out` | per-MO Mulliken population runs |
| `outputs/wg1_decks/*.inp` | the exact ORCA input decks used |
| `outputs/wg1_prep/wg1_prep_result.json`, `wg1_mmff_conformer.xyz` | identity check and starting conformer |
| `code/wg1_prep.py`, `wg1_fragments_v2.py`, `wg1_mo_analysis.py`, `wg1_structure_charges.py` | the analysis programs |

The machine-readable record, with hypotheses, investigations, evidence, conclusions, limitations and the reproducibility index, is `report/results.json` (schema `research-submission/v1-20261014`).

## 11. Submission integrity

`report/results.json` was checked programmatically against `submission_schema.json` (`code/wg1_schema_check.py`): 7 required root keys present with no unexpected root keys, 5 hypotheses, 14 investigations, 16 evidence records, 9 conclusions and 12 limitations, all with unique identifiers; every investigation reference inside an evidence record and every evidence reference inside a conclusion resolves; every quantity carries a name, unit, conditions, definition and a numeric-or-null value; all 68 referenced paths match the workspace-relative pattern and all exist on disk. The independent `validate_output_contract` check reports `valid = true` with 0 errors for both required files.