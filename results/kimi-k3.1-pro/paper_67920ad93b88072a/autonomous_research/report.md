# BF3·OEt2-enabled reaction of N-phenylbenzamidine with benzil

## Executive conclusion

The observed imidazolone is obtained by a net dehydration:

**N-phenylbenzamidine + benzil → tetraphenyl imidazolone + H2O**

The atom-balanced route supported by this work is a BF3-enabled condensation to a five-membered cyclic diol representation, followed by reorganization in which the benzil-derived central C–C bond is retained, one original carbonyl-carbon–phenyl bond is broken, that phenyl forms a bond to the adjacent benzil-derived carbon, and the other oxygen leaves as water. This assignment reconciles the product's quaternary C5 bearing two phenyl groups with its carbonyl C4 bearing no phenyl.

A nine-image GFN2-xTB/ALPB(toluene) NEB connects the supplied cyclic-adduct and mapped product/water-like structures and places its highest sampled region at image 2, **44.19 kcal mol−1 above the first NEB endpoint**. This is the highest-energy region supported by the mapped path calculation, **not a validated transition-state barrier, whole-reaction common-reference barrier, or rate-determining-step assignment**. The saddle search did not converge, the candidate lacks a chemically significant imaginary mode above 10 cm−1, and both IRC endpoint optimizations lead to product-like rather than reactant/product basins.

At the DFT level, separated product + water is stabilized relative to separated amidine + benzil by **21.31 kcal mol−1 electronically** and **15.48 kcal mol−1 in quasi-harmonic Gibbs energy at 388.15 K**. This establishes a thermodynamic driving force for the balanced endpoint, not a computed yield.

Experimentally, BF3 omission suppresses product formation; DMAP lowers yield from 64% to 30%; BHT leaves it nearly unchanged at 62%; and 4 Å molecular sieves raise it to 70%. Together with a short carbonyl-O–B distance in a GFN2 benzil–BF3 structure, these observations support a practical Lewis-acid activation role and are compatible with boron competition and water management. They do not establish a unique catalytic cycle or quantitative binding free energy.

## 1. Chemical identities and conventions

Reactants and product were taken from `data/system.json`:

- amidine: `N=C(Nc1ccccc1)c1ccccc1`, neutral, unspecified initial E/Z configuration;
- benzil: `O=C(c1ccccc1)C(=O)c1ccccc1`;
- observed product: `O=C1N(c2ccccc2)C(c2ccccc2)=NC1(c2ccccc2)c2ccccc2`.

All principal calculations use charge 0 and multiplicity 1 (neutral closed-shell singlet). The experimental conditions are 0.3 mmol of each reactant, 5 mol% BF3·OEt2, 2 mL toluene, aerobic high-pressure tube, 115 °C bath temperature, and 10 h. The thermochemical temperature is **388.15 K**, not an estimated internal reaction temperature.

Two atom-index conventions must not be mixed. The reaction inventory uses explicit map numbers. The optimized 53-atom cyclic/NEB structures use zero-based atom indices: N_imine 0, amidine-derived central C 1, central phenyl 2–7, N_anilino 8, N-phenyl 9–14, C_A 15/O_A 16/C_A-phenyl 17–22, C_B 23/O_B 24/C_B-phenyl 25–30, and hydrogens 31–52. Geometry diagnostics follow source atoms even when a bond changes. Old pre-AddHs labels with anilino N at index 2 are not applicable to these structures.

The cyclic adduct is represented by the neutral-overall zwitterionic connectivity

`[N-]1C(c2ccccc2)=[N+](c2ccccc2)C(O)(c2ccccc2)C1(O)c1ccccc1`,

formula C27H22N2O2. It is one resonance/connectivity representation, not a claim of independently measured charge separation.

## 2. Atom balance and required connectivity change

The explicit graph audit in `outputs/execution_jobs/job_371b9a2349db4ed297fb14460f57fd58/outputs/reaction_inventory.json` gives:

- left side: C27H22N2O2;
- right side, product + water: C27H22N2O2;
- balanced equation: C13H12N2 + C14H10O2 → C27H20N2O + H2O.

The correspondence is:

1. amidine central C2 → product C2 (map 2010);
2. anilino N3 → product N(Ph) adjacent to C4=O (map 2003);
3. imine N1 → the other ring N (map 2017);
4. benzil C_A/O_A (1002/1001) → product carbonyl C4/O (2002/2001);
5. benzil C_B (1009) → product C5 (2018);
6. C_A–C_B (1002–1009) → retained product C4–C5 (2002–2018);
7. original C_A–phenyl bond (1002–1003) is broken, and that phenyl bonds to C_B (2018–2019);
8. O_B (1010) supplies water oxygen, with the two hydroxyl hydrogens in the cyclic model supplying the two water hydrogens.

