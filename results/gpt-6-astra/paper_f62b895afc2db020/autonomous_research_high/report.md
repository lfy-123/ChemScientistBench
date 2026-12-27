**Case 12 — photosensitized skeletal rearrangement and relative configuration**

**Cis is predicted to be the favored retained product configuration within the investigated local reaction network.** The supported skeletal route is triplet alkene–carbonyl C–C addition, alkoxy-radical β-scission/ring expansion, and singlet-like diradical closure. The selectivity result has an important qualification: **a single closure event from the defined open B2 precursor favors trans**, whereas subsequent reopening and conversion favor accumulation of cis. At matched PBE0-D3BJ/SMD(DMSO), the trans and C7 cis-route activation free energies from B2 are **2.32 and 4.96 kcal mol⁻¹**, respectively, a **2.64 kcal mol⁻¹ trans advantage**. Trans reopening requires **13.97 kcal mol⁻¹**, and the highest saddle on the validated trans → B2 → cis route is **16.60 kcal mol⁻¹ above trans**. Reverse escape from the actual cis product along that route requires **38.40 kcal mol⁻¹**. These are computed chemical-pathway requirements supporting a qualitative room-temperature retention prediction, not a prediction of dr, yield, or the complete photophysical kinetics.

[results.json](results.json) contains the structured models, states, metrics, claims and native evidence index. [metrics.tsv](metrics.tsv) gives the numerical definitions and [electronic_profile.tsv](electronic_profile.tsv) gives absolute electronic energies and a common substrate reference. Claim IDs `c_access` through `c_sensitivity` identify the conclusions below.

The supplied observation specifies the bicyclo[5.1.0]octane connectivity and 99% isolated yield; it does **not** specify cis/trans configuration. That observation was used as a connectivity constraint, not a stereochemical answer or fitting target. Conditions were taken from [facts_and_conditions.json](../data/facts_and_conditions.json): 0.20 mmol S, 10 mol% thioxanthone, DMSO 2 mL, nitrogen, approximately 395 nm/10 W irradiation, room temperature, 3 h. Room temperature was represented by 298.15 K for thermochemistry.

Chemical numbering is the **product bicyclo numbering carried back onto S**, and is distinct from JSON atom IDs. All reaction XYZ files retain S heavy-atom IDs as rows 1–19, with hydrogens appended; ORCA atom indices are one less. The entire S-to-product JSON mapping is retained in `results.json`.

| Product chemical position | S JSON ID / XYZ row | Product JSON ID |
|---|---:|---:|
| C1, ester-bearing bridgehead | 5 | 5 |
| C2 | 15 | 6 |
| C3 | 16 | 7 |
| C4 | 17 | 8 |
| C5, ketone carbon | 18 | 9 |
| C6, original terminal alkene carbon | 8 | 11 |
| C7, phenyl-bearing bridgehead | 7 | 12 |
| C8, tether methylene | 6 | 19 |

The full heavy-atom map, S ID → product ID, is `1→1, 2→2, 3→3, 4→4, 5→5, 6→19, 7→12, 8→11, 9→13, 10→14, 11→15, 12→16, 13→17, 14→18, 15→6, 16→7, 17→8, 18→9, 19→10`. Relative configuration was checked from signed projections of the ester-carbon vector S5→S3 and phenyl-ipso vector S7→S9 onto the normal of the S5/S6/S7 triangle. Equal signs identify cis **only after product connectivity is established**. For an open diradical this descriptor describes orientation, not a product assignment. Absolute enantiomer was unspecified; reflection-equivalent paths are allowed in achiral DMSO.

The calculation sequence was chosen independently:

1. Managed RDKit ETKDGv3/MMFF screening generated intact S, both explicitly filtered relative product configurations, and TXO. Up to 100 embeddings per substrate/product stereochemical variant were screened; four S, three cis, three trans and one TXO starting conformers were selected. Separate graph-edited alkoxy adduct A, acyl/α-radical pair N, and ring-expanded diradical B models were sampled by ETKDG/UFF, three representatives each. Force-field energies selected guesses only. [Model construction](../code/build_models.py) and [radical-model construction](../code/build_intermediates.py) preserve the full molecular composition.
2. Native managed ORCA 6.1.1 jobs optimized full neutral C16H18O3 models using B3LYP-D3BJ/def2-SVP, def2/J, RIJCOSX, TightSCF and SMD(DMSO). Closed singlets, UKS triplets and broken-symmetry M_s=0 determinants were examined explicitly. No molecular truncation, explicit DMSO molecule, or sensitizer–substrate complex was used in unimolecular chemical profiles.
3. Relaxed scans, local saddle searches, IRCs with subsequent endpoint optimization, and a triplet conformational NEB-TS tested bond changes and conformer connections. Important energies were refined with def2-TZVP/DEFGRID3. The matched closure/reopening comparison was independently optimized and validated at PBE0-D3BJ/def2-SVP/DEFGRID3.
4. Frequencies, normal-mode displacements, endpoint geometry comparisons, relative-face checks and spin populations established chemical assignments. Matched high-spin/BS calculations tested crossing accessibility and spin-projection sensitivity.
5. Managed analysis programs parsed complete native files and computed energy differences and thermochemistry. All scientific analysis ran in the selected managed `core` runtime; native calculations used ORCA. Submission keys and job receipts were retained, and infrastructure recovery did not cause resubmission of recorded calculations.

Unless labeled ΔG, energies below are **electronic energies**, including D3BJ and SMD, without ZPE or thermal corrections. The main skeletal profile is B3LYP-D3BJ/def2-TZVP//def2-SVP. Its common reference is the lowest tested S0 conformer, **−846.117053284594 Eh**, one C16H18O3 molecule. Separate local references are explicitly given for activation requirements. The optical transfer calculation contains one TXO and one S molecule on each side.

The reported main ΔG values use 298.15 K, a 1 M ideal-solute standard state, an asymmetric rigid rotor with symmetry number one, electronic degeneracy one for the singlet-like chemical network, and unscaled frequencies. An **entropy-only 100 cm⁻¹ floor** is applied to low positive frequencies; ZPE and vibrational thermal energy retain the original frequencies. The single unstable TS mode is omitted. Unmodified RRHO values are also retained. Translation and standard-state terms cancel in these equal-composition unimolecular differences. No solvent molecular modes, tunneling, recrossing or ISC-rate correction is included. [Thermochemistry code](../code/thermochemistry.py), [explicit configuration](../code/thermo_pbe0_validated_config.json), and [complete thermal results](../outputs/execution_jobs/job_6341f15f536d45d8baac2b48f6d289bd/outputs/thermo_pbe0_validated.json) retain the calculation; reconstructed ZPE agrees with native ORCA within 10⁻⁶ Eh.

**Access to the reactive state.** The following are compatible larger-basis state-energy differences. Relaxed S1 uses full TDDFT and equilibrium solvent response; relaxed triplets use UKS. The S1 optimization/frequency calculation used LibXC(B3LYP) after native excited-state derivatives failed; final electronic energies use native B3LYP. ORCA explicitly enabled equilibrium dielectric conditions for the S1 frequency calculation. The ground reference in a TDDFT output was taken from SCF energy plus dispersion, since its final selected-root energy includes excitation.

| Computed quantity | Energy / eV | Definition |
|---|---:|---|
| 395 nm photon | 3.13884 | hc/λ |
| TXO relaxed S1−S0 | 3.21469 | Electronic, separately relaxed geometries |
| TXO approximate S1 0–0 | 3.10646 | Relaxed electronic gap plus harmonic ZPE difference |
| TXO relaxed T1−S0 | 2.65854 | Adiabatic electronic gap |
| TXO relaxed S1−T1 | 0.55615 | Electronic gap between relaxed states |
| Lowest tested S triplet−S0 | 2.37460 | Adiabatic electronic gap |
| Actual reactive S triplet−S0 | 2.40711 | Addition-IRC reactant triplet relative to lowest S0 |

