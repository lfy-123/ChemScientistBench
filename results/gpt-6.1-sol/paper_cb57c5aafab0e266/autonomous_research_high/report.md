Probe P responds through three different molecular perturbations: sulfur addition changes the covalent conjugation network; the peroxide trigger can remove the N-benzyl substituent and introduce a quinoline acid–base equilibrium; increased viscosity can restrict electronically consequential motion in the intact dye. Conjugation and charge redistribution provide a common framework, but **a universal “ICT/PET is switched off” explanation does not survive the state-by-state comparison**. Local, delocalized and charge-transfer (CT) excitations coexist, and their ordering depends on chemical state and functional.

The most stable **neutral bisulfite-addition endpoint tested**, BShydro35, has S–C35 bonding, an added H at C34, a saturated 34–35 bridge, quinolinium N39(+1), and SO3(−1): a neutral zwitterion. The lowest tested **anionic** endpoint instead has S attached at A10, neutral nonaromatic N39, and net charge −1 (BS10). These are different chemical models, not interchangeable drawings. Peroxide-responsive release gives neutral quinoline Q after breaking N39–C40; protonated QH+ is a necessary alternative in buffered solution. The intact E-P cation is the viscosity-responsive molecular species.

These assignments support distinguishable electronic responses, with the limits below. They do not identify a unique experimental sulfur regioisomer, establish reaction kinetics, determine mixed-solvent protonation fractions, or calculate the supplied green/orange/red fluorescence emissions. In particular, the calculated absorption ranking is conditional on chemical state; it must not be forced to reproduce an emission-color ordering.

The supplied parent graph was used without truncating the triphenylamine, tricyclic core, linker, quinolinium or boronobenzyl substituent. Maps 1–14 correspond to A1–A14. Bromide remains part of the salt identity but is omitted from the quantum chromophore as a solvent-separated spectator; P is explicitly charge +1, singlet. PBS counterions/protons provide charge balance for other ionic models. The starting E configuration is retained in P, the peroxide family and all intact torsion controls. The original linker double bond is consumed in the bridge-addition hypotheses; no E/Z isomerization is invoked as a viscosity mechanism.

Independent graph/conformer screening preceded ground-state refinement, then matched absorption and spatial-state analysis, followed by functional, solvent and protonation controls. RDKit ETKDGv3 used seed 2907 and up to eight conformers per model, with MMFF94s where parameterized and UFF otherwise. GFN2-xTB 6.7.1 tight optimizations used ALPB(DMSO). These screens supplied starting structures, not solution populations. ORCA 6.1.1 r2SCAN-3c/TightSCF/CPCM(DMSO) refined the geometries, with SCF MaxIter 300 and geometry MaxIter 250. All endpoints reported below terminated normally and satisfied optimization convergence. Atom order/elements, declared charge/singlet spin, proton attachment, diagnostic distances and dihedrals were checked in managed analysis. No frequencies were calculated, so these are converged endpoints rather than certified minima. Finite conformer screening does not establish a global minimum over all possible products.

Primary spectra use CAM-B3LYP/def2-SVP/def2-J RIJCOSX, TightSCF, singlet Tamm–Dancoff response, 30 roots, ETol=RTol=10−6, MaxIter 150 and MaxDim 6, in CPCM(DMSO), on r2SCAN-3c geometries. PBE0/def2-SVP and fixed-geometry CPCM(water) controls use 15 roots with otherwise matched settings. Every retained spectrum extends beyond the 400 nm boundary with at least 0.5 eV margin; all roots, including weak low states and UV transitions, remain in the native outputs and assembled stick tables.

The experimental temperature is unspecified. The analyte experiments use 50 μmol L−1 probe in pH 7.4 PBS/50% DMSO; the viscosity series uses PBS/glycerol. Continuum DMSO is a polar reference and water a sensitivity limit. Neither represents specific mixed-solvent hydrogen bonding, phosphate, ionic strength, contact Br− pairs, aggregation or glycerol viscosity. Electronic endpoints and vertical spectra carry no thermal or ensemble weighting.

**Chemical-state evidence.** The sulfur models test addition at A8, A10, linker C34/C35 and quinolinium Q2/Q4, with explicit proton placements. The bookkeeping is P+ + SO3²− → BS− for the anionic family, and P+ + HSO3− → BSH(0) for the neutral family. Reagent naming alone does not fix the product charge in a buffered medium. The sulfonate is deprotonated in the zwitterions; sulfonic-acid and protonated nonaromatic N alternatives were also optimized.

| Fixed composition/charge | Model and S attachment / proton placement | Relative electronic energy (kcal mol−1) |
|---|---|---:|
| C55H50BN2O6S− | BS10: S–A10, neutral quinonoid N | 0.00 |
| same | BSQ2: S–Q2 (map 38) | 2.79 |
| same | BS34: S–C34 | 4.75 |
| same | BSQ4: S–Q4 (map 36) | 7.40 |
| same | BS8: S–A8 | 10.30 |
| C55H51BN2O6S, neutral | BShydro35: S–C35, H–C34, N+/SO3− | 0.00 |
| same | BShydro34: S–C34, H–C35 | 5.82 |
| same | BShydro10: S–A10, H–A9 | 6.87 |
| same | BShydro8: S–A8, H–A11 | 10.86 |
| same | BS10acid / BS34acid: O-protonated sulfonic acids | 24.00 / 26.08 |
| same | BSQ2NH / BS10NH / BS34NH: N-protonated alternatives | 30.06 / 33.23 / 38.06 |

The comparisons use ΔE=(E_i−E_min)×627.509474 kcal mol−1 per hartree, within each separately listed composition/charge. For example, E(BS10)=−3109.562180015288 Eh and E(BSQ2)=−3109.557741601911 Eh give +2.78515 kcal mol−1 for BSQ2. E(BShydro35)=−3110.039242572048 Eh and E(BShydro10)=−3110.028287042487 Eh give +6.87470 kcal mol−1 for BShydro10. These are isomer/protomer electronic differences, not formation free energies, equilibrium product ratios or kinetic selectivities. The late A10 control changed the provisional anionic ranking; the final ranking includes it.

The structural change is real in the optimized coordinates. P has C34–C35=1.380 Å. BShydro35 has C34–C35=1.556 Å and C35–S=1.878 Å, consistent with bridge saturation and interruption of through-bond conjugation. BS10 has A10–S=1.904 Å and A9–A10=1.490 Å, with bond redistribution through the remaining conjugated chain. A sulfur response therefore need not be represented solely as addition to a generic styryl bond.

Proton location matters as much as nominal charge. For a fixed S site, the electronic comparison B− + pyridinium+ → BH + pyridine gives +8.27 kcal mol−1 for BS10acid, +17.50 for BS10NH, but −8.85 for carbon-protonated BShydro10. BS34 gives +5.60 for its sulfonic acid, +17.58 for N protonation, and −14.66 for carbon-protonated BShydro34. Thus protonating oxygen or the nonaromatic N is not an adequate surrogate for all neutral forms. These comparisons use [E(BH)+E(pyridine)−E(B−)−E(pyridinium+)]×627.509474. They omit thermal, entropy and mixed-solvent calibration and are not pKa values. No cross-S-regioisomer comparison is interpreted as an acidity measurement. Together, the finite endpoint set favors the bridge zwitterion as the neutral representative while retaining BS10 as the distinct anionic representative; the actual reaction's site/populations remain unproven by endpoint energies.

For peroxide, oxidative deboronation of the para aryl B(pin) group gives a phenol/phenolate trigger, enabling a para-benzyl self-immolation account for N39–C40 cleavage. The modeled chromophore products are Q(0) and QH(+1), not a different truncated dye scaffold. Phenolate(0) → Q(0) + para-quinone methide(0), or protonated phenol(+1) → QH(+1) + quinone methide(0), are atom/charge bookkeeping descriptions. Peroxide consumption, boron byproducts, quinone methide formation and their reaction energetics/pathways were not calculated. The claim is a chemically specific endpoint interpretation, not a computed elementary mechanism.