Thus a mechanism involving only central C–C cleavage, or only breaking C_A–phenyl without making C_B–phenyl, cannot produce the observed connectivity.

## 3. Mechanistic model

### 3.1 Activation and ring formation

A chemically plausible sequence is:

1. BF3 associates with a benzil carbonyl oxygen, making carbonyl addition/proton-transfer chemistry more accessible; ether dissociation or ligand exchange is available but not resolved here.
2. One amidine nitrogen attacks a benzil carbonyl carbon. Proton transfer converts the initially zwitterionic addition representation into hydroxy/amidine forms.
3. Formation of the second required N–C connection and proton reorganization gives the modeled cyclic diol. In the supported product assignment, anilino N is bonded to C_A and becomes N(Ph), while imine N is bonded to C_B.
4. Ring reorganization cleaves C_A–phenyl and forms C_B–phenyl while retaining C_A–C_B. C_A=O is restored and C_B–O_B is lost with transfer of two hydrogens to O_B, yielding product + water.
5. BF3 is regenerated functionally; its detailed ligand-exchange and proton-shuttle cycle remains unresolved.

This sequence is atom-balanced, but steps 1–3 are not a fully resolved elementary-step profile. The computational path evidence is strongest for the cyclic-to-product reorganization in step 4.

### 3.2 Which nitrogen attacks first?

The scans do not justify a definitive kinetic ranking. The imine-N + BF3 forward scan shows a local high region near N–C = 1.94 Å, 4.267 kcal mol−1 above its first point, followed by strong relaxation. Its reverse scan follows a different branch, demonstrating hysteresis. The anilino-N/no-BF3 scan is also nonmonotonic and includes large geometry reorganization. The complementary imine-N/no-BF3 and anilino-N/+BF3 scans stopped after one point.

Consequently, a local scan rise, a scan-minimum-relative maximum, or the energy of a later relaxed attack basin cannot be treated as an initial-attack barrier. Both N-first hypotheses remain possible. The final N assignment is established by the atom map and product connectivity, not by a proven first-attack preference.

### 3.3 Cyclic stereochemical alternatives

Four independently embedded CW/CCW facial hypotheses were examined. The GFN2 reference cyclic adduct is a minimum at that level: among 159 modes there are no imaginary components above 10 cm−1; the only imaginary entries are 0.021 and 0.019 cm−1, treated as numerical noise. Three candidates were refined at r2SCAN-3c/CPCM(toluene):

| Candidate | DFT electronic energy (hartree) | Relative energy (kcal mol−1) |
|---|---:|---:|
| stereo 3, CCW/CCW | −1301.820414829148 | 0.000 |
| stereo 2, CCW/CW | −1301.819421920913 | 0.623 |
| stereo 1, CW/CCW | −1301.817861850772 | 1.602 |

Stereo 0 and stereo 3 approach the same low GFN2 basin. These are candidate-basin comparisons, not facial attack barriers. They have not been frequency-checked at DFT level. Product C5 bears two identical phenyl groups, so these candidates do not predict an enantiomeric product ratio.

## 4. Cleavage/reorganization and path evidence

### 4.1 One-coordinate alternatives

From the cyclic candidate, central C_A–C_B extension from 1.55 to 2.50 Å raises energy by **35.62 kcal mol−1**. C_A–phenyl extension from 1.50 to 2.50 Å raises it by **76.29 kcal mol−1**. Neither profile has a maximum or demonstrates completed cleavage. Although central C–C extension is less costly in this restricted model, it is not productive for the observed product. The second scan also omits the essential compensating C_B–phenyl bond formation.

### 4.2 Correctly mapped NEB

The endpoint builder explicitly permutes all source heavy atoms except O_B into product coordinates, assigns hydrogens through their source heavy-atom parents, moves both hydroxyl hydrogens to O_B, and preserves the 53-atom source order. The independently optimized GFN2 product/water-like endpoint has:

| Contact | Distance (Å) |
|---|---:|
| C_A–C_B | 1.528 |
| C_B–migrated phenyl ipso | 1.522 |
| C_A–migrated phenyl ipso | 2.550 |
| C_B–O_B | 3.861 |
| O_B–H1 / O_B–H2 | 0.973 / 0.959 |

