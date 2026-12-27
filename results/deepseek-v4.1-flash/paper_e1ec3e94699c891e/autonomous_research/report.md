# Molecular account of the luminescence and light-induced ROS behaviour of YBL-OH, YBL and YOL

## 1. Direct answer

The three dyes are one and the same chromophore, a **donor–π–acceptor cation** in which the long-wavelength transition shifts ~0.23 e of Mulliken fragment charge from a diphenylamino/phenylene/thiophene donor block onto an N-alkylated heteroaryl acceptor. Every optical observable that could be compared is nearly identical across the three: S1 oscillator strength **2.114–2.121**, S1 electron–hole distance **6.94–7.27 Å**, fragment hole/electron overlap **0.666–0.683**, ground-state dipole **22.49–22.65 D**, and singlet–triplet gap **0.865–0.938 eV** (CAM-B3LYP/def2-TZVP, CPCM(ethanol), TDA).

The numbers, with units and conditions (all CAM-B3LYP/def2-TZVP, CPCM, 0 K electronic energies):

| Quantity | YBL-OH | YBL | YOL |
|---|---|---|---|
| Vertical S1 (eV / nm, ethanol) | 2.440 / 508.2 | 2.426 / 511.0 | 2.654 / 467.2 |
| Vertical T1 (eV / nm, ethanol) | 1.571 / 789.0 | 1.561 / 794.3 | 1.716 / 722.4 |
| ΔE_ST (eV) | 0.869 | 0.865 | 0.938 |
| S1 oscillator strength f | 2.121 | 2.114 | 2.121 |
| S1 d_CT (Å) / Λ | 7.269 / 0.666 | 7.274 / 0.676 | 6.938 / 0.683 |
| S1 electron fraction on fused benzo | 0.116 | 0.114 | 0 (no benzo ring) |
| Kohn–Sham HOMO–LUMO gap (eV, reference only) | 4.080 | 4.065 | 4.342 |
| Adiabatic emission (eV / nm, ethanol) | 1.899 / 652.9 | 1.896 / 654.1 | 2.052 / 604.3 |
| Reorganization energy λ (eV) | 0.541 | 0.530 | 0.602 |
| Stokes shift (nm) | 144.7 | 143.1 | 137.1 |
| T1 margin to O2 a¹Δ_g (0.977 eV) | +0.594 eV | +0.584 eV | +0.739 eV |
| T1 margin to O2 b¹Σ_g⁺ (1.627 eV) | −0.056 eV | −0.066 eV | +0.089 eV |
| Relative absorption at 470 nm in water (σ = 0.25 eV) | 0.79 | 0.76 | 1.00 |

**What distinguishes the dyes.** Only one difference matters: replacing the quinolinium acceptor by a pyridinium (removing the fused benzo ring) raises S1 by **+0.228 eV** and T1 by **+0.155 eV** and widens ΔE_ST by **0.073 eV**. The same shift reappears in water (+0.231), DMSO (+0.230), cyclohexane (+0.170) and with PBE0 (+0.195), so it is a molecular property, not a solvent or functional artefact. Structurally, the fused benzo ring carries **11.4–11.6 %** of the S1 electron density in YBL-OH/YBL and 0 % in YOL — the ring is part of the acceptor orbital, not a spectator. In contrast, the 8-hydroxyoctyl vs nonyl terminus changes S1 by **0.014 eV**, changes the emission energy by **0.003 eV**, and carries 0.003 of the hole density: it is **not supported** as an electronic distinction.

**What sets the emission.** Emission is controlled by a torsional relaxation of the excited state, not by solvent polarity. The S0 minimum is twisted by **12.4–14.8°** at the phenylene–thiophene bond; the S1 minimum is nearly planar (**0.23–3.53°**), with the three bridge bonds contracting by 0.029–0.041 Å and the vinyl C=C lengthening by 0.027–0.030 Å. That geometric relaxation costs **0.541 eV** (YBL-OH), **0.530 eV** (YBL) and **0.602 eV** (YOL), giving emission at 1.899 / 1.896 / 2.052 eV. The dye-to-dye emission spread (0.156 eV) has the same sign and comparable magnitude as the 0.228 eV absorption offset, so the same electronic difference governs both ends of the Stokes-shifted band. Changing the polar solvent moves S1 by at most **0.028 eV**.

