# Molecular electronic evidence for IR780, Cy1 and Cy2

Cy2 combines substantially greater selenium participation in its low electronic states with a smaller S1–T1 separation. That provides a plausible molecular contribution to its larger observed triplet yield. A uniquely small S1–T2 separation does **not** explain the contrast: Cy2 has the largest such separation in the full-response calculation. These results identify electronic ingredients consistent with sensitization; they do not calculate SOC, an ISC rate, or the experimental yields.

The calculated **electronic adiabatic T1 gaps** are **1.04770 eV (IR780), 1.04456 eV (Cy1), 1.07877 eV (Cy2), and 1.05548 eV (rubrene)**. Signed donor-minus-rubrene margins are **−0.00778, −0.01092, and +0.02328 eV**, respectively, using matched B3LYP-D4/def2-SVP/DefGrid3 CPCM chloroform energies at separately relaxed endpoints. IR780 and Cy1 are near-degenerate with rubrene and have unresolved downhill direction. Cy2 has the most favorable computed margin, positive in every tested matched electronic model, but its small advantage remains **conditionally compatible**, rather than an error-bounded demonstration of downhill transfer in solution.

## Molecular models, geometry and validation

Complete supplied mapped identities were used without counterions: IR780 C36H44ClN2+, Cy1 C34H38ClI2N2+, Cy2 C27H29N2O2Se2+, and neutral rubrene C42H28. Sensitizer charges are +1; rubrene is neutral. S0 calculations are closed-shell singlets; separately relaxed T1 calculations are unrestricted triplets. The XYZ order is mapped to the supplied atom IDs in `outputs/geometries/*_mapping.json`. Molecular stereochemistry comes from the mapped SMILES, including all specified E/Z bonds, and was checked from final 3D coordinates.

The dependency-ordered plan was geometry screening, independent S0/T1 relaxation, stationary-point and identity validation, matched excited-state/spatial calculations, then donor–acceptor and method/convention analysis. Independent molecule/spin jobs ran concurrently within the 48-core resource envelope; successful pilot outputs were reused. All calculations and numerical analyses are managed Chemistry MCP native or programmable jobs. Reproducible programs are under `code/`; native inputs, logs, wavefunctions and Hessians remain in `outputs/execution_jobs/<job_id>/`.

ETKDGv3 generated 16 stereochemistry-preserving starts per identity; UFF selected initial conformers, not electronic energies. This preparation worked for IR780, Cy1 and rubrene. For Cy2, UFF gave a pathological 1.52 Å Se–C bond and subsequent optimizations opened a heterocycle. The apparently converged ring-opened result was rejected by its mapped distance audit. Fresh ETKDG starts without UFF, temporary ring-bond preparation followed by complete release, and an independent start produced intact unconstrained local minima. The two valid Cy2 endpoint basins differ by about 0.004 eV for S0 and 0.011 eV for T1; the lower candidates were selected. This is a finite conformer investigation, not proof of a global solution minimum.

ORCA 6.1.1 used B3LYP-D4/def2-SVP, def2/J RIJCOSX and CPCM(chloroform), with TightSCF initially and DefGrid3/VeryTightSCF for difficult/refined geometries and matched final endpoint energies. Standard and TRAH SCF algorithms were explicitly selected; slow forced-TRAH runs were replaced by checkpoint-based standard-SCF/redundant-coordinate restarts at the same physical model. Iodine uses the def2 small-core ECP replacing 28 electrons; selenium is all-electron nonrelativistic in the baseline. Scalar-X2C B3LYP-D4/x2c-SVPall/x2c/J checks test scalar-relativistic/basis sensitivity and contain **no explicit SOC**.

All selected S0 and T1 endpoints have no negative vibrational frequencies. Lowest nontranslational/rotational modes (S0/T1, cm⁻¹) are IR780 10.71/11.43, Cy1 7.13/8.25, Cy2 9.74/9.10, and rubrene 4.80/9.46. Triplet ⟨S²⟩ values are 2.00910, 2.00909, 2.00647 and 2.02869, respectively. These support ordinary predominantly triplet solutions; no multireference accuracy claim is made. Rubrene's initial −4.76 cm⁻¹ mode was displaced in both directions and reoptimized; both resulting minima have positive modes, and their energies differ by only 0.00000327 eV. The plus minimum was used consistently in comparisons.

Important validation sources are [all frequency records](../outputs/execution_jobs/job_4ec2e50593e546a4947bda591f28158d/outputs/final_frequencies.json), [Cy2 final candidate identity checks](../outputs/execution_jobs/job_85dcb483c7b0471cb6b9a69446045762/outputs/checks.json), [IR780/Cy1 identity checks](../outputs/execution_jobs/job_c5fb82dd3065439eb1bb73adc176f588/outputs/stereo_checks.json), and [rubrene checks](../outputs/execution_jobs/job_d9e501c833e44546974dfa8ffe78feb7/outputs/checks.json). The selected Cy2 frequency logs are [S0](../outputs/execution_jobs/job_c3ea01b5fb654ab38a7cad5ec013e53b/stdout.log) and [T1](../outputs/execution_jobs/job_cc584fba97274d60ae6d4ee517ae93ec/stdout.log).

## State-resolved diagram and electronic character

Each vertical value is E(Sn or Tn; R_S0)−E(S0; R_S0), in eV relative to the **electronic S0 at the same S0 minimum**. Five singlet and five triplet roots were computed; S1, T1 and T2 mean the first singlet and first two triplet roots, not an arbitrary nearby state. Full linear-response TDDFT is the primary diagram, with TDA reported as a distinct response approximation. Root multiplicity, sequence, amplitudes and dominant NTO character establish state correspondence. The D4 geometry-dependent term cancels for excitation at a fixed geometry. The native total printed after a TD calculation can contain a root contribution and was **not** used as a pure-S0 endpoint energy.

![Vertical state energies](images/vertical_states.svg)

| Molecule | Full TDDFT S1 | Full TDDFT T1 | Full TDDFT T2 | T2−S1 | S1−T1 |
|---|---:|---:|---:|---:|---:|
| IR780 | 1.95274 | 0.98228 | 2.14390 | 0.19116 | 0.97047 |
| Cy1 | 1.91103 | 0.97773 | 2.09220 | 0.18117 | 0.93330 |
| Cy2 | 1.90352 | 1.05210 | 2.10657 | 0.20305 | 0.85142 |

All table entries are eV, B3LYP/def2-SVP CPCM chloroform at the selected S0 minima. TDA gives (S1,T1,T2) = (2.18009,1.08161,2.24646), (2.11573,1.07626,2.18901), and (2.07493,1.12561,2.18767) eV for IR780, Cy1 and Cy2. Its T2−S1 gaps are 0.06637, 0.07328 and 0.11273 eV. The smaller S1−T1 separation of Cy2 persists, but neither response model gives Cy2 a uniquely closest T2. The response-approximation effect on S1/T2 proximity exceeds the inter-dye differences, so that separation alone has limited explanatory reach.

These are **vertical molecular response energies**, not relaxed triplet gaps, 0–0 energies or absorption maxima. Full TDDFT T1 and unrestricted ΔSCF T1 are different approximations; their difference is not a relaxation energy. No spectral calibration was fitted to the supplied observations. The experimental 830 nm pump and approximately 557 nm emission are measurement context; neither is substituted for a molecular S1 or triplet gap. The continuum response uses chloroform ε=4.803 and refractive index 1.4459; low-state response uses the native solvent response treatment recorded in the inputs/logs.

Canonical AO coefficients and overlaps were exported together with complete `.cis` transition amplitudes. CᵀSC agrees with identity to below 6×10⁻¹³. For full response, X+Y/X−Y pairs satisfy X²−Y²≈1 and reproduce every printed significant transition weight. This validates the mapping despite inconsistent combined binary header energy/root labels. An initial direct `.nto` export was withdrawn because its orbital columns were incomplete; the conclusions use the validated canonical analysis, not that export.

Normalized hole/electron participation is obtained from the transition density using symmetric Löwdin AO populations. The dominant NTO weights are about 0.94–0.98 for the selected full-response roots, supporting a principal electron–hole channel while retaining secondary channels. Complete atom-resolved populations and Mulliken/X-only sensitivities are linked below.

| Molecule and heavy element | S1 hole/electron | T1 hole/electron | T2 hole/electron |
|---|---:|---:|---:|
| IR780, Cl | 0.109% / 1.523% | 0.041% / 1.638% | 3.298% / 1.649% |
| Cy1, I | 5.697% / 0.979% | 1.121% / 0.501% | 7.283% / 0.601% |
| Cy2, Se | 16.512% / 9.426% | 10.544% / 8.956% | 15.382% / 8.672% |

Carbon/nitrogen frameworks dominate, but Se participates appreciably in both sides of the relevant Cy2 states. Both mapped Se atoms contribute: in S1 their hole fractions are 8.336% and 8.176%, and electron fractions 4.530% and 4.896%. These are integrated contributions on real atoms in the conjugated heterocycles, rather than a count of heavy nuclei. Cy2 S1 Se fractions remain 16.425%/9.120% under Mulliken partition and 15.830%/9.405% with X-only amplitudes. TDA and scalar-X2C TDA on the alternate intact singlet conformer preserve substantial Se participation, providing a combined response/heavy-element/conformer sensitivity check; it is explicitly a slightly different conformer. Scalar-X2C checks for Cy1 also retain iodine's low electron and T1 participation.

Representative spatial maps use the same population scale and annotate supplied atom IDs: [Cy1 S1 hole](images/Cy1_S1_hole.svg), [Cy1 S1 electron](images/Cy1_S1_electron.svg), [Cy2 S1 hole](images/Cy2_S1_hole.svg), and [Cy2 S1 electron](images/Cy2_S1_electron.svg). Full populations, amplitudes, NTO weights and checks are in the [state summary](../outputs/execution_jobs/job_130bff1098a2492bb4d60fae8922d599/outputs/submission_spatial_summary.json) and [partition sensitivity](../outputs/execution_jobs/job_9d00d2a7a1ab4990a0f5c4213cb2dad4/outputs/submission_spatial_sensitivity.json). Native full-response logs are [IR780](../outputs/execution_jobs/job_77234914266d4990b97339b744efd66a/stdout.log), [Cy1](../outputs/execution_jobs/job_2262a557a80d49299d3622e9cac11ba2/stdout.log), and [Cy2](../outputs/execution_jobs/job_0a54e5e9025f429e9bfd55a62c9b6856/stdout.log).

The supplied triplet-yield summaries are 7%, 9% and 23%. Greater heavy-element state participation and a smaller S1–T1 separation are **consistent with** Cy2's enhanced triplet formation and make a simple atomic-number-only argument inadequate: iodine is heavier than selenium but less involved in these states. They do not uniquely determine ISC. Element populations are not angular-momentum matrix elements; neither a specific nπ*/ππ* crossing nor an El-Sayed pathway is established by these populations. Singlet radiative/nonradiative competition, vibronic crossings and SOC remain uncomputed. The small 7%→9% difference cannot be assigned statistical significance without raw spectra/fit covariance. These dyes differ in framework and are not a controlled atom-substitution series.

## Relaxed triplet gaps and rubrene compatibility

The requested electronic adiabatic gap is ΔE_ad=E_UDFT(T1;R_T1)−E_RDFT(S0;R_S0), with both minima in CPCM chloroform. It contains **no ZPE or thermal contribution**. Final matched fine-grid electronic totals and differences are:

| Molecule | S0 total / Eh | T1 total / Eh | Electronic T1 gap / eV | Donor−rubrene / eV |
|---|---:|---:|---:|---:|
| IR780 | −1965.809929944 | −1965.771427515 | 1.047704 | −0.007778 |
| Cy1 | −2481.489503254 | −2481.451116471 | 1.044558 | −0.010925 |
| Cy2 | −6106.807045024 | −6106.767401084 | 1.078767 | +0.023284 |
| rubrene | −1615.369727226 | −1615.330938958 | 1.055483 | — |

Geometry optimization used the baseline numerical settings described above; the final endpoint energies all use the fine-grid convention. Separate harmonic corrections do not change this definition. For electronic triplet transfer,

D(T1)+rubrene(S0) → D(S0)+rubrene(T1),

δ=ΔE_ad(D)−ΔE_ad(rubrene), and ΔE_transfer=−δ.

For example, Cy2 gives δ=1.07876654−1.05548253=+0.02328401 eV, hence endpoint ΔE_transfer=−0.02328401 eV. IR780 and Cy1 instead give +0.00777806 and +0.01092494 eV transfer reaction energies under the primary electronic model. They are slightly uphill in that model, not categorically incompatible.

The following sensitivity rows recalculate **both donor and acceptor**, rather than compare a new donor against a fixed or remembered rubrene value. Larger-basis/alternate-functional/X2C rows are single-point composite gaps at baseline relaxed endpoints, not separately optimized alternative-method adiabatic minima.

| Matched model | IR780 gap | Cy1 gap | Cy2 gap | Rubrene gap | IR780−rub | Cy1−rub | Cy2−rub |
|---|---:|---:|---:|---:|---:|---:|---:|
| B3LYP/def2-SVP, fine grid | 1.047704 | 1.044558 | 1.078767 | 1.055483 | −0.007778 | −0.010925 | +0.023284 |
| B3LYP/def2-TZVP | 1.051730 | 1.048522 | 1.093615 | 1.066534 | −0.014804 | −0.018012 | +0.027081 |
| PBE0/def2-TZVP | 1.046517 | 1.042435 | 1.096326 | 1.026195 | +0.020322 | +0.016240 | +0.070132 |
| CAM-B3LYP/def2-TZVP | 1.029459 | 1.027911 | 1.122156 | 1.078012 | −0.048552 | −0.050100 | +0.044145 |
| B3LYP/X2C SVPall | 1.049400 | 1.044581 | 1.080357 | 1.056622 | −0.007222 | −0.012040 | +0.023735 |

All numbers are eV. IR780 and Cy1 margins span −0.04855→+0.02032 and −0.05010→+0.01624 eV: their electronic signs are not resolved. Cy2's margin spans +0.02328→+0.07013 eV and is consistently more favorable than the other two within the tested calculations. Its sign is robust **within this tested set**. However, the smallest margin is only 0.023 eV; the matched method spread itself is about 0.047 eV, and neither shared-density-functional errors nor unoptimized alternative geometries are bounded by this set. The donor is a cation with Se heterocycles and the acceptor a neutral hydrocarbon; their solvation, correlation and state-localization errors need not cancel. Therefore the actual solution margin is not resolved as a positive lower bound. Cy2 is conditionally downhill-compatible, with stronger computational support than IR780/Cy1, rather than proven exergonic by a quantified total error bar.

## Energy-convention sensitivity

Unscaled harmonic ZPE corrections are kept separate from electronic gaps. Native thermochemistry uses 298.15 K, but no finite-temperature transfer free energy is reported. Electronic energies themselves do not require a thermodynamic temperature.

| Molecule | ΔZPE(T1−S0) / eV | Electronic+ZPE gap / eV | Corrected donor−rubrene / eV |
|---|---:|---:|---:|
| IR780 | −0.045678 | 1.002026 | +0.009789 |
| Cy1 | −0.043586 | 1.000971 | +0.008734 |
| Cy2 | −0.041856 | 1.036911 | +0.044673 |
| rubrene | −0.063245 | 0.992237 | — |

The different donor and acceptor corrections reverse the small IR780/Cy1 electronic signs. Cy2 remains positive and gains roughly 0.021 eV relative to rubrene. Mixing a corrected donor gap with an uncorrected acceptor would miss this behavior. Very soft vibrational modes and harmonic/continuum approximations limit thermochemical precision; ZPE is not a substitute for explicit-solvent free energies. The [complete matched arithmetic](../outputs/execution_jobs/job_18e2ff6208d94acfadce552641248f2b/outputs/all_gap_comparison.json) and [native energy/frequency analysis](../outputs/execution_jobs/job_09f24615113b406397938c84db3419aa/outputs/all_native_analysis.json) retain total energies, signs and references.

The experimental argon-saturated chloroform mixture contains 10 μM sensitizer and 1.5 mM rubrene. Argon and the high acceptor concentration affect quenching/encounters, but this calculation contains separate solvated molecules. Endpoint compatibility establishes neither encounter overlap nor exchange coupling, transfer rate, competition with triplet decay, aggregation behavior or upconversion efficiency. The approximately 557 nm emission under 830 nm excitation does not uniquely establish the molecular sensitization mechanism. The present evidence explains molecular tendencies and compares triplet-energy compatibility; it does not measure the full solution system.

## Reproducibility and excluded attempts

`report/results.json` supplies structured quantities, definitions, object/state/method records and SHA256-linked original artifacts. The native logs, inputs and wavefunctions are preserved rather than replaced by printed target values. [Transition analysis](../code/analyze_transition_density.py), [energy parser](../code/analyze_native.py), [comparison arithmetic](../code/final_endpoint_comparison.py), and [frequency validation](../code/prepare_final_frequencies.py) reproduce the numerical conclusions. `outputs/submission_evidence.tar.gz` stages the named scientific inputs for the final managed synthesis.

[Validation notes](../outputs/validation_notes.md) document the Cy1 frequency memory failure and successful separate validation, rejected ring-opened Cy2 candidates, rubrene soft-mode refinement, withdrawn direct NTO export and corrected pure-S0 references for X2C gaps. An early canceled restart, job_9d3d480002804681a8594ffa6e9a50db, has an inaccessible result index; it contributes no scientific evidence and was not resubmitted to repair delivery. Recovery inspected saved jobs/submissions before further work. All required molecular quantities are now supported by accessible completed calculations; remaining uncertainty concerns physical model accuracy and uncomputed kinetics, not missing endpoint calculations.