The converged NEB used nine images, IDPP interpolation, LBFGS, climbing image, `gau_loose`, and GFN2-xTB/ALPB(toluene); convergence occurred at cycle 61. Energies relative to the actual first NEB image are:

| Image | Relative energy (kcal mol−1) |
|---:|---:|
| 0 | 0.000 |
| 1 | 3.558 |
| 2 | **44.188** |
| 3 | 17.261 |
| 4 | 15.103 |
| 5 | 27.631 |
| 6 | 13.174 |
| 7 | 3.848 |
| 8 | 0.362 |

The calculation reports both endpoints consumed and `transition_state_validated: false`. NEB image energies are retained on this path's own reference and are not stitched to energies of independently optimized structures. A secondary high region occurs at image 5. The highest image does not, by itself, identify an elementary bond-change mode or a kinetic bottleneck.

### 4.3 Why the candidate is not a validated TS

The NEB-image-2 RSP-RFO search used an exact initial Hessian and `gau_loose` but did not converge within 100 cycles. An independent Hessian gives imaginary components 3.734, 0.0274, 0.0186, and 0.00875 cm−1. None exceeds 10 cm−1. More importantly, both IRC endpoint optimizations reached product/water-like structures with retained C_A–C_B and formed C_B–phenyl bonds; neither returned to the original cyclic reactant. Their GFN2 energies are −83.008283996141 and −83.008228734246 hartree.

Therefore the candidate fails convergence and reactant/product endpoint validation. It is not used to quote a TS energy, assign a rate-determining step, or claim a complete IRC connection.

## 5. BF3 role and experimental constraints

A GFN2 benzil–BF3 structure retains O_A–B = **1.373 Å**, with C_A=O_A 1.220 Å, C_B=O_B 1.254 Å, and C_A–C_B 1.534 Å. This is direct geometric evidence for a plausible close Lewis-acid/carbonyl interaction in the model, not a binding free energy or proof of the catalyst resting state.

New oriented ether–BF3, DMAP–BF3, and benzil–BF3 r2SCAN-3c/CPCM(toluene) optimizations all reached `partial_success` without convergence within 100 steps. Their last energies are retained in native records but cannot provide quantitative binding or competition energies.

The experimental observations constrain interpretation as follows:

| Experiment | Observation | Supported interpretation | Not established |
|---|---|---|---|
| Standard | 64% product | Reference outcome under supplied conditions | A calculated rate or yield |
| No BF3 reagent | starting materials recovered | Boron reagent enables observable turnover in practice | Which elementary step is accelerated |
| DMAP, 7 mol% | 30% product | Compatible with BF3 competition/sequestration or altered base chemistry | A measured BF3–DMAP binding free energy |
| BHT, 2 equiv | 62% product | A necessary BHT-sensitive radical chain is unlikely | Exclusion of every possible radical elementary step |
| 4 Å molecular sieves | 70% product | Compatible with beneficial water management | Quantitative adsorption or equilibrium shift; sieve amount is unspecified |

The best molecular description is therefore **Lewis-acid-enabled condensation/rearrangement with proton/water management**, not a uniquely resolved BF3 turnover cycle. BHT does not support a required radical-chain interpretation, and no spin-state or radical mechanism was established computationally.

## 6. Product-connectivity thermodynamics

The observed and N-site-swapped product isomers were independently optimized at r2SCAN-3c/CPCM(toluene). The observed structure lies **0.436 kcal mol−1** lower electronically (−1225.407096373848 versus −1225.406401753175 hartree). This small difference cannot by itself explain connectivity selection. The stronger mechanistic constraint is direct incorporation of the two amidine nitrogens together with the required phenyl migration. The alternative was not frequency-checked and no isomerization barrier was determined.

## 7. Balanced endpoint stabilization

All four species are separately optimized neutral singlets at r2SCAN-3c/CPCM(toluene). GoodVibes 4.3.0 supplies 388.15 K quasi-harmonic Gibbs energies using a 1 mol L−1 solution standard state, Grimme entropy and Head–Gordon enthalpy corrections with 100 cm−1 cutoffs, global free-rotor inertia, unit scale factors, and symmetry corrections.

| Species | Electronic energy (hartree) | QH Gibbs energy at 388.15 K (hartree) |
|---|---:|---:|
| amidine | −611.976653236661 | −611.8084264235907 |
| benzil | −689.820805476121 | −689.6754202758308 |
| product | −1225.407096373848 | −1225.0863221530415 |
| water | −76.424329395364 | −76.42219588959279 |