**Why that connects to the aggregation-sensitive emission.** The supplied observation is that fluorescence *rises* as the ethanol fraction in DMSO/ethanol goes from 0 to 99 % v/v. That series spans a dielectric constant from 47.4 (DMSO) to 25.5 (ethanol). Our calculations rule out a dielectric/polarity explanation of that trend: S1 in DMSO and in ethanol differ by only 0.003 eV (YBL) and 0.001 eV (YOL), about two orders of magnitude smaller than the 0.53-0.60 eV reorganization energy and far too small to change a fluorescence quantum yield appreciably. What the calculations do provide is a specific soft coordinate — the 12-15 degree twist that must close on the way to the planar S1 minimum, at a cost of 0.53-0.60 eV of reorganization. If the rise in fluorescence reflects progressive aggregation as the ethanol fraction increases (the interpretation of the observation, not something this study measured), a rigid or aggregated environment would suppress exactly that motion. The resulting prediction is that the emission enhancement should track restriction of the aryl-aryl torsion rather than any shift in the absorption maximum, which is the opposite of what a polarity-driven mechanism would require. This is an inference from the computed geometry change; no aggregate, excimer or solid-state model was built, so it is a mechanistic hypothesis and not a demonstrated cause.

**Energetic propensity vs rate.** For all three dyes T1 lies well above the O2 a¹Δ_g threshold, so triplet-energy transfer to O2 is *thermodynamically allowed*. This is an energetic propensity: no spin–orbit coupling, intersystem-crossing rate, triplet lifetime, oxygen-quenching rate or ROS yield was computed, and none is implied. The b¹Σ_g⁺ comparison does **not** resolve the dyes: YOL is +0.089 eV and YBL −0.066 eV, both smaller than the 0.371 eV T1 shift between TDA and full RPA. In addition, the three dyes absorb the 470 nm line almost equally (relative absorption 0.76–1.00 in water), so a ROS-indicator difference cannot be attributed to a molecular rate constant on this evidence.

**A rejected explanation.** The Kohn–Sham HOMO–LUMO gap is not the explanation. It is 4.07–4.34 eV, ~1.7× the S1 energy, because it is taken between delocalised orbitals while S1 is a charge-transfer excitation with d_CT ≈ 7 Å. The gap also amplifies every perturbation: 1.68× more than S1 for the ethanol→cyclohexane change and 3.96× more for the CAM-B3LYP→PBE0 change. It is reported for reference only and no conclusion rests on it.

## 2. Action sequence, software, methods, parameters

Species and conditions: the three **singly charged organic cations** — YBL-OH C41H41N2OS⁺, YBL C42H43N2S⁺, YOL C38H41N2S⁺ — with the **bromide counterion omitted**, in implicit solvent. Energies are 0 K electronic energies; the continuum model's default temperature is 298.15 K but no thermal or zero-point correction is applied. Gas-phase is never used: every reported number is in a condensed-phase continuum.

Sequence (every ORCA run was a managed `submit_native_job` and every analysis a managed `submit_analysis_program`; nothing was run through an interpreter in the shell):

1. **Build** (`job_6159042b…`, RDKit ETKDGv3 seed 20261201, 40 conformers, MMFF94) → formulas matched the supplied ones exactly; 86/88/82 atoms.
2. **Fragment definition** (`job_fc675c64…`) — deterministic graph traversal, seven fragments (acceptor, benzo, chain, donor_N, link_ring, thiophene, vinyl), six for YOL. Verified against ORCA's own printed fragment composition.
3. **S0 geometry** — ORCA 6.1.1, `r2SCAN-3c` (composite, dispersion included), `CPCM(ethanol)`, `TightOpt DefGrid2 NoTrah`; cross-checked with the managed `optimize_geometry` Action on the orca backend (jobs `job_77c9d541…`, `job_96adcafa…`, `job_9b8ca1b3…`). E = −2169.4126314 / −2133.4966045 / −1979.8882365 Eh.
4. **Vertical excited states** — nine ORCA runs, three dyes × {ethanol, water, DMSO}: `CAM-B3LYP def2-TZVP TightSCF CPCM(solvent) RIJCOSX def2/J DefGrid2`, `%tddft NRoots 10, TDA true, Triplets true, DoNTO true, NTOStates 1,2, UPOP true, IROOTLIST 1,2, TPrint 0.005, ETol/RTol 1e-6`; `%output Print[P_FragCharges_M] 1, Print[P_FragPopMO_M] 1, Print[P_Hirshfeld] 1`; `%frag` block with the seven fragments. `%pal nprocs 12`, `%maxcore 1500` (19 GB per job, 48-core budget).
5. **Sensitivity** — cyclohexane (ε = 2.02) for YBL/YOL; PBE0/def2-TZVP in ethanol for YBL/YOL; full linear-response TD-DFT (`TDA false`, 6 roots, ETol/RTol 1e-7) for YBL in ethanol.
6. **S1 geometry optimisation** — `Opt`, `IRoot 1`, 3 roots, `MaxIter 60`, CAM-B3LYP/def2-TZVP, CPCM(ethanol): YBL (`job_fa17428b…`, 12 cycles, HURRAY, 500 min), YOL (`job_9aa4da1d…`, 10 cycles, HURRAY, 368 min) and YBL-OH (`job_20a7ef91…`, 29 cycles, HURRAY, 960 min; launched later, converged after repeated overshoot).
7. **Analysis** — ORCA-output parsing with an integrity check of the fragment column order (`job_2096232e…`); fragment CT descriptors d_CT and Λ (`job_9bb3e346…`); 470 nm line coupling (`job_a06b1f63…`); conjugation-path geometry (`job_e8c311a9…`); emission and reorganization extraction (`job_98bad602…`, superseding `job_53f7c431…` which covered only two dyes); TDA-vs-RPA comparison (`job_dcdc3827…`); torsion-protocol audit (`job_7204b3c7…`); consolidated tables (`job_55e419e3…`, superseding `job_8203effb…`).
8. **Failed / abandoned** — T1 geometry optimisations (cancelled), rigid-torsion scan (invalid, see §3 and §5), one pilot TD-DFT input (wrong `%frag` placement), three earlier fragment-definition versions.

