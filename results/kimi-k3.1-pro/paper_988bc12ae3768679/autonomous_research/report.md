# Dye 2a: proton exchange versus internal quinone/hydrazone rearrangement

## Conclusion

The acid and base observations do **not** require one common charged-species assignment. Among the seven models actually calculated, the **parent-like neutral azo/enol form is the best acid optical candidate**, while the **two-arm neutral quinone/hydrazone is the best joint base candidate**. The latter relocates H60 from O57 to N34 and H59 from O58 to N33 and changes the two phenol/azo arms to quinone/hydrazone bonding without changing the neutral proton count. It therefore supplies a concrete unchanged-inventory explanation of the main optical and NMR switch.

This is not a unique population assignment. Phenolate monoanion/dianion and the one-arm quinone remain alternatives; the absolute NMR shifts and some optical roots disagree significantly with observation. Water optical spectra and DMSO NMR are separate environments and need not be dominated by the same microspecies.

## Evidence map and reproducibility

- Model construction and proton/electron bookkeeping: `job_2b09c94134f14566844a71237561be13`; `model_inventory`.
- All seven ten-root water spectra: `job_5751433b324e4c529e9e47ca917422a7`; `optical_summary`. Native job IDs are in `results.json`.
- Final TMS-referenced per-nucleus NMR analysis: `job_024c1871d30e4f54b18bbd27c670bc58`; `integrated_nmr`. The old xTB subsection of this file is superseded.
- NTO functional-region analysis: `job_215b0894cee643cebfef2b0bac98d1f1`; `nto_summary`.
- Matched GFN2/ALPB(water) energy extraction: `job_a28234a738b84409808b9bfc593dd696`; `matched_energies`.
- Converged GFN2 TMS geometry and final ORCA reference: `job_8146430f499647cbbd06ce46434a2b83`, `job_ef6644c5cee34e8483689937948aff9c`.

Artifact paths and actual SHA256 digests are listed in `report/results.json`; native files remain at their original `outputs/execution_jobs/<job_id>/` paths.

## Models and proton inventory

| Model | Formula / charge | Atoms | Electrons, spin | Proton/bond change |
|---|---:|---:|---|---|
| neutral | C30H20N6O4 / +0 | 60 | 274, singlet | Mapped parent; O57-H60 and O58-H59 phenols, N34=N35 and N33=N36 azo bonds. All 60 parent map IDs retained; H45/H46/H55/H56 are the tracked aromatic nuclei. |
| monoanion | C30H19N6O4- / -1 | 59 | 274, singlet | Remove coordinate-bearing phenolic H59 from O58 and place formal -1 charge on O58; H60/O57 phenol remains. 274 electrons, closed-shell singlet; tracked H maps unchanged. |
| dianion | C30H18N6O4-2 / -2 | 58 | 274, singlet | Remove coordinate-bearing H59/O58 and H60/O57; formal -1 charge at each phenolate oxygen. 274 electrons, closed-shell singlet; tracked H maps unchanged. |
| quinone_one | C30H20N6O4 / +0 | 60 | 274, singlet | Relocate H60 from O57 to inner azo N34; set N34-N35 single, N35=C47, C54=O57, C48=C50 and C52=C49. C30N6O4 heavy-atom connectivity unchanged; H59 remains on O58; 274 electrons, singlet. |
| quinone_two | C30H20N6O4 / +0 | 60 | 274, singlet | Apply the one-arm H60 O57-to-N34 quinone/hydrazone change and additionally H59 O58-to-N33 with N33-N36 single, N36=C37, C44=O58, C38=C40 and C42=C39. Neutral C30H20N6O4, 274 electrons, singlet; all maps retained. |
| monocation | C30H21N6O4+ / +1 | 61 | 274, singlet | Add explicit coordinate-bearing H100 to inner azo N34, formal +1 on N34. Parent H atoms retained; 274 electrons, singlet. |
| dication | C30H22N6O4+2 / +2 | 62 | 274, singlet | Add explicit H100 to N34 and H101 to N33 with formal +1 at each N. Parent H atoms retained; 274 electrons, singlet. |

All dye models retain the C30N6O4 heavy-atom skeleton and 274 electrons. Proton addition/removal changes atom count and charge together; quinone models instead preserve all 60 atoms and neutral charge. No same-formula energy is treated as a pKa or solution free energy.

## Aqueous optical response