For (product + water) − (amidine + benzil):

- ΔE = **−21.31465 kcal mol−1**;
- ΔG_QH(388.15 K) = **−15.48150 kcal mol−1**.

Amidine, benzil, and product frequency records show no imaginary frequencies; the observed product is a verified DFT minimum. These values support thermodynamic stabilization of the balanced endpoint only. Solvent, standard-state, conformer, and quasi-harmonic approximations limit quantitative comparison with experiment.

## 8. Computational methods and reproducibility

- RDKit 2025.09.5, ETKDGv3/MMFF94 structure preparation and explicit atom-map audits in the managed `core` runtime.
- xTB 6.7.1, principally GFN2-xTB; ALPB(toluene) for the mapped path calculations.
- ORCA 6.1.1, r2SCAN-3c with its method-default composite basis and CPCM(toluene), `Normal` optimization and 100-step limit.
- pysisyphus relaxed scans, IDPP climbing NEB, RSP-RFO saddle search, and EulerPC IRC (step length 0.1, exact initial Hessian, both directions).
- GoodVibes 4.3.0 thermochemistry and mass-weighted internal vibrational analysis.
- Execution envelope: 48 logical cores, 204800 MiB memory, no GPU. Individual jobs used 1–16 cores and approximately 2–100 GB memory. The successful product Hessian used 4 cores and 100000 MB after a 24000 MB attempt failed.

The consolidated native-evidence parse is `outputs/execution_jobs/job_92ca979f83684701addede18a681f4a0/outputs/final_evidence_summary.json`. Key primary artifacts are:

- corrected inventory: `outputs/execution_jobs/job_371b9a2349db4ed297fb14460f57fd58/outputs/reaction_inventory.json`;
- mapped endpoint manifest: `outputs/execution_jobs/job_581f24aafc6c4c268e81be3bb484f5f5/outputs/manifest.json`;
- NEB result: `outputs/execution_jobs/job_bceeb398695d44d688416255501043cf/_tool_artifacts/objects/art_6aa3e61c57784975bfdd3031f3149a35.json`;
- candidate frequencies: `outputs/execution_jobs/job_b5ed6272ca104577b32b4168e0259333/_tool_artifacts/objects/art_3dc3b61c0488468cb0e457688b0fe85b.json`;
- IRC result: `outputs/execution_jobs/job_7f7a8abfdba9445999d8b775a6b9d61b/_tool_artifacts/objects/art_69fdcd40482b4ed29cfbab70d3d64992.json`;
- balanced thermochemistry: `outputs/execution_jobs/job_1065feff1c484952af7638c4bf3c5db1/outputs/scan_and_endpoint_analysis.json`;
- product ORCA Hessian: `outputs/execution_jobs/job_19fd6864d6344485af79878d7d0b4ec7/outputs/calculate_hessian/orca/d563d9c54f60/job.out`.

All additional artifacts cited in `report/results.json` are listed in its `reproducibility.artifact_index`. Failed and incomplete jobs remain in their original `outputs/execution_jobs/<job_id>/` locations. Early endpoint and mapping attempts with inconsistent atoms are not used as evidence; the corrected version-14 preparation and corrected inventory supersede them.

## 9. Limits of the conclusion

1. No structure met the complete TS-validation standard of convergence, one appropriate imaginary mode, and verified reactant/product IRC linkage.
2. No complete common-reference energy profile from separated reactants through every intermediate and catalyst/proton-transfer state was obtained. The 44.19 kcal mol−1 NEB value is not directly comparable with the separated-reactant ΔE or ΔG.
3. Matched initial imine-first/anilino-first routes with and without BF3 remain quantitatively unresolved.
4. DFT BF3 donor-binding and DMAP-competition models did not converge; the exact active boron species and catalyst resting state are unknown.
5. Radical alternatives under aerobic conditions and explicit sieve adsorption were not exhaustively modeled.
6. No product yield, rate law, activation free energy at 388.15 K, or enantiomeric ratio is calculated.

The defensible mechanistic conclusion is therefore specific but bounded: **the observed product requires central benzil C–C retention and phenyl migration; a mapped cyclic-adduct-to-product/water NEB supports that reorganization; BF3 is experimentally enabling and chemically consistent with Lewis-acid activation and water/proton management; and the balanced endpoint is thermodynamically stabilized. The full catalyst-controlled kinetic mechanism remains unresolved.**