Thus excitation near the computed TXO band origin is compatible with 395 nm, and relaxed triplet transfer is favorable:

`TXO(T1) + S(S0) → TXO(S0) + S(T_reactive)`

`ΔE_TTET = 2.40711000 − 2.65854208 = −0.25143208 eV = −5.79816 kcal mol⁻¹`.

Transfer to the lowest tested substrate triplet is −0.28395 eV. These values support sensitization energetically; they do not establish the absorption intensity, ISC efficiency, Dexter-transfer rate, or triplet lifetime. [Photophysical analysis](../outputs/execution_jobs/job_8b1ad44433c4410c8fa8f908b18a81a6/outputs/photophysics.json) and [actual-reactant transfer arithmetic](../outputs/execution_jobs/job_0fbe85fee2ae48ca8f47f0921e51e014/outputs/tt_transfer_actual.json) retain the quantities and components.

The substrate triplet is predominantly styrenyl: at the reactive geometry its TZ Mulliken spin populations are 0.616 on S7, 1.029 on S8 and a summed 0.324 on the phenyl carbons, with almost none on the ketone. In A the spin moves to S7/O19; after scission it resides principally on S5/S7. Triplet ⟨S²⟩ values are approximately 2.01–2.04. These are qualitative, basis-dependent localization diagnostics, not formal radical counts. The [complete spin audit](../outputs/execution_jobs/job_268a251ac2a5489cb0c6d250eb713e6a/outputs/state_population_audit.json) supports the electronic-state assignments.

**The skeletal sequence.** Terminal alkene carbon S8 forms a bond to ketone carbon S18 on the triplet surface; S7=S8 becomes single and the carbonyl becomes an alkoxy radical. This creates an alkoxy/benzylic diradical A with fused five-membered rings. Alkoxy β-scission then breaks the original S5–S18 ring bond while restoring S18=O19. The resulting ring-expanded framework has the eight-membered sequence S5–S15–S16–S17–S18–S8–S7–S6. Closing S5–S7 divides it into the seven-membered ketone ring and the S5/S6/S7 cyclopropane, giving bicyclo[5.1.0]octane.

| Net bond change, S IDs | Product-number interpretation |
|---|---|
| Form S8–S18 | Form C6–C5 |
| Break S5–S18 | Break C1–C5 |
| S7=S8 → S7–S8 | C7=C6 → single |
| Form S5–S7 | Form C1–C7, closing the cyclopropane |

Key-state electronic energies on the common S0 reference are:

| State | State type | E−E(S0) / kcal mol⁻¹ |
|---|---|---:|
| Reactive S | Triplet minimum | 55.51 |
| Addition saddle | Triplet TS | 65.62 |
| A, addition IRC endpoint | Triplet minimum | 54.98 |
| A, cleavage IRC endpoint | Triplet minimum | 55.14 |
| β-Scission saddle | Triplet TS | 55.77 |
| B after scission | Triplet minimum | 38.58 |
| B conformational saddle | Triplet TS | 43.56 |
| B2 | Triplet minimum | 36.44 |
| B2 | BS M_s=0 minimum | 35.04 |
| C7 cis-route saddle | BS M_s=0 TS | 40.65 |
| Best tested cis product | Closed singlet minimum | 4.54 |
| Best tested trans product | Closed singlet minimum | 26.92 |

The local addition barrier is **10.11 kcal mol⁻¹** from its actual IRC substrate conformer, or 10.86 from the lowest tested triplet. Addition is −0.53 kcal mol⁻¹ relative to its local reactant. The actual addition and fragmentation adducts are distinct, nearly isoenergetic conformers: their TZ difference is +0.16 kcal mol⁻¹. A seven-frame unrelaxed SVP connection profile between their optimized geometries reaches only **+1.12 kcal mol⁻¹** relative to the addition adduct, with smooth triplet spin localization and unchanged skeletal connectivity. This is a sampled connection profile, not a separately optimized saddle or rigorous continuous upper bound.

From the actual fragmentation adduct the refined β-scission barrier is **0.63 kcal mol⁻¹**, and formation of B is **−16.56 kcal mol⁻¹**. The small barrier is method sensitive, but the assigned mode, IRC and optimized endpoints establish the bond-cleavage/ring-expansion connection. Local references are essential: older values relative to the initially screened A conformer are not the actual IRC-local barrier. [Managed profile arithmetic](../outputs/execution_jobs/job_fc3b22e05e0b43c08021b0bed74ae05a/outputs/electronic_stage23.json), [adduct connection](../outputs/execution_jobs/job_e124a0d322a04efc8c79a22b850742c2/outputs/adduct_connection_profile.json), and [mode/endpoint validation](../outputs/execution_jobs/job_320847d14db5421f8c8405421c84eb32/outputs/geometry_mode_validation.json) provide the evidence.

**Connection to the selectivity precursor.** B from scission is not identical to B2. A triplet conformational NEB-TS followed by IRC and endpoint relaxation connects them with a refined **4.98 kcal mol⁻¹** electronic barrier and a −2.14 kcal mol⁻¹ conformer energy change. The endpoint matching B2 requires an allowed reflection and equivalent phenyl atom permutation; the resulting heavy-atom RMSD is 0.060 Å. This is documented in the [symmetry mapping](../outputs/execution_jobs/job_28c4ae54079f4d2a86a4c14f12f38e39/outputs/B2_endpoint_equivalence.json).

Ten matched triplet/BS calculations at the same geometries along that connection give a BS−triplet gap that changes sign. Images 2 and 3 bracket **+0.0740 and −0.0213 kcal mol⁻¹**. The independently relaxed B2 BS determinant lies 1.40 kcal mol⁻¹ below relaxed B2 triplet at TZ. Together, the geometric connection and [matched spin-state profile](../outputs/execution_jobs/job_31eaded8d6cf44259d4f5f12f13c7802/outputs/connection_spin.json) support access to the selected singlet-like precursor from the skeletal pathway. They are not an optimized MECP or a calculation of the crossing probability.

**Formation and retention are different comparisons.** The primary matched kinetic comparison uses the PBE0 B2 minimum in [this geometry](../outputs/execution_jobs/job_1cf2857f5d994007976d51e5786e3c76/input.xyz), charge zero, M_s=0 BS, with ⟨S²⟩≈0.945 and S5–S7=2.439 Å. Both the trans and C7 cis IRCs relax back to this basin. Their open endpoints agree within 0.00492 Å heavy-atom RMSD. The trans product-side endpoint agrees within 0.000831 Å with a separately frequency-validated trans minimum. The C7 product-side endpoint is a separately frequency-validated cis minimum. A final [cross-method precursor comparison](../outputs/execution_jobs/job_afeeb9649e404f768ec3e623a7cef07c/outputs/geometry_validation.json) gives 0.04718 Å heavy-atom RMSD between PBE0 B2 and the B3LYP B2 used in the skeletal/state connection, supporting their assignment to the same local precursor conformation.

| Matched PBE0 requirement | ΔE | ΔG, 100 cm⁻¹ entropy floor | ΔG, unmodified RRHO |
|---|---:|---:|---:|
| B2 → trans saddle | 1.72 | 2.32 | 3.22 |
| B2 → C7 cis saddle | 5.26 | 4.96 | 5.87 |
| C7 cis saddle − trans saddle | 3.54 | 2.64 | 2.65 |
| B2 → C5 torsional gate | 4.19 | 4.01 | 4.64 |
| Trans product → reopening saddle | 16.22 | 13.97 | 13.99 |
| Trans product → highest saddle on B2/C7 cis route | 19.76 | 16.60 | 16.64 |
| Actual cis C7 product → reverse C7 saddle | 40.70 | 38.40 | 38.85 |

All entries are kcal mol⁻¹. The C5 row is a torsional gate, not a separately completed PBE0 cis-closure pathway. It remains 1.69 kcal mol⁻¹ above the trans saddle in the entropy-floor Gibbs comparison. Thus the tested local formation processes favor an initial trans closure. However, the validated trans reopening route returns to the same precursor from which cis can form. Its 13.97 kcal mol⁻¹ reopening requirement and 16.60 kcal mol⁻¹ total path saddle height are compatible with thermal interconversion during the supplied room-temperature reaction period. The much larger reverse requirement from cis provides a kinetic retention argument. This supports cis accumulation within this network without deriving a dr from product energies.

B3LYP provides an independent qualitative check. Its direct trans closure scan has a sampled electronic maximum of **1.08 kcal mol⁻¹** above B2. The validated C7 cis saddle is **5.61 kcal mol⁻¹** above B2 at TZ; its entropy-floor ΔG is 5.04. The reverse C7 requirement from its actual cis endpoint is **33.51 kcal mol⁻¹** in ΔG. The C5 alternative connects B2 through a validated torsional saddle to a cis-oriented open minimum, then an eleven-point closure profile reaches the cis product. The closure profile rises **0.61 kcal mol⁻¹** above that intermediate, corresponding to a sampled height of **5.20 kcal mol⁻¹ above B2** at SVP. All eleven points converge and remain cis; the endpoint matches a validated cis minimum within 0.00480 Å. No exact barrierless assignment is made for this or the other downhill sampled closures.

The [matched PBE0 thermal analysis](../outputs/execution_jobs/job_6341f15f536d45d8baac2b48f6d289bd/outputs/thermo_pbe0_validated.json), [B3LYP cis-route thermochemistry](../outputs/execution_jobs/job_866271629c9049ff828b553a3c151f59/outputs/thermo_c7tz.json), [C5 closure profile](../outputs/execution_jobs/job_503d6a8c6eef40fb9224eca5f95fa07e/outputs/profile.json), and [trans endpoint comparison](../outputs/execution_jobs/job_84a7dd3904ec4587a6e85ac68624a999/outputs/geometry_validation.json) retain the numerical and connectivity evidence.

Product stability is a separate result. For the best tested conformers, **E(trans)−E(cis)=+22.38 kcal mol⁻¹** at B3LYP/TZ; PBE0 gives +21.46 electronically and +22.35 in entropy-floor ΔG. For the stoichiometric reaction `S → P_cis`, one neutral C16H18O3 molecule on each side,

`ΔE = [−846.109823537904 − (−846.117053284594)] Eh × 627.5094740631 = +4.536735 kcal mol⁻¹`.

For `S → P_trans`, the corresponding value is +26.916074 kcal mol⁻¹, and subtracting the two product reaction energies gives +22.379340 kcal mol⁻¹. These uphill ground-state reaction energies are compatible with a photochemical energy input. They alone would not establish formation selectivity; the validated activation/reopening network supplies that distinction.

**Alternative pathways and sensitivity.** A cleavage-first Norrish-I-type model was investigated independently. Its folded acyl/α triplet minimum connects through an addition saddle to a different cis-oriented B conformer. The local TZ addition barrier is **3.38 kcal mol⁻¹** from the actual folded IRC reactant; that reactant is 2.65 kcal mol⁻¹ above the initially screened extended N0. The alternative addition saddle is 3.08 kcal mol⁻¹ above the addition-first saddle on the same electronic-energy scale. Subsequent BS relaxation and closure of the cis-oriented B are productive in the tested profile. This contrary cis-directed branch is retained in the interpretation.

Access to N is less favorable in the tested scans. Forward cleavage from the low styrenyl triplet follows a high branch and changes connectivity differently; reverse cleavage from N0 samples a carbonyl-triplet branch with a maximum **81.52 kcal mol⁻¹ above S0 at SVP**. This is a constrained profile, not a validated Norrish TS or a proof that every cleavage-first route is absent. The resulting high carbonyl-triplet stationary point has an imaginary mode and was not accepted as a minimum. Likewise, screened N2 was not a validated minimum. Two tested early BS relaxations of alkoxy adducts return S connectivity, so their generic face labels must not be mistaken for cis product. [Alternative-path local energies](../outputs/execution_jobs/job_853e0c03307140fd97a72d17e86a6eee/outputs/N0_actual_energies.json), [N0 reverse profile](../outputs/execution_jobs/job_82418d4d6baf499fb2490dce4ec9756f/outputs/profile.json), and [cis-directed N-derived closure](../outputs/execution_jobs/job_1305e7b5c43c42af8b7383454c603c30/outputs/profile.json) retain these findings.

Broken symmetry is an approximation. Fresh matched PBE0 triplet/BS single points reproduce the original BS energies within 0.009 kcal mol⁻¹. Approximate Yamaguchi projection places the fixed trans-saddle geometry **0.42 kcal mol⁻¹ below** projected B2, while the C7 cis saddle remains +6.52. The resulting cis-minus-trans fixed-geometry difference is +6.93. This preserves the ordering but demonstrates that the absolute small trans barrier is sensitive to the electronic-state treatment. A negative projected difference is **not** an optimized spin-pure barrier or evidence of a barrierless reaction. Also, the extremely shallow C5 SVP saddle/intermediate ordering reverses by 0.25 kcal mol⁻¹ in TZ single points. The [projection analysis](../outputs/execution_jobs/job_f7f6edf710c5459499ac7770212c73d5/outputs/matched_pbe0_spin.json) and complete alternative RRHO values quantify these limitations. The larger separation between trans reopening and cis reverse escape is more robust than the precise initial branching barrier.

Stationary-point and connection validation used the final frequency blocks, not ORCA's count of imaginary perturbations:

| Saddle | Final imaginary frequency / cm⁻¹ | Chemical/path validation |
|---|---:|---|
| Triplet addition | −332.36 | S8–S18 mode; IRC to S and A minima |
| Triplet β-scission | −377.29 | S5–S18 cleavage/carbonyl restoration; IRC to A and B |
| Triplet B conformer connection | −125.05 | IRC endpoints match B_frag and B2-equivalent |
| B3LYP C5 torsion | −22.87 | Torsional mode; IRC to B2 and cis-oriented open minimum |
| B3LYP C7 cis route | −44.33 | IRC plus endpoint Opt/Freq to B2 and cis product |
| PBE0 trans closure | −268.08 | S5–S7 closure mode; IRC plus relaxed endpoints |
| PBE0 C7 cis route | −29.75 | Corresponding torsional mode; IRC plus endpoint Opt/Freq |
| PBE0 C5 gate | −23.89 | Same torsion and 0.020 Å correspondence to B3LYP saddle |
| Cleavage-first N addition | −294.37 | S8–S18 addition mode; IRC to folded N and cis-oriented B |

Claimed endpoint minima have converged optimizations and no significant imaginary modes. The trans PBE0 IRC endpoint optimizations themselves did not repeat frequencies; their close matches to independently frequency-validated minima supply that validation. The C7 PBE0 product is a different cis conformer from the best tested cis product and is used explicitly for its reverse barrier. Native files for the main saddles are directly accessible below; `results.json` gives the additional frequency, larger-basis, IRC and endpoint jobs for each evidence ID.

| Calculation | Native input | Native output | Geometry |
|---|---|---|---|
| TXO S1 equilibrium energy | [input](../outputs/execution_jobs/job_2c699da71bf343b7b82f622a146a765a/input.inp) | [output](../outputs/execution_jobs/job_2c699da71bf343b7b82f622a146a765a/stdout.log) | [XYZ](../outputs/execution_jobs/job_2c699da71bf343b7b82f622a146a765a/geom.xyz) |
| Triplet addition TS | [input](../outputs/execution_jobs/job_589cc34b0f034cb19dbef0ebd9b3b519/input.inp) | [output](../outputs/execution_jobs/job_589cc34b0f034cb19dbef0ebd9b3b519/stdout.log) | [XYZ](../outputs/execution_jobs/job_589cc34b0f034cb19dbef0ebd9b3b519/input.xyz) |
| Triplet scission TS | [input](../outputs/execution_jobs/job_af3b386f31124f88833eae38eff1da47/input.inp) | [output](../outputs/execution_jobs/job_af3b386f31124f88833eae38eff1da47/stdout.log) | [XYZ](../outputs/execution_jobs/job_af3b386f31124f88833eae38eff1da47/input.xyz) |
| B conformational TS frequency | [input](../outputs/execution_jobs/job_709445e1a1ed4e84abb514721de03ce5/input.inp) | [output](../outputs/execution_jobs/job_709445e1a1ed4e84abb514721de03ce5/stdout.log) | [XYZ](../outputs/execution_jobs/job_709445e1a1ed4e84abb514721de03ce5/geom.xyz) |
| B3LYP C7 TS | [input](../outputs/execution_jobs/job_ea77f76e4a7e4165924052c150bba753/input.inp) | [output](../outputs/execution_jobs/job_ea77f76e4a7e4165924052c150bba753/stdout.log) | [XYZ](../outputs/execution_jobs/job_ea77f76e4a7e4165924052c150bba753/input.xyz) |
| PBE0 trans TS | [input](../outputs/execution_jobs/job_6485dc0fc37e4a98b0958dbd7840aa73/input.inp) | [output](../outputs/execution_jobs/job_6485dc0fc37e4a98b0958dbd7840aa73/stdout.log) | [XYZ](../outputs/execution_jobs/job_6485dc0fc37e4a98b0958dbd7840aa73/input.xyz) |
| PBE0 cis C7 TS | [input](../outputs/execution_jobs/job_2ac9065ec19d41f49e0ef72692451aa4/input.inp) | [output](../outputs/execution_jobs/job_2ac9065ec19d41f49e0ef72692451aa4/stdout.log) | [XYZ](../outputs/execution_jobs/job_2ac9065ec19d41f49e0ef72692451aa4/input.xyz) |

Failed or unsuitable searches are retained and excluded from activation claims. The [first B3LYP trans TS search](../outputs/execution_jobs/job_7555da82d2e7448f920dbbcdb3769d14/stdout.log) reached its optimization iteration limit despite normal program termination. Global cis/trans endpoint NEB guesses either failed before useful SCF results or followed highly strained interpolations and were replaced by local face scans; their maxima were not used as physical barriers. The long-direction face scans eventually failed at near-linear internal coordinates after reaching cis-oriented regions; their late, forced high-strain maxima are not lowest cis barriers. A missing-GBW TZ attempt was corrected with explicit staging and a new scientific submission. The [job index](../outputs/job_index.json), [continuation ledger](../outputs/continuation_job_ledger.json), and native directories preserve these attempts.

Two later B3LYP trans-saddle refinements—the [DEFGRID3 refinement](../outputs/execution_jobs/job_adc8a5c5f9fb419980840956eb101ec1/stdout.log) and [search seeded from the PBE0 saddle](../outputs/execution_jobs/job_c9a9783502854c61bd03bd221363f8c5/stdout.log)—were intentionally cancelled after the matched PBE0 network and its endpoint validations were complete. Neither had converged its optimization. Their partial Hessians and energies are excluded from barrier claims; no validated B3LYP trans saddle is claimed. This was scientific pruning of optional method checks, not an infrastructure-triggered resubmission or a claim of iteration-limit failure. Inputs, partial geometries, outputs and terminal receipts remain in their native job directories and are indexed in `results.json`.

The supported scope is a local sensitized skeletal route and qualitative relative-configuration prediction. Finite conformer sampling, continuum solvation, spin-contaminated determinants and approximate thermochemistry limit numerical precision. A complete excited-state network, optimized spin crossing, product re-excitation pathways, absolute configuration, dr and yield remain outside the inference. The retained-cis prediction rests on the computed formation **and reopening** connections and their relative activation requirements, with product stability reported separately.