The oxidation-only phenol band is 542.1 nm versus P at 544.7 nm; phenolate is 528.9 nm. Consequently, remote boronate oxidation alone gives little primary spectral displacement. N-debenzylated Q is markedly different (447.4 nm), whereas QH+ remains close to P (536.7 nm). The acid–base check Q + pyridinium+ → QH+ + pyridine yields −6.96772 kcal mol−1 in DMSO and −6.75819 in water using optimized r2SCAN-3c endpoints. For DMSO, [−1804.562130758633−248.226628821539−(−1804.099026715873)−(−248.678629097742)]×627.509474 gives the reported value. Proton affinity therefore cannot be ignored, but these uncalibrated electronic comparisons do not determine Q/QH+ fractions at pH 7.4. The orange-response account is release of this chemically different acid–base family; the exact orange emission is not independently reproduced here.

**Consistent absorption comparison.** The primary main band is the maximum of A(E)=Σ_i f_i exp[−(E−E_i)²/(2σ²)]/(σ√(2π)), with FWHM=0.25 eV and σ=FWHM/(2√(2 ln 2)), restricted to hc/750≤E≤hc/400; hc=1239.841984 eV nm. The 0.001 eV grid includes the exact 400/750 nm endpoints. Wavelength is an axis conversion of this energy density, without a wavelength-density Jacobian. FWHM 0.15/0.35 eV tests definition sensitivity. “Main” below never means an emission maximum or automatically S1.

| Model, CAM-B3LYP/DMSO | S1 energy (eV), wavelength (nm) | S1 oscillator strength | Main visible envelope (nm) | Important additional feature |
|---|---|---:|---:|---|
| P(+1) | 2.27626, 544.7 | 1.68753 | 544.7 | S2 376.1 nm, f=0.48154; S3 334.7 nm, f=0.70002 |
| Q(0) | 2.77057, 447.5 | 1.50719 | 447.4 | Bright neutral released chromophore |
| QH(+1) | 2.31031, 536.7 | 1.63365 | 536.7 | Protonated released chromophore resembles P |
| BS10(−1) | 2.96857, 417.7 | 1.54878 | 417.6 | Bright right-side conjugated-network excitation |
| BShydro35(0) | 2.51594, 492.8 | 0.00778 | 492.8 | Strong S3 at 353.8 nm, f=0.78318; full-envelope maximum 354.2 nm |
| BShydro34(0) | 2.72162, 455.6 | 0.05622 | 455.5 | Strong S2 at 356.2 nm, f=1.09663 |
| BShydro10(0) | 2.87653, 431.0 | 1.55046 | 430.9 | Bright core-addition alternative |
| BS34(−1) | 3.41620, 362.9 | 1.20593 | 400.0, boundary | UV tail; no resolved visible stick |

![Identically broadened absorption of explicit response models](images/absorption_responses.png)

At the primary definition, the neutral representatives give λ_main(P)>λ_main(BShydro35)>λ_main(Q); the anionic sulfur comparison gives λ_main(P)>λ_main(Q)>λ_main(BS10). Including QH+ instead of Q moves the peroxide band near P. Thus there is no chemical-state-independent three-color absorption ranking. BShydro35's weak 492.8 nm feature wins within the visible window at widths 0.15 and 0.25 eV, but its strong UV tail moves the constrained maximum to 400 nm at 0.35 eV. Reporting only “493 nm absorption” would hide this instability. BS34, BS8, BSQ4 and the 90° acceptor control likewise have boundary maxima in appropriate comparisons; a boundary maximum is not a newly created 400 nm resonance. All 29 species/method/conformer spectra, full sticks, strengths, coverage and linewidth results are retained in the analysis artifact and the accompanying absorption table.

The functional control is material. PBE0 puts P S1 at 1.97626 eV (627.4 nm, f=0.83501), but the stronger S2 at 2.41615 eV (513.1 nm, f=1.16372) defines the 513.2 nm envelope maximum. Q and QH+ main bands become 503.0 and 506.9 nm. BS10 remains distinctly higher energy, with its main band at 442.0 nm. BShydro35 has weak S1 at 707.7 nm (f=0.00792) and S2 at 548.5 nm (f=0.00853), while strong S3 is at 399.8 nm (f=0.78855), giving a 400 nm visible boundary maximum. BShydro10 similarly has a weak PBE0 S1 at 577.7 nm (f=0.00449) but its main band is 462.6 nm. These results prohibit equating the lowest state with the main absorption, and limit quantitative wavelength confidence.

Water-continuum CAM controls give main bands P 537.7, Q 443.9, QH+ 529.2, BS10 413.8 and BShydro10 426.6 nm; BShydro35 retains its weak 492.8 nm feature at the primary width. This tested continuum change is smaller than the major functional/state-ordering changes. It is not a validation of specific PBS/DMSO or glycerol solvation.

![Functional control: identical energy broadening](images/functional_validation.png)

**Spatial electronic evidence and the common explanation's limits.** ORCA NTO coefficients, AO labels and overlap matrices were exported and analysed with symmetric Löwdin populations, using all printed pairs at weight ≥10−5. CᵀSC norms were verified; retained pair-weight sums exceed 0.99. Fragment populations include attached H atoms. Centroid separation d is the distance between population-weighted atomic hole/electron centroids; overlap Ω=Σ_a√(h_a e_a). These partition-dependent descriptors compare redistribution; they are not electron-transfer rates.

| Species/state, primary CAM calculation | d (Å) | Ω | Spatial account |
|---|---:|---:|---|
| P S1, visible main band | 1.205 | 0.760 | Core/linker-to-quinolinium redistribution; quinoline electron population 40.6% versus hole 17.9%; TPA hole only 7.5% |
| P S2, 376.1 nm | 7.030 | — | Strong TPA donation: 77.9% hole versus 7.1% electron on TPA |
| P S3, 334.7 nm | 0.407 | — | Comparatively local state |
| Q S1, visible main band | 0.744 | 0.889 | More local core-dominated transition; weaker redistribution toward neutral quinoline |
| QH+ S1, visible main band | 1.166 | 0.763 | Similar to P; quinoline electron 40.1%, hole 18.1% |
| QH+ S2, UV | 6.963 | 0.556 | TPA donation, like P's higher state |
| BS10 S1, visible main band | 0.485 | 0.888 | Overlapping right-side core/linker/quinoline excitation; not a pure isolated-core state |
| BS10 S2 / S3, UV | 2.358 / 4.826 | 0.645 / 0.377 | Other redistribution patterns survive S addition |
| BShydro35 S1, weak visible | 3.216 | 0.222 | Core hole 88.5%, quinolinium electron 91.2%: pronounced interfragment CT despite a saturated bridge |
| BShydro35 S3, strong UV | 0.614 | 0.901 | Comparatively local core excitation |
| P acceptor90 S1 / S2 | 5.045 / 0.339 | 0.315 / 0.915 | Weak separated CT followed by bright local UV excitation |

The parent already contains electronically different states. Its visible state is not dominated by TPA donation, although a higher UV state is. Neutralizing the quinolinium through release to Q reduces redistribution, but protonating Q restores a parent-like state. Sulfur saturation removes through-bond π coupling while leaving fragments that can still support a low, weak CT excitation. BS10 retains a bright overlapping transition on its remaining conjugated network. These distinctions explain why “less conjugation” can help describe some spectral shifts while “all ICT/PET suppressed” fails across states and species. No separate PET rate, redox cycle or quantitative quenching channel has been established.

PBE0 further limits a unique low-state assignment: its P S1 has a 65.6% TPA hole, d=6.473 Å and Ω=0.526, whereas S2 has d=3.444 Å and Ω=0.687. CAM's lowest bright state and PBE0's lowest state therefore do not have identical spatial character. The robust conclusion is the availability of multiple local/CT configurations controlled by conjugation and charge; precise ordering is method dependent.

**Static viscosity account.** The unconstrained parent is trans across the linker (11–34–35–36 dihedral −179.32°). Its donor–core dihedral 3–4–15–16 is −148.48°, and the linker–quinolinium dihedral 34–35–36–37 is 8.86°. Constraining the latter single-bond torsion to 90.00° retains an E linker (177.87°) while lengthening C35–C36 from 1.420 to 1.475 Å and reorganizing adjacent bond alternation. This supplies structural evidence of reduced conjugation without changing molecular identity.

| Intact P conformation | Relative ground electronic energy (kcal mol−1) | S1 wavelength (nm), f | Main visible envelope (nm) |
|---|---:|---|---:|
| Relaxed parent | 0.00 | 544.7, 1.68753 | 544.7 |
| Donor–core 0° | 1.35 | 554.2, 1.66693 | 554.2 |
| Donor–core 90° | 4.45 | 520.1, 1.76475 | 520.1 |
| Linker–quinolinium 90° | 12.41 | 456.8, 0.02149 | 400.0, UV-tail boundary |

For acceptor90, the brighter S2 lies at 381.9 nm with f=1.34880, while S1 is the separated CT state described above. Donor twisting does not similarly extinguish the primary transition. Thus “all rotations quench identically” is unsupported. The calculations show actual rotors, reduced conjugation and electronic alternatives that make restriction of motion a plausible static explanation for enhanced red fluorescence of intact P. The +12.41 kcal mol−1 constrained ground-state value is not an excited-state barrier, a Boltzmann population in glycerol, or a rate. No claim is made that ground-state 90° conformers are appreciably populated. Excited-state accessibility and nonradiative branching were not simulated; glycerol's simultaneous polarity/hydrogen-bonding/aggregation effects remain possible contributions.

![Conformation-dependent absorption of intact E-P](images/intact_probe_torsions.png)

The strongest supported interpretation is therefore chemical/electronic differentiation, with a limited common framework. Bisulfite forms a conjugation-changing adduct; peroxide can release a different N-substitution/acid–base family; viscosity acts on conformational freedom of the original dye. The supplied channel enhancements are compatible with these different molecular responses, but vertical absorption and endpoint calculations do not independently prove their precise emission colors or brightness. The broadening and charge-state counterexamples are retained rather than choosing a species or functional to match a target color.

The final source-linked spectral/state analysis is `outputs/execution_jobs/job_504aee241bfc497194077baab0faa4cf/outputs/final_spectral_summary.json`; complete sticks are in its `outputs/all_excitation_sticks.json` and per-species CSVs in `outputs/stick_tables/`. The final mapped geometries, energies, proton attachments, distances, dihedrals and source-native paths are indexed in `outputs/execution_jobs/job_db97bf1d681a44419483d6ae499654a0/outputs/final_all_endpoints.json`. The two-solvent Q/QH+ comparison is `outputs/execution_jobs/job_a6d549fbf12f4fc0a6c49f14a4276769/outputs/quinoline_acidbase_solvents.json`. `results.json` links numerical evidence IDs to original native logs, inputs, geometries and NTO exports; artifacts retain their original job directories. Model construction and all numerical analysis ran as managed Chemistry MCP native/program jobs. No unmanaged scientific interpreter was used.

Resource use stayed within 48 CPU cores, 204800 MiB and zero GPUs. xTB screens used four cores; most DFT/TD jobs eight cores with 24000 MiB reservations, and selected 30-state jobs sixteen cores with 48000 MiB. Independent jobs were queued and run concurrently. Saved terminal tool responses cover 141 unique jobs with 2109280.74 measured user+system CPU seconds (585.91 CPU hours); this is a coverage-limited sum, not elapsed research time. The largest reported per-job RSS in this evidence is 32560320 KiB. Native ORCA logs sum to 436126.787 wall seconds over 58 records; concurrent wall times overlap. Details are in `outputs/execution_jobs/job_e7bd659f6a934d5f902f94e680e9ec81/outputs/measured_resources.json` and the endpoint runtime records.

Two initial NTO analysis pilots failed because of a dashed-header parser boundary and an unhandled ORCA coordinate-unit string (`Angs`); corrected analyses were validated and reused. Their logs remain under `job_5f0458244e944c1aa49a9a72424aff7e` and `job_44987478562144008373caadf455d6f2`. Some pre-execution file-path requests were rejected and corrected before calculation. The infrastructure interruption was recovered by querying saved jobs/submissions; no calculation was resubmitted to replace a lost response. All scientific native calculations needed for the conclusions reached terminal success; successful execution was followed by the explicit chemistry/state checks described above.