**Convention.** wB97X-D3BJ/def2-SVP full TDDFT, ten singlet roots, `tda false`, TightSCF and ground-state-equilibrated CPCM(water), without an LR-CPCM response flag. Geometries are GFN2/tight/ALPB(water) optimized. Oscillator strength is the printed electric-dipole value. "Dominant" below means the largest oscillator strength among the ten roots, not a fitted or broadened experimental maximum.

| Model | Dominant root | Wavelength (nm) | Energy (eV) | Oscillator strength | Other important allowed roots |
|---|---|---:|---:|---:|---|
| neutral | S4 | 316.0 | 3.923652 | 1.673421 | S1 388.9, f=0.130737 |
| monoanion | S1 | 660.7 | 1.876517 | 1.178288 | S2 492.5, f=0.628894; S4 420.6, f=1.152458 |
| dianion | S1 | 557.8 | 2.222712 | 2.297112 | S4 429.8, f=0.794791 |
| quinone_one | S2 | 431.2 | 2.875655 | 1.175158 | S3 401.6, f=0.551652; S4 362.5, f=0.732612 |
| quinone_two | S1 | 431.7 | 2.872117 | 3.580140 | S6 337.3, f=0.330896 |
| monocation | S2 | 460.2 | 2.694304 | 2.193854 | S1 568.6, f=0.356787; S3 416.8, f=0.257073 |
| dication | S1 | 460.3 | 2.693599 | 3.458846 | S2 432.2, f=0.050707; S4 326.7, f=0.161557 |

### Acid assignment

The supplied pH 2 maximum is 350 nm. Neutral parent S4 is strongest at **316.0 nm**, 34 nm too blue, while weak S1 at **388.9 nm** lies on the other side. It is therefore a bracketing, not exact, parent-like assignment. By contrast, the tested N34-protonated monocation and N34/N33 dication have strong transitions at **460.2 nm (f=2.193854)** and **460.3 nm (f=3.458846)**. Those do not explain a 350 nm acid band. This rejects only the tested cation sites/models, not every possible acid microspecies.

### Base assignment and alternatives

The supplied pH 14 maximum is 440 nm. The two-arm neutral quinone/hydrazone has a very strong **S1 at 431.7 nm (2.872117 eV, f=3.580140)** and is the closest single dominant band. The one-arm neutral form also has **S2=431.2 nm, f=1.175158**, but additional roots and a less symmetric NMR pattern distinguish it.

The monoanion is a credible deprotonation alternative because S4=420.6 nm (f=1.152458) and S2=492.5 nm (f=0.628894) bracket 440 nm and its NMR change has the correct direction. However, its **strongest** root is S1=660.7 nm (f=1.178288), which is not represented by the supplied maximum. The dianion likewise has S4=429.8 nm (f=0.794791) but a stronger S1=557.8 nm (f=2.297112). These mismatches prevent selecting an anion solely because one root lies near 440 nm.

### Spatial electronic character

The table gives acceptor-minus-donor AO-Mulliken NTO weights for the dominant printed pair. Positive values indicate redistribution toward that functional region; they are basis-dependent descriptors, not measured charges.

| Transition | Important donor to acceptor regional change |
|---|---|
| neutral_s4 | central_heterocycle +0.1916; inner_phenyl_A_N34_side -0.0975; inner_phenyl_B_N33_side -0.0970; azo_B_N33_N36 +0.0028 |
| monoanion_s4 | inner_phenyl_A_N34_side -0.1372; central_heterocycle +0.0652; azo_A_N34_N35 +0.0521; inner_phenyl_B_N33_side +0.0441 |
| dianion_s1 | central_heterocycle +0.1974; azo_B_N33_N36 -0.0408; inner_phenyl_B_N33_side -0.0406; ring_B58_phenol_or_phenolate -0.0368 |
| quinone_two_s1 | central_heterocycle +0.1556; inner_phenyl_A_N34_side -0.0936; inner_phenyl_B_N33_side -0.0924; ring_A57_phenol_or_phenolate +0.0156 |
| dication_s1 | azo_B_N33_N36 +0.1439; azo_A_N34_N35 +0.1238; inner_phenyl_B_N33_side -0.1211; inner_phenyl_A_N34_side -0.1065 |

Neutral S4 is chiefly central-heterocycle localized: central weight rises from 0.6166 to 0.8082 (+0.1916), while both inner phenyl regions decrease. Quinone-two S1 instead has distributed donors over both arms and a central increase of +0.1556, with inner-phenyl changes -0.0936/-0.0924. Monoanion S4 has central +0.0652, azo A +0.0521, inner-phenyl A -0.1372 and phenol/phenolate ring A -0.0392; it is **not** a pure phenolate-to-azo excitation. Dianion S1 also redistributes toward the central region (+0.1974). Dication S1 moves weight toward both azo groups (+0.1238/+0.1439).

## DMSO/TMS proton NMR

**Convention.** PBE0/pcSseg-2 GIAO shieldings in CPCM(DMSO), TightSCF, on the same model geometries. Each nucleus was computed independently and referenced as `delta_i = sigma_TMS - sigma_i`. The final reference is the arithmetic mean of 12 TMS proton shieldings on a converged GFN2 geometry: **31.662833 ppm** (range 31.659-31.668 ppm). The four-nucleus group value is an **unweighted arithmetic mean** of H45,H46,H55,H56 after calculating each separately. The supplied signal is one group, not four resolved equal shifts.

### Absolute shifts and residuals

| Model | H45 | H46 | H55 | H56 | Mean (ppm) |
|---|---:|---:|---:|---:|---:|
| neutral | 7.781833 | 7.648833 | 7.717833 | 7.714833 | 7.715833 |
| monoanion | 6.872833 | 6.580833 | 7.515833 | 7.677833 | 7.161833 |
| dianion | 6.895833 | 6.717833 | 6.891833 | 6.733833 | 6.809833 |
| quinone_one | 7.500833 | 7.592833 | 6.927833 | 6.594833 | 7.154083 |
| quinone_two | 6.970833 | 7.054833 | 7.055833 | 6.970833 | 7.013083 |
| monocation | 7.708833 | 7.398833 | 7.687833 | 7.812833 | 7.652083 |
| dication | 7.686833 | 7.816833 | 7.807833 | 7.682833 | 7.748583 |

The calculated neutral mean is 7.715833 ppm versus supplied neutral 6.80 ppm: residual **+0.915833 ppm** (calculated minus supplied). No offset was fitted. Consequently the per-nucleus changes below and their directions are stronger evidence than the absolute site values.

### Acid minus neutral

The supplied change is 6.95-6.80 = **+0.15 ppm**.

| Candidate | delta H45 | delta H46 | delta H55 | delta H56 | Mean delta | Absolute acid residual |
|---|---:|---:|---:|---:|---:|---:|
| monocation | -0.073 | -0.250 | -0.030 | +0.098 | -0.06375 | +0.702083 |
| dication | -0.095 | +0.168 | +0.090 | -0.032 | +0.03275 | +0.798583 |

The monocation mean has the wrong sign; the dication has the correct sign but much smaller magnitude and mixed site signs. Absolute residuals remain large. Neither a protonation site nor a cation population is uniquely identified. Parent-like acid persistence is compatible with the optical comparison but not proven by NMR.

### Base minus neutral

The supplied change is 6.10-6.80 = **-0.70 ppm**.

| Candidate | delta H45 | delta H46 | delta H55 | delta H56 | Mean delta | Absolute base residual |
|---|---:|---:|---:|---:|---:|---:|
| monoanion | -0.909 | -1.068 | -0.202 | -0.037 | -0.55400 | +1.061833 |
| dianion | -0.886 | -0.931 | -0.826 | -0.981 | -0.90600 | +0.709833 |
| quinone_one | -0.281 | -0.056 | -0.790 | -1.120 | -0.56175 | +1.054083 |
| quinone_two | -0.811 | -0.594 | -0.662 | -0.744 | -0.70275 | +0.913083 |

All candidates give the observed upfield direction. The **two-arm quinone/hydrazone mean -0.70275 ppm** nearly equals the supplied -0.70 ppm and all four nuclei move upfield. The monoanion has asymmetric changes and mean -0.554 ppm; dianion has a larger mean -0.906 ppm; one-arm quinone is also asymmetric and averages -0.56175 ppm. This makes two-arm quinone the best tested joint candidate but does not turn a single mean match into a unique population proof, especially with the neutral systematic offset.

## Same-inventory thermodynamic boundary

With identical GFN2/tight/ALPB(water) settings and neutral singlet C30H20N6O4 compositions:

| Neutral form | Total electronic energy (Eh) | Relative to parent (kcal/mol) |
|---|---:|---:|
| neutral | -108.199831056997 | +0.000000 |
| quinone_one | -108.193351411425 | +4.066039 |
| quinone_two | -108.205309681533 | -3.437889 |

The two-arm form is lower and one-arm higher in this limited electronic-energy screen. This does **not** establish populations, barriers or free energies. The monoanion energy is not compared with these neutrals: different proton inventories require a balanced proton reference. No pKa or population prediction is made.

## What is distinguished, and what remains unresolved