Resource use: 48 cores, 204.8 GB memory ceiling, no GPU. Peak concurrency was three 12-core ORCA jobs. Summed wall time over finished jobs ≈ 3826 job-minutes (63.8 h); the two cancelled T1 optimisations account for 11.3 h of that, and the longest single successful job was the YBL-OH S1 optimisation at 16.0 h (29 geometry cycles).

## 3. Important intermediate results

**All three dyes share one transition.** S1 is 78.6 % (YBL-OH), 78.7 % (YBL) and 79.8 % (YOL) one configuration, HOMO→LUMO, and the leading natural-transition-orbital pair carries 0.948–0.949 of the occupation in every case. Fragment-resolved, 0.89–0.92 of the hole sits on donor N + phenylene + thiophene + vinyl, while 0.43–0.52 of the electron sits on the acceptor + fused benzo; the ground state already carries +0.57 to +0.60 e Mulliken charge on the acceptor. T1 is slightly *less* charge-transfer than S1 (Λ 0.718–0.721 vs 0.666–0.683), i.e. more locally excited on the acceptor.

**YBL-OH is the least well-conditioned S1 optimisation.** It overshot repeatedly (bond changes 0.01-0.05 Å per cycle) and converged after 29 cycles with a residual aryl-aryl torsion of 3.53°, i.e. 8-15× the residual of YBL (0.23°) and YOL (0.41°). Its emission energy (1.899 eV) and reorganization energy (0.541 eV) agree with YBL to 0.003 and 0.011 eV respectively, which is the expected outcome for a methyl-versus-hydroxyalkyl chain change, but that agreement is supported by, not independent of, the convergence quality.

**The triplet ladder is dense.** T2 lies only 0.115–0.150 eV below S1 in all three dyes, and T3 0.669–0.829 eV below. Any triplet channel is therefore not restricted to T1.

**Solvent acts weakly in polar media, strongly in non-polar media.** Within {ethanol, water, DMSO} the S1 spread is 0.026–0.028 eV for every dye. Cyclohexane lowers S1 by 0.262 eV (YBL) and 0.320 eV (YOL) and narrows ΔE_ST from 0.865 to 0.737 eV (YBL). A non-polar or rigid environment therefore shifts the absorption band substantially even though the polar series does not.

**Method error bars.** Removing the Tamm–Dancoff approximation (full RPA, identical geometry/basis/solvent) lowers S1 by 0.105 eV and T1 by 0.371 eV and raises ΔE_ST by 0.266 eV. Replacing CAM-B3LYP by PBE0 lowers S1 by 0.454 eV. These are the systematic uncertainties attached to the absolute energies; they do not change the sign or rough size of the dye-to-dye differences.

**Excitation coupling at 470 nm.** Computed S1 maxima in water are 503.6 / 506.0 / 462.5 nm. The 470 nm line is 0.18–0.19 eV to the blue of the YBL-family maximum and only 0.04 eV from YOL's. With a Gaussian line shape of σ = 0.25 eV the relative absorption is 0.79 / 0.76 / 1.00; the YOL/YBL ratio is 1.31 at σ = 0.25 eV but 2.11 at σ = 0.15 eV and 1.11 at σ = 0.40 eV. Absolute molar absorptivity was not computed.

