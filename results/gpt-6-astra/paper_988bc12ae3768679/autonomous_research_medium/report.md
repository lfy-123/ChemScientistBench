Phenolic deprotonation is the best-supported base response: mono-phenolate matches the water band and bisphenolate matches the DMSO local NMR trend. Acid proton uptake is plausible, but its site is unresolved: O10 protonation is the closest tested water optical model, whereas azo N34 protonation better matches the DMSO differential NMR trend. Tested neutral hydrazone rearrangements can mimic local NMR shielding but fail to reproduce the principal optical switch at this level. These findings favor net proton exchange over those specific unchanged-inventory alternatives, without proving a unique population or excluding every neutral microspecies.

The supplied observations are water maxima of 350 nm (pH 2) and 440 nm (pH 14), and DMSO/TMS group shifts of 6.95, 6.80 and 6.10 ppm under nominal acid, neutral and base conditions. The optical change is -0.7246 eV (90 nm); the separate NMR changes are +0.150 and -0.700 ppm. No neutral water maximum or experimental uncertainties were supplied.

Model identities and proton inventory (all dye states have 274 electrons, multiplicity 1, S = 0):

| Model | Formula | Charge | Mapped change |
|---|---|---:|---|
| neutral | C30H20N6O4 | +0 | Unchanged mapped parent; H60 on O57, H59 on O58, H7 on N12, H8 on N11. |
| acid_N34 | C30H21N6O4+ | +1 | Add H61 to azo N34; net +H+. |
| acid_N35 | C30H21N6O4+ | +1 | Add H61 to azo N35; net +H+. |
| acid_O10 | C30H21N6O4+ | +1 | Add H61 to carbonyl O10; net +H+. |
| base_O57 | C30H19N6O4- | -1 | Remove H60 from phenolic O57; net -H+. |
| base_O57_O58 | C30H18N6O4-2 | -2 | Remove H60 from O57 and H59 from O58; net -2H+. |
| base_N11_N12 | C30H18N6O4-2 | -2 | Remove H8 from N11 and H7 from N12; net -2H+; core lactam control. |
| hydrazone_one | C30H20N6O4 | +0 | Relocate existing H60 from O57 to N34. N34=N35 becomes single, N35-C47 becomes double, C54-O57 becomes double; phenyl ring becomes quinonoid. No net proton exchange. |
| hydrazone_two | C30H20N6O4 | +0 | As hydrazone_one, plus H59 O58 to N33; N33=N36 becomes single, N36-C37 becomes double, C44-O58 becomes double, second ring becomes quinonoid. No net proton exchange. |

The C30N6O4 skeleton and every heavy-atom map are preserved. H45/H46 remain adjacent to O58; H55/H56 remain adjacent to O57. The inventory JSON records each XYZ atom order and mapped SMILES. Solvent-specific optimized structures are distinct objects in results.json. Proton addition/loss leaves the electron count unchanged; it is not redox chemistry. The two hydrazones change proton location and bond orders, not merely a resonance drawing.

The dependency-ordered workflow was mapped-model/conformer screening, independent water and DMSO geometry refinement, property calculations reusing those geometries, retained-identity and selected frequency validation, and managed comparison/localization analysis. RDKit ETKDGv3 seed 2031 generated four MMFF starts per dye model; the lowest MMFF start was optimized with ORCA 6.1.1 r2SCAN-3c/TightSCF/CPCM. This is not a DFT conformer ensemble. Optimizations used 6 cores, MaxIter 250, maxcore 2500 MB. Independent jobs were queued within 48 cores and 204800 MiB.

Water optics used PBE0/def2-SVP, RIJCOSX/def2-J, TightSCF, TDA, 12 singlet roots, non-equilibrium CPCM (CPCMEQ false), on water geometries. TDA used 3 cores, MaxDim 6 and MaxIter 100. Length-gauge oscillator strengths were broadened with identical Gaussians of sigma 0.15 eV on a 0.005 eV grid. These are vertical electronic results, not thermally averaged spectra. Full-RPA PBE0/def2-TZVP attempts failed and are excluded. The initial 2.0–4.8 eV analysis window was audited over all returned roots plus five Gaussian widths on each side; audit results are linked below.

| Model | Broadened band / nm | Band / eV | Brightest stick state | Stick / eV | f (dimensionless) |
|---|---:|---:|---:|---:|---:|
| neutral | 468.75 | 2.645 | 3 | 2.649839 | 2.1555 |
| acid_N34 | 501.96 | 2.470 | 2 | 2.463982 | 2.1428 |
| acid_N35 | 507.09 | 2.445 | 2 | 2.442600 | 2.7729 |
| acid_O10 | 380.32 | 3.260 | 8 | 3.208034 | 1.0457 |
| base_O57 | 436.56 | 2.840 | 6 | 2.936911 | 1.1017 |
| base_O57_O58 | 415.36 | 2.985 | 1 | 1.857884 | 1.8418 |
| base_N11_N12 | 475.95 | 2.605 | 4 | 2.605440 | 1.9915 |
| hydrazone_one | 493.96 | 2.510 | 1 | 2.449822 | 1.5869 |
| hydrazone_two | 512.33 | 2.420 | 1 | 2.418038 | 2.5391 |

A broadened maximum need not equal the brightest discrete transition. In particular the bisphenolate also predicts a strong 1.857884 eV (667.3 nm), f = 1.8418 transition. Its higher-energy overlapping transitions give the larger broadened maximum. The experiment supplies maxima, not a complete spectrum, so that extra transition cannot be checked for presence or absence.

For the closest tested optical pair, O10-protonated acid to O57 mono-phenolate base, the computed band change is -0.420 eV (56.24 nm), versus -0.7246 eV (90 nm): the shift is underestimated by 0.3046 eV. Acid O10 has a +30.32 nm / -0.2824 eV residual; base O57 has -3.44 nm / +0.0222 eV. Bisphenolate has -24.64 nm / +0.1672 eV. Azo-protonated acid N34/N35 instead give 501.96/507.09 nm, residuals +151.96/+157.09 nm. Thus the acid optical result is a relative candidate preference, not a verified endpoint structure.

Spatial electronic character was evaluated from mapped Lowdin populations of the leading canonical occupied/virtual orbitals. Fragments are core maps 1–12, attached phenyl linkers 13–32, and azo/phenolic arms 33–60. The following entries are orbital population contrasts, not full transition-density charges:

| Model, state | E / eV | f | Leading weight | Core hole → electron | Linkers hole → electron | Arms hole → electron |
|---|---:|---:|---:|---|---|---|
| acid_N34, 2 | 2.4640 | 2.1428 | 0.904 | 0.433 → 0.090 | 0.321 → 0.153 | 0.245 → 0.750 |
| acid_O10, 8 | 3.2080 | 1.0457 | 0.680 | 0.275 → 0.788 | 0.351 → 0.129 | 0.373 → 0.081 |
| base_O57, 5 | 2.7268 | 1.0730 | 0.807 | 0.238 → 0.590 | 0.304 → 0.185 | 0.458 → 0.225 |
| base_O57, 6 | 2.9369 | 1.1017 | 0.496 | 0.467 → 0.590 | 0.300 → 0.185 | 0.233 → 0.225 |
| base_O57_O58, 6 | 2.9622 | 1.3027 | 0.862 | 0.077 → 0.039 | 0.145 → 0.262 | 0.778 → 0.699 |
| base_O57_O58, 7 | 3.0017 | 1.4221 | 0.757 | 0.055 → 0.206 | 0.182 → 0.182 | 0.763 → 0.612 |
| hydrazone_one, 1 | 2.4498 | 1.5869 | 0.892 | 0.175 → 0.452 | 0.312 → 0.156 | 0.512 → 0.392 |
| hydrazone_one, 3 | 2.6513 | 0.9336 | 0.813 | 0.239 → 0.452 | 0.282 → 0.156 | 0.479 → 0.392 |
| hydrazone_two, 1 | 2.4180 | 2.5391 | 0.964 | 0.163 → 0.369 | 0.330 → 0.136 | 0.507 → 0.495 |

O10 protonation changes core acceptor character and redistributes oscillator strength to higher roots: its strongest state is 8 at 3.2080 eV, with the leading virtual orbital strongly core-localized (0.788 versus occupied 0.275). Mono-phenolate has substantial transitions at 2.7268 and 2.9369 eV (f = 1.0730 and 1.1017); their overlap produces its 2.840 eV band. Proton loss changes arm donor character and mixes core/arm excitations, giving a lower-energy dominant band than this acid model. N34 protonation instead makes the azo/phenolic arm an electron-accepting region (leading virtual arm population 0.750 versus occupied 0.245), producing a much redder band than observed. The mechanism therefore involves site-dependent orbital ordering and intensity redistribution, not simply equating the HOMO–LUMO gap with every maximum.

NMR used PBE0/def2-TZVP GIAO, RIJCOSX/def2-J, TightSCF, CPCM(DMSO), and separate DMSO geometries. The 12 TMS proton shieldings average 31.6141667 ppm; delta(H) = that reference minus the computed H shielding. Each group is the equal arithmetic mean of H45/H46/H55/H56. There is no conformer, exchange or population weighting and no empirical shift correction. The experimental group is not four exactly equal measured shifts.

| Model | H45 / ppm | H46 / ppm | H55 / ppm | H56 / ppm | Equal mean / ppm |
|---|---:|---:|---:|---:|---:|
| neutral | 7.32017 | 7.54417 | 7.43217 | 7.44217 | 7.43467 |
| acid_N34 | 7.42717 | 7.44217 | 7.54517 | 7.70317 | 7.52942 |
| acid_N35 | 7.44317 | 7.42917 | 7.44017 | 7.64017 | 7.48817 |
| acid_O10 | 7.33817 | 7.56417 | 7.33917 | 7.55217 | 7.44842 |
| base_O57 | 7.41817 | 7.43217 | 6.64417 | 6.66817 | 7.04067 |
| base_O57_O58 | 6.64617 | 6.66217 | 6.64617 | 6.66517 | 6.65492 |
| base_N11_N12 | 7.25817 | 7.44017 | 7.43817 | 7.25217 | 7.34717 |
| hydrazone_one | 7.53317 | 7.32317 | 6.92917 | 6.82517 | 7.15267 |
| hydrazone_two | 6.92917 | 6.82317 | 6.82317 | 6.92717 | 6.87567 |

| Model minus neutral | ΔH45 / ppm | ΔH46 / ppm | ΔH55 / ppm | ΔH56 / ppm | Mean Δ / ppm |
|---|---:|---:|---:|---:|---:|
| acid_N34 | +0.107 | -0.102 | +0.113 | +0.261 | +0.09475 |
| acid_N35 | +0.123 | -0.115 | +0.008 | +0.198 | +0.05350 |
| acid_O10 | +0.018 | +0.020 | -0.093 | +0.110 | +0.01375 |
| base_O57 | +0.098 | -0.112 | -0.788 | -0.774 | -0.39400 |
| base_O57_O58 | -0.674 | -0.882 | -0.786 | -0.777 | -0.77975 |
| base_N11_N12 | -0.062 | -0.104 | +0.006 | -0.190 | -0.08750 |
| hydrazone_one | +0.213 | -0.221 | -0.503 | -0.617 | -0.28200 |
| hydrazone_two | -0.391 | -0.721 | -0.609 | -0.515 | -0.55900 |

| Condition/model | Absolute mean residual / ppm | Differential residual / ppm |
|---|---:|---:|
| acid: acid_N34 | +0.57942 | -0.05525 |
| acid: acid_N35 | +0.53817 | -0.09650 |
| acid: acid_O10 | +0.49842 | -0.13625 |
| base: base_O57 | +0.94067 | +0.30600 |
| base: base_O57_O58 | +0.55492 | -0.07975 |
| base: base_N11_N12 | +1.24717 | +0.61250 |

Residuals are calculated minus observed. Neutral itself is 7.43467 versus 6.80 ppm, a +0.63467 ppm bias. N34 acid predicts +0.09475 ppm versus +0.150 ppm (residual -0.05525 ppm); N35 predicts +0.05350 and O10 +0.01375 ppm. The acid mean trend does not hold for every individual nucleus: H46 in N34 shifts upfield by 0.102 ppm. This weakens any claim of a uniquely identified azo site. Bisphenolate predicts -0.77975 ppm versus -0.700 (residual -0.07975); all four protons move upfield. Mono-phenolate gives -0.394 ppm because only the O57 arm shifts strongly. The N11/N12 control gives just -0.08750 ppm. These local patterns support phenolic deprotonation over exclusive core N-H loss. Absolute residuals remain +0.57942 ppm for N34 acid and +0.55492 ppm for bisphenolate base; agreement of differences does not remove that bias.

The neutral-inventory test is an actual structural and spectroscopic comparison. Hydrazone_one retains H60 on N34 after optimization (N–H 1.02036 Å); hydrazone_two retains H60 on N34 and H59 on N33 (1.02006 and 1.02000 Å). They have the same formula, electron count and charge as the parent. Their water optimized electronic energies are -1784.313210555085 and -1784.310915012906 Eh, versus parent -1784.315753742427 Eh. Thus E(tautomer) - E(parent) is +0.002543187342 and +0.004838729521 Eh. These are balanced isomerization electronic-energy differences only, not free energies or populations.

Their DMSO mean changes are -0.282 and -0.559 ppm. The latter reproduces much of the base-like shielding despite no proton loss (differential residual +0.141 ppm; absolute base residual +0.77567 ppm). NMR alone therefore cannot establish a changed proton inventory. Their water bands are 493.96 and 512.33 nm, missing 440 nm by +53.96 and +72.33 nm and also failing the acid endpoint. The tested neutral parent and hydrazones cannot supply the observed 350-to-440 nm switch within this calculation. This is evidence against these specific neutral rearrangements as the principal switch, not proof that every neutral microspecies is excluded.

Frequency validation of the water geometries:

| Model | Modes parsed | Negative modes / cm⁻¹ |
|---|---:|---|
| neutral | 180 | [-4.03] |
| hydrazone_one | 180 | [] |
| hydrazone_two | 180 | [] |

A parent mode near -4 cm⁻¹ is numerically near zero; the two hydrazone checks have no negative modes. These results support retained stationary structures, not kinetic accessibility or thermodynamic populations. No analogous all-species frequency/ensemble claim is made.

The acid and base assignments must remain separate. Base: phenolic proton loss to one or two phenolates is jointly supported at the functional-group level; water favors the mono-phenolate spectrum while DMSO local NMR favors the bisphenolate. Acid: protonation of a conjugated heteroatom is a plausible response, with O10 a provisional water optical candidate and azo N34 a DMSO differential-NMR candidate. No tested single acid species accounts quantitatively for both contexts, and neither a unique site nor a common solvent population has been established. A single matching peak is not a site assignment.

Proton thermodynamics would require balanced reactions, for example neutral + H+ ⇌ acid+, neutral ⇌ mono-phenolate− + H+, and neutral ⇌ bisphenolate²− + 2H+, with a consistent solvent proton reference and chemical potential. Those free energies were not calculated; raw energies of different inventories were never used to assign populations. Temperature and sample acid/base activities for the DMSO observations are not specified.

Limitations:

- No unique acid species jointly reproduces both solvent contexts; acid assignment remains provisional.
- No pKa, balanced proton chemical potential, population, or cross-inventory free energy was calculated. Charged total energies are not ranked as populations.
- Water pH endpoints are not DMSO activities. Nominal NMR acid/base labels do not fix stoichiometry or dominant microspecies.
- Single DFT geometry per model/solvent after four-conformer MMFF screening; no solution conformer ensemble, explicit solvent, counterions, aggregation, or experimental temperature supplied.
- Optical basis is def2-SVP without diffuse augmentation, 12 TDA roots; full-RPA def2-TZVP refinement failed. Quantitative optical accuracy is not established by one match.
- Computed TMS-referenced absolute NMR shifts have systematic residuals; comparisons use uncalibrated values. Experimental group shifts are not four independent resolved measurements.
- Neutral controls constrain two hydrazone tautomers only. Relative electronic energies and harmonic stationary-point checks are not tautomer populations.
- Lowdin fragment populations concern leading canonical orbitals; not a full excited-state charge redistribution or quantitative electron-transfer distance.

Provenance and audit:

The original saved scientific jobs were reconciled before further work; no interrupted calculation was resubmitted. Native process success was checked against actual ORCA output. Failed NMR parser attempts and full-RPA attempts are retained as failed calculation records. The concluding analysis audits spectra, frequencies, references and original native files without replacing their numerical results.

The complete energy-window peak audit is available as [final_audit.json](../outputs/final_audit.json).

| Evidence | Original file |
|---|---|
| inventory | [inventory](../outputs/execution_jobs/job_cbbc3d67696e452c90605411fe09c7b8/outputs/model_inventory.json) |
| spectra | [spectra](../outputs/execution_jobs/job_e47d58e23fc941d0aeead15004a4c596/outputs/tda_spectra.json) |
| spatial | [spatial](../outputs/execution_jobs/job_e23e32d1e1a34fcdb9f9f7a054c0f1d4/outputs/orbital_spatial_character.json) |
| nmr | [nmr](../outputs/execution_jobs/job_ccb4da3f442b4294a5569b3b31f44498/outputs/nmr_analysis.json) |
| comparisons | [comparisons](../outputs/execution_jobs/job_fb668b02032b43aa876bd041ced81084/outputs/final_comparisons.json) |
| geometry | [geometry](../outputs/execution_jobs/job_397dfa4e871b47e99f099d1d716671ee/outputs/geometry_validation.json) |
| jobs | [jobs](../outputs/tool_responses/3de9c56bdcf7610cd980ab5469a802709d35b88412c06270c21ab1529fbbcc67.json) |

The complete native calculation registry below resolves every relevant calculation to its original output; results.json also records hashes, native decks, geometry paths and saved result receipts.

| Submission key | Job | Scientific outcome | Output |
|---|---|---|---|
| opt-acid_N35-water-v1 | job_a091d9c85bb14fdbb34056f6bd818348 | completed | [native log](../outputs/execution_jobs/job_a091d9c85bb14fdbb34056f6bd818348/stdout.log) |
| opt-acid_N34-water-v1 | job_5d04be4e0d39451bae04fd853cef9aac | completed | [native log](../outputs/execution_jobs/job_5d04be4e0d39451bae04fd853cef9aac/stdout.log) |
| opt-acid_N34-DMSO-v1 | job_b895a58268254d5097936f67b18e9ac9 | completed | [native log](../outputs/execution_jobs/job_b895a58268254d5097936f67b18e9ac9/stdout.log) |
| opt-acid_N35-DMSO-v1 | job_f37084a02918476bbaf4c90daddcfc62 | completed | [native log](../outputs/execution_jobs/job_f37084a02918476bbaf4c90daddcfc62/stdout.log) |
| opt-neutral-DMSO-v1 | job_c27f5aa1bd19497ebd50822bda63f704 | completed | [native log](../outputs/execution_jobs/job_c27f5aa1bd19497ebd50822bda63f704/stdout.log) |
| opt-acid_O10-DMSO-v1 | job_8e4b471a53964a3d80c2fb9db812a163 | completed | [native log](../outputs/execution_jobs/job_8e4b471a53964a3d80c2fb9db812a163/stdout.log) |
| opt-acid_O10-water-v1 | job_b699e2669b9c47d0bf552717117aea85 | completed | [native log](../outputs/execution_jobs/job_b699e2669b9c47d0bf552717117aea85/stdout.log) |
| opt-TMS-DMSO-v1 | job_5c27a2a3f3014d8f9e30e20f02bd17c0 | completed | [native log](../outputs/execution_jobs/job_5c27a2a3f3014d8f9e30e20f02bd17c0/stdout.log) |
| opt-neutral-water-v1 | job_ce1a661cd8f64871b58acfa11bf65850 | completed | [native log](../outputs/execution_jobs/job_ce1a661cd8f64871b58acfa11bf65850/stdout.log) |
| opt-base_N11_N12-DMSO-v1 | job_fd3a479ae36f420cb70e744b37a89f03 | completed | [native log](../outputs/execution_jobs/job_fd3a479ae36f420cb70e744b37a89f03/stdout.log) |
| opt-base_O57_O58-DMSO-v1 | job_9eef2c6ad4ef448394f1d2732de8190b | completed | [native log](../outputs/execution_jobs/job_9eef2c6ad4ef448394f1d2732de8190b/stdout.log) |
| opt-hydrazone_two-water-v1 | job_c132c7ab4cad491c867c1326b4f93c28 | completed | [native log](../outputs/execution_jobs/job_c132c7ab4cad491c867c1326b4f93c28/stdout.log) |
| opt-hydrazone_one-DMSO-v1 | job_05d5256c3c204b828bae23afc761b27f | completed | [native log](../outputs/execution_jobs/job_05d5256c3c204b828bae23afc761b27f/stdout.log) |
| opt-base_N11_N12-water-v1 | job_82f2f6f914df425184038617028b72c3 | completed | [native log](../outputs/execution_jobs/job_82f2f6f914df425184038617028b72c3/stdout.log) |
| nmr-acid_N34-v1 | job_149b2c3b39aa49c79ab6507791ae96a7 | failed | [native log](../outputs/execution_jobs/job_149b2c3b39aa49c79ab6507791ae96a7/stdout.log) |
| nmr-acid_N35-v1 | job_3eef2c3085884c69ab5a92247aa7bf43 | failed | [native log](../outputs/execution_jobs/job_3eef2c3085884c69ab5a92247aa7bf43/stdout.log) |
| nmr-neutral-v1 | job_a70429f12eab42e19e5a8b05759ece32 | failed | [native log](../outputs/execution_jobs/job_a70429f12eab42e19e5a8b05759ece32/stdout.log) |
| opt-base_O57_O58-water-v1 | job_2e7c4a3d9417497a96ac41bcae616938 | completed | [native log](../outputs/execution_jobs/job_2e7c4a3d9417497a96ac41bcae616938/stdout.log) |
| nmr-acid_O10-v1 | job_82ff3ef21ec14afaa2c29a4a6f28fe64 | failed | [native log](../outputs/execution_jobs/job_82ff3ef21ec14afaa2c29a4a6f28fe64/stdout.log) |
| nmr-TMS-v1 | job_298fe2f904b24259ac4de39c2324cabe | failed | [native log](../outputs/execution_jobs/job_298fe2f904b24259ac4de39c2324cabe/stdout.log) |
| opt-hydrazone_one-water-v1 | job_90f05e260b594100aafbb332585d0847 | completed | [native log](../outputs/execution_jobs/job_90f05e260b594100aafbb332585d0847/stdout.log) |
| nmr-base_N11_N12-v1 | job_a7d58d136ac14dbe88268997c434ebe3 | failed | [native log](../outputs/execution_jobs/job_a7d58d136ac14dbe88268997c434ebe3/stdout.log) |
| nmr-base_O57_O58-v1 | job_556caece0db24dedad2495dfb3528d1a | failed | [native log](../outputs/execution_jobs/job_556caece0db24dedad2495dfb3528d1a/stdout.log) |
| opt-hydrazone_two-DMSO-v1 | job_79309faa9c3545d88895e7656deaeb95 | completed | [native log](../outputs/execution_jobs/job_79309faa9c3545d88895e7656deaeb95/stdout.log) |
| nmr-hydrazone_one-v1 | job_3243749d261242bcbbd2e6092cdebdd3 | failed | [native log](../outputs/execution_jobs/job_3243749d261242bcbbd2e6092cdebdd3/stdout.log) |
| opt-base_O57-water-v1 | job_86b435b750e14bda887121554c1d11a9 | completed | [native log](../outputs/execution_jobs/job_86b435b750e14bda887121554c1d11a9/stdout.log) |
| opt-base_O57-DMSO-v1 | job_a4c1b6fefedd4a10bb1fd84de5964cf2 | completed | [native log](../outputs/execution_jobs/job_a4c1b6fefedd4a10bb1fd84de5964cf2/stdout.log) |
| nmr-neutral-v2 | job_eb65c16e5b5844f89927b7954a1646cc | completed | [native log](../outputs/execution_jobs/job_eb65c16e5b5844f89927b7954a1646cc/stdout.log) |
| nmr-acid_N34-v2 | job_a4ac6cbe8f2f4552b1a17e5b4f25a289 | completed | [native log](../outputs/execution_jobs/job_a4ac6cbe8f2f4552b1a17e5b4f25a289/stdout.log) |
| nmr-acid_N35-v2 | job_339b6b2d6c1e4cd5b06dfc1238164fd3 | completed | [native log](../outputs/execution_jobs/job_339b6b2d6c1e4cd5b06dfc1238164fd3/stdout.log) |
| nmr-acid_O10-v2 | job_019f0a2f6d4e4bd2a65455748af835f0 | completed | [native log](../outputs/execution_jobs/job_019f0a2f6d4e4bd2a65455748af835f0/stdout.log) |
| nmr-TMS-v2 | job_022a59064f154c0181ee201a3a436b52 | completed | [native log](../outputs/execution_jobs/job_022a59064f154c0181ee201a3a436b52/stdout.log) |
| td-acid_N35-water-v1 | job_edc9e2fdd995464abc3862a00c965520 | failed | [native log](../outputs/execution_jobs/job_edc9e2fdd995464abc3862a00c965520/stdout.log) |
| td-acid_N34-v1 | job_7b5529251fa34e2e802f4fd92faffd9d | failed | [native log](../outputs/execution_jobs/job_7b5529251fa34e2e802f4fd92faffd9d/stdout.log) |
| td-acid_O10-v1 | job_e9d305dc6f4645d1a1289220cc6e36f6 | failed | [native log](../outputs/execution_jobs/job_e9d305dc6f4645d1a1289220cc6e36f6/stdout.log) |
| td-neutral-v1 | job_75f3c2ecc6d5432d82ad4ad6cc285825 | failed | [native log](../outputs/execution_jobs/job_75f3c2ecc6d5432d82ad4ad6cc285825/stdout.log) |
| nmr-base_N11_N12-v2 | job_a287639184544002a2acc30ec5aeb063 | completed | [native log](../outputs/execution_jobs/job_a287639184544002a2acc30ec5aeb063/stdout.log) |
| td-base_O57_O58-v1 | job_b8259b269f4d4beb82b96750914264e9 | failed | [native log](../outputs/execution_jobs/job_b8259b269f4d4beb82b96750914264e9/stdout.log) |
| nmr-base_O57_O58-v2 | job_1ef36b1f0c3f4f17a6f2e0175751c894 | completed | [native log](../outputs/execution_jobs/job_1ef36b1f0c3f4f17a6f2e0175751c894/stdout.log) |
| nmr-hydrazone_two-v1 | job_97cfe316fd6c4f16a4a0151875c98cb3 | completed | [native log](../outputs/execution_jobs/job_97cfe316fd6c4f16a4a0151875c98cb3/stdout.log) |
| nmr-hydrazone_one-v2 | job_3dc3ffe7eb0148639b3e4b43fc6e571a | completed | [native log](../outputs/execution_jobs/job_3dc3ffe7eb0148639b3e4b43fc6e571a/stdout.log) |
| nmr-base_O57-v1 | job_cccfdd0abf154f0d8d453ad87f46cf3f | completed | [native log](../outputs/execution_jobs/job_cccfdd0abf154f0d8d453ad87f46cf3f/stdout.log) |
| td-base_N11_N12-v1 | job_c8cf3c41d75049ae8cc46475ae1c8a4a | failed | [native log](../outputs/execution_jobs/job_c8cf3c41d75049ae8cc46475ae1c8a4a/stdout.log) |
| td-hydrazone_two-v1 | job_b3b41c84088846f3b954dd796e3469e4 | failed | [native log](../outputs/execution_jobs/job_b3b41c84088846f3b954dd796e3469e4/stdout.log) |
| tda-screen-neutral-pbe0-svp-v1 | job_a619da3b9ea846bf984f0505f37450ae | completed | [native log](../outputs/execution_jobs/job_a619da3b9ea846bf984f0505f37450ae/stdout.log) |
| tda-screen-base_O57_O58-pbe0-svp-v1 | job_74834a9ae6c1470e9aff5c0c27c0185e | completed | [native log](../outputs/execution_jobs/job_74834a9ae6c1470e9aff5c0c27c0185e/stdout.log) |
| tda-screen-base_O57-pbe0-svp-v1 | job_e4c6aa375e054014ab77b84d5d59429c | completed | [native log](../outputs/execution_jobs/job_e4c6aa375e054014ab77b84d5d59429c/stdout.log) |
| tda-screen-acid_N34-pbe0-svp-v1 | job_d41b4e5ddfa64fc1b5a276e3d21d640b | completed | [native log](../outputs/execution_jobs/job_d41b4e5ddfa64fc1b5a276e3d21d640b/stdout.log) |
| tda-screen-acid_N35-pbe0-svp-v1 | job_16bf477a9af64207ac22c119f590d4d3 | completed | [native log](../outputs/execution_jobs/job_16bf477a9af64207ac22c119f590d4d3/stdout.log) |
| tda-screen-acid_O10-pbe0-svp-v1 | job_decde873d43e4281b291caf8ea8bfe0c | completed | [native log](../outputs/execution_jobs/job_decde873d43e4281b291caf8ea8bfe0c/stdout.log) |
| tda-screen-hydrazone_one-pbe0-svp-v1 | job_7a90dd6c151b4e53b74165f8eed5921e | completed | [native log](../outputs/execution_jobs/job_7a90dd6c151b4e53b74165f8eed5921e/stdout.log) |
| tda-screen-hydrazone_two-pbe0-svp-v1 | job_531f8ef678b94fe8acf05913f9625e65 | completed | [native log](../outputs/execution_jobs/job_531f8ef678b94fe8acf05913f9625e65/stdout.log) |
| tda-screen-base_N11_N12-pbe0-svp-v1 | job_54e4bcb56e814ea39e21764c7fe8b732 | completed | [native log](../outputs/execution_jobs/job_54e4bcb56e814ea39e21764c7fe8b732/stdout.log) |
| freq-neutral-water-v1 | job_1a1c01fc475d4fccb0dd127c0d5debcd | completed | [native log](../outputs/execution_jobs/job_1a1c01fc475d4fccb0dd127c0d5debcd/stdout.log) |
| freq-hydrazone_one-water-v1 | job_12a90576ebf8420c9f93fef54f97202e | completed | [native log](../outputs/execution_jobs/job_12a90576ebf8420c9f93fef54f97202e/stdout.log) |
| freq-hydrazone_two-water-v1 | job_562d99932c294209babb54bcb3ff9d15 | completed | [native log](../outputs/execution_jobs/job_562d99932c294209babb54bcb3ff9d15/stdout.log) |
| td-hydrazone_one-v1 | job_98de2825856f43b887fae4cc522caebe | failed | [native log](../outputs/execution_jobs/job_98de2825856f43b887fae4cc522caebe/stdout.log) |
| td-base_O57-v1 | job_1dfea2b32bb44cbf86ffdd49667252dc | failed | [native log](../outputs/execution_jobs/job_1dfea2b32bb44cbf86ffdd49667252dc/stdout.log) |