1. **Net proton exchange is not uniquely necessary.** Actual optical and NMR calculations on two neutral quinone/hydrazone models reproduce the principal switch without changing neutral H count.
2. **The discriminating evidence is joint, not a single peak.** Two-arm quinone simultaneously gives a dominant 431.7 nm band and -0.70275 ppm mean change. Monoanion also has near-base roots and upfield NMR, but its strongest root is 660.7 nm and its NMR change is smaller. Dianion and one-arm quinone retain their own mismatches.
3. **Acid is assigned differently.** Parent-like neutral azo/enol is favored over the two calculated azo-N cations by optics; NMR does not identify a unique acid site or population.
4. **Absolute quantification is incomplete.** The neutral absolute NMR residual is +0.915833 ppm; acid/base model residuals remain substantial. Vertical transition wavelengths are not vibronic band maxima and no experimental uncertainty was provided.
5. **Scope is bounded.** The conclusion applies to the seven explicit models, not every possible protonation site, conformer, ion pair, neutral tautomer or solvent population.

## Failed or superseded work

- Early implicit-H cations had inconsistent odd-electron inventories and early hydrazone structures were not valid neutral keto/hydrazone Lewis models. Their spectra were excluded; corrected coordinate-bearing H100/H101 and quinone/hydrazone models were used.
- Idealized TMS produced a geometry artifact. ORCA TMS optimization `job_9a16cb89ab0d46629165b404fc3efeea` did not converge and printed no shielding summary; it was excluded. Final values use converged GFN2 TMS and a new ORCA single point.
- An initial TMS xTB submission staged the wrong input type and failed; it was replaced by explicit XYZ staging.
- An early integrated JSON contained a neutral xTB energy from a differently configured calculation. It is superseded by the matched energy table and is not used in this report.
- `job_7f424726783f4f4686502d46a8807980` failed only because the parser expected a nonliteral termination phrase; the corrected managed parser `job_a28234a738b84409808b9bfc593dd696` checked the actual finish markers.

## Resources

Aggregated programmatically from 91 saved outputs/execution_jobs/*/status.json records: sum of recorded per-job duration_seconds and duration*allocated cpu_cores. It is cumulative job time, not elapsed research-session wall time. engine_starts=49 counts recorded ORCA/xTB scientific-engine starts in native jobs and early optimize_geometry/calculate_excited_states Actions, excluding analysis scripts and orca_2json exports; includes failed/withdrawn attempts. Job IDs are retained in native status records. Cumulative recorded duration=17408.594 s; allocated core-time=37.981 core-hours.

## Limitations

- Only the specified N34/N33 cation sites, O58/O57 phenolate removals and one-/two-arm O-to-N quinone/hydrazone forms were calculated. Other protonation sites, conformers, neutral microspecies, ion pairs and explicit-solvent structures are not excluded.
- Calculated shifts have large absolute residuals: neutral +0.915833 ppm versus 6.80 ppm, and model acid/base residuals remain about +0.70 to +1.06 ppm. Trends and internal differences are more informative than absolute shifts; no empirical offset was fitted.
- The supplied NMR value is one signal group associated with four mapped nuclei, not four independently resolved identical measurements. Calculated nuclei were treated independently before an unweighted mean.
- Vertical TDDFT roots are not broadened spectra or experimental maxima. Neutral 316 nm versus acid 350 nm, monoanion 660.7 nm strongest root, and dianion 557.8 nm strongest root are retained as mismatches.
- Ground-state-equilibrated CPCM(water) was used for all optical calculations without LR-CPCM response; NMR instead used CPCM(DMSO) and TMS. The two contexts need not select the same dominant microspecies.
- GFN2/ALPB(water) relative electronic energies of neutral tautomers are not solution free energies, pKa values, equilibrium constants, barriers or populations. Different proton-count energies were not compared thermodynamically because no balanced proton reference was supplied.
- No experimental error bars were supplied. Uncertainty fields therefore use null rather than invented tolerances; method/conformer/model-form uncertainty is not quantified.
- The xTB-optimized geometries were not followed by frequency calculations or an exhaustive conformer search; one initial geometry per model was used for vertical TDDFT and GIAO NMR.
- Legacy malformed hydrazone spectra and implicit-proton odd-electron cation attempts were excluded. The nonconverged ORCA TMS optimization and idealized-TMS reference were replaced and are not evidence.
- The same_inventory_xtb_screening subsection inside integrated_acid_base_analysis.json used a historical neutral from a different calculation and is superseded; only matched_xtb_energies.json is used for final energy comparisons.