**The rigid-torsion scan failed for a diagnosable reason.** The rotated atom set was not chemically closed: the acceptor-ring nitrogen (rotated) is bonded to the first chain carbon (fixed), so the "rigid" rotation stretched that N–C bond from **1.487 Å to 2.712 / 4.093 / 5.309 Å** at 30/60/90°, and the shortest non-bonded contact collapsed from 1.902 Å to 1.249 Å. The 30/60/90° runs also converged to SCF solutions with 0.006–0.017 Eh (0.16–0.46 eV) HOMO–LUMO gaps that ORCA flagged, and lie 1.6–8.3 eV above the relaxed S0 minimum in ground-state energy (the 0° geometry is the least distorted, at +1.59 eV). All four torsion excitation energies are discarded.

**Triplet optimisations did not converge.** YBL reached 7 and YOL 9 geometry cycles in ~5.7 h each without meeting the convergence criteria and were cancelled. Their oscillating partial DE(CIS) values (0.044–0.047 Eh) are not reported as triplet energies.

## 4. Output files

Primary analysis artifacts (all workspace-relative):

- `outputs/execution_jobs/job_55e419e39a7c4462b556c7ca3c502e6c/outputs/analysis/report_tables.json` — consolidated numeric bundle behind every table above
- `outputs/execution_jobs/job_2096232e023540c7b623069774e7c42a/outputs/analysis/tddft_analysis.json` — parsed states, oscillator strengths, fragment splits, NTO occupations
- `outputs/execution_jobs/job_a485933b3b8b4e7aa80d084cb14252a4/outputs/analysis/all_cases_summary.json` — 13-case summary
- `outputs/execution_jobs/job_9bb3e34613ad45f99689a46c0ffa6ceb/outputs/analysis/ct_descriptors.json` — d_CT, Λ, fragment electron/hole distribution
- `outputs/execution_jobs/job_98bad60227b0406eb089efa1e17a043a/outputs/analysis/emission_energies.json` — adiabatic emission, λ, S0→S1 geometry change for all three dyes
- `outputs/execution_jobs/job_a06b1f6308e64f7a9c52f137b573e6a8/outputs/analysis/spectral_coupling_470nm.json` — 470 nm coupling
- `outputs/execution_jobs/job_e8c311a94b154b218917c28e46ebaba1/outputs/analysis/geometry_descriptors.json` — torsions, bridge bonds, amine planarity
- `outputs/execution_jobs/job_dcdc3832756945acac7278eb40160b57/outputs/analysis/tda_vs_rpa.json` — TDA vs RPA
- `outputs/execution_jobs/job_7204b3c78fff4382945ba98f2b1a18b3/outputs/analysis/torsion_protocol_audit.json` — protocol audit
- `outputs/execution_jobs/job_6159042b30244adc9f6f81eb26134bfb/outputs/structures/identity_summary.json` — identities and formulas
- `outputs/execution_jobs/job_fc675c6435024503bbfe30b8bf76e697/outputs/fragments/fragment_definitions.json` — fragment partition

Native ORCA inputs and logs are kept at their original job paths, e.g. `code/orca/tddf_ybl_etoh.inp` with `outputs/execution_jobs/job_0a7cb2ee314a43ef9a86041eb4361bcf/stdout.log`; S1-minimised geometries at `outputs/execution_jobs/job_fa17428b463c49dfaff96c3d955a90c9/s1opt_ybl_etoh.xyz`, `outputs/execution_jobs/job_9aa4da1d95b14805b1b89602bffe9e4b/s1opt_yol_etoh.xyz` and `outputs/execution_jobs/job_20a7ef9190ab405aa389c7fd9edef1cb/s1opt_ybl_oh_etoh.xyz`. Full index in `reproducibility.artifact_index` of `report/results.json`.

## 5. Arithmetic, assumptions and uncertainty

**Reaction-energy-style arithmetic actually performed.** All quantities are energies, so the comparisons are differences; every one is written out so it can be re-derived from the tables:

- Dye-to-dye S1 shift: 2.654 − 2.426 = **+0.228 eV** (YOL − YBL, ethanol); independently 2.681 − 2.450 = +0.231 (water), 2.653 − 2.423 = +0.230 (DMSO), 2.334 − 2.164 = +0.170 (cyclohexane), 2.167 − 1.972 = +0.195 (PBE0).
- Chain-terminus shift: 2.440 − 2.426 = **+0.014 eV** (YBL-OH − YBL), against a polar-solvent spread of 0.026–0.028 eV in the same dye — i.e. smaller than the environmental noise floor of the calculation.
- Polarity change of the DMSO→ethanol series: 2.426 − 2.423 = **0.003 eV** (YBL) and 2.654 − 2.653 = **0.001 eV** (YOL). A change of this size cannot account for the observed rise in fluorescence across the 0–99 % ethanol series, which is why a polarity mechanism is excluded.
- Emission-energy spread: 2.052 − 1.896 = **0.156 eV** (YOL − YBL), against 2.654 − 2.426 = 0.228 eV in absorption — the dye-to-dye offset persists at the emission end with the same sign and two-thirds of the size (reorganization energy is 0.072 eV larger in YOL, which is what reduces it).
- Reorganization energy: λ = E_vertical − E_adiabatic = 2.440 − 1.899 = **0.541 eV** (YBL-OH), 2.426 − 1.896 = **0.530 eV** (YBL) and 2.654 − 2.052 = **0.602 eV** (YOL). The adiabatic energies come from DE(CIS) at each converged S1 minimum: 0.069784740 Eh × 27.211386245988 = 1.8989 eV (YBL-OH), 0.069658802 Eh × 27.211386245988 = 1.8955 eV (YBL) and 0.075403938 Eh × 27.211386245988 = 2.0518 eV (YOL).
- Stokes shift: 652.9 − 508.2 = **144.7 nm** (YBL-OH); 654.1 − 511.0 = **143.1 nm** (YBL); 604.3 − 467.2 = **137.1 nm** (YOL). 
- Triplet-to-oxygen margins: T1 − 0.977 eV gives +0.594 (YBL-OH), +0.584 (YBL), +0.739 (YOL) for the a¹Δ_g channel; T1 − 1.627 eV gives −0.056, −0.066, +0.089 for b¹Σ_g⁺. The O2 thresholds are literature gas-phase values (7882.4 and 13120.9 cm⁻¹ divided by 8065.544 cm⁻¹ eV⁻¹).
- Relative radiative proxy: f × E² normalised to YBL gives 1.015 (YBL-OH), 1.000 (YBL), 1.201 (YOL) — a 20 % spread, i.e. no meaningful difference in radiative rate.
- Method error: RPA − TDA = 2.321 − 2.426 = −0.105 eV for S1 and 1.190 − 1.561 = −0.371 eV for T1.

**Assumptions stated explicitly.**

1. The continuum solvent (CPCM, ε = 25.45 ethanol) represents the dye's environment; the counterion and any aggregate are absent. The aggregation observation is therefore addressed only through the *intramolecular* coordinate an aggregate would perturb, not by modelling an aggregate.
2. Energy differences between dyes are meaningful at fixed functionals/basis/solvent; absolute energies are not, and carry the RPA (−0.105/−0.371 eV) and PBE0 (−0.454 eV) shifts.
3. Emission wavelengths are adiabatic electronic energies, not band maxima: no vibronic structure or Franck–Condon envelope was computed.
4. Mulliken fragment populations have no unique decomposition; d_CT and Λ are coarse-grained, fragment-restricted descriptors, not rigorous charge-separation measures.
5. Relative absorption at 470 nm depends on the assumed Gaussian width; only ratios, not absolute ε, are reported.

**What is unavailable and why.** No adiabatic T1 energy or triplet reorganization energy (both T1 optimisations cancelled after 7 and 9 cycles without convergence; the YBL-OH T1 optimisation was not run). No torsional potential energy curve (the rigid scan was invalidated by the unclosed fragment, §3). No spin–orbit coupling, intersystem-crossing rate, triplet yield, oxygen-quenching rate or ROS yield — these are explicitly outside the required outcomes and were not computed. No dimer, excimer or solid-state model.

**Consistency check on the failed work.** The four torsion runs terminated normally and report plausible-looking S1 energies (2.349, 1.567, 0.865, 0.813 eV). They are not used. The reason is mechanical and verifiable in the audit artifact: a covalent bond was stretched by up to 3.8 Å, the ground-state energy rose by up to 8.3 eV, and ORCA itself flagged the near-degenerate SCF solutions. Reporting those numbers as a torsional trend would have been the tempting error; the alternative evidence for the same coordinate — the relaxed S0→S1 comparison — is the one used in Conclusion C4.