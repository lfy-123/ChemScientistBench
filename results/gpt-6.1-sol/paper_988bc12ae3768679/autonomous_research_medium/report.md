# Dye 2a: proton exchange, redistribution, and limits of assignment

The strongest supported molecular assignment is **phenolic O–H loss in base**, with enhanced terminal-ring donation into the azo/core conjugated system. The calculated DMSO mean changes are −0.731 ppm for removal of both phenolic protons and −0.761 ppm when both core NH protons are also removed, versus the supplied −0.700 ppm. Core-NH loss alone gives only −0.090 ppm. Thus the local NMR identifies phenolate formation more strongly than it identifies total charge or additional core deprotonation.

The acid assignment is less complete. **Azo-N protonation is compatible with the small DMSO downfield response**, especially A33 (+0.111 ppm versus +0.150 ppm), but its dominant aqueous band is much too red. Proton addition at core C1 interrupts conjugation and gives a strong UV band near the acid observation, yet is energetically disfavored among the calculated monocations and gives a weaker local NMR response. The joint evidence therefore does **not** establish a unique acid microspecies. In water the acid endpoint is provisionally a nonphenolate chromophore; whether it is predominantly neutral, protonated, or a mixture remains unresolved by these calculations and the sparse observations.

Actual neutral tautomer calculations show why this distinction matters: moving phenolic H internally to azo N produces real optical redshifts and upfield NMR changes without changing H20 or charge. These alternatives cannot be dismissed by proton counting or resonance drawings. Their paired spectra, balanced energies, and frequency checks constrain the particular neutral models studied; they do not exclude every neutral microspecies.

## Facts and physical contexts

The supplied water maxima are 350 nm at pH 2 and 440 nm at pH 14: 3.54241 and 2.81782 eV, respectively, a base-minus-acid change of −0.72458 eV. The DMSO/TMS signal group is 6.95, 6.80 and 6.10 ppm for nominal acid, neutral and base samples, giving separate changes +0.15 and −0.70 ppm. These labels are not aqueous proton activities in DMSO. There is no supplied neutral-water maximum, full spectrum, titration curve, experimental uncertainty, or independently established solution population.

H45/H46 lie on C40/C42 adjacent to O58; H55/H56 lie on C50/C52 adjacent to O57. The observed entry represents one reported group associated with these nuclei, not four independently resolved equal shifts.

## Models and bookkeeping

All dye models retain C30N6O4 heavy connectivity, have **274 electrons, singlet multiplicity 1, S=0**, and use the parent heavy-atom maps. Proton exchange does not exchange electrons here. Full mapped SMILES and XYZ atom order are in the identity artifacts and structured objects.

| Model | H inventory; charge | Explicit proton/bond change |
| --- | --- | --- |
| N | H20; 0 | Parent OH at O58–H59/O57–H60 and NH at N12–H7/N11–H8 |
| A33 / A36 | H21; +1 | Add H61 to azo N33 / N36 |
| A9 | H21; +1 | Add H61 to core carbonyl O9 |
| AN11 | H21; +1 | Add H61 to N11, retaining H8, giving NH2+ |
| AC1 | H21; +1 | Add H61 to C1; C1–C4 becomes single, C4=N11+ iminium; retain H8 |
| B58 | H19; −1 | Remove H59 from O58 |
| B5758 | H18; −2 | Remove H59/H60 from O58/O57 |
| B1112 | H18; −2 | Remove H7/H8 from N12/N11 |
| B4 | H16; −4 | Remove H7/H8/H59/H60 |
| Q1 | H20; 0 | Relocate H59 O58→N33, N33–N36 single, N36=C37, C44=O58 and quinoid ring |
| Q2 | H20; 0 | Q1 plus H60 O57→N34, N34–N35 single, N35=C47, C54=O57 and quinoid ring |
| K1 | H20; 0 | H8 N11→C1; C1–C4 single/C4=N11 |
| K2 | H20; 0 | K1 plus H7 N12→C5; C3–C5 single/C3=N12 |

Inventories distinguish N+H+→A from N→B5758+2H+ and N→B4+4H+. By contrast, N⇌Q1/Q2/K1/K2 is balanced without an external proton. Bond-order redistribution in a phenolate is not an additional protonation event.

## Calculations and validation

The dependency order was mapped-model construction and screening → separate water/DMSO optimizations → independent water TD spectra and DMSO shieldings → functional/basis and neutral stationary-point refinement → mapped, reference-consistent joint analysis. Pilot calculations were reused, with failed inputs repaired explicitly. Native ORCA/Gaussian and all authored scientific analysis ran as managed Chemistry jobs.

Initial conformations used RDKit ETKDG seed 932 and MMFF preconditioning, followed by **ORCA 6.1.1 r2SCAN-3c TightSCF TightOpt CPCM(water) or CPCM(DMSO)**. The supplied 2D SDF was never treated as a 3D quantum geometry. All 28 screening optimizations converged and passed mapped-element, C30N6O4 connectivity, nearest-bound labile-H ownership, charge/spin/electron checks. Distance screening does not itself prove bond orders.

Water optics used **full TD-CAM-B3LYP/def2-SVPD RIJCOSX def2/J**, 18 singlet roots, TightSCF, **non-equilibrium LR-CPCM (CPCMEQ false)** and NTO output. Selected models were independently recomputed with **ωB97X-D3/def2-TZVPD**, using the same water geometries and solvent-response convention. Native water parameters were ε=80.1510 and n=1.3328. Spectra sum all computed oscillator strengths with Gaussian width σ=0.12 eV on an energy axis, sampled as absorption versus wavelength over 250–800 nm without a density Jacobian. Widths 0.08 and 0.16 eV are retained as sensitivity checks. No empirical band alignment or target-fitted mixture was used.

DMSO NMR used **Gaussian 16 C.01 GIAO B3LYP/6-31+G(d,p), CPCM(DMSO), UltraFine, Tight/XQC SCF** on the independently optimized DMSO geometries. TMS was optimized at that B3LYP level in DMSO and then shieldings computed. The arithmetic mean of its 12 H shieldings is **31.641583 ppm**. Each shift is δH=mean(σTMS)−σH. The signal-group comparison is the arithmetic mean of the four mapped nuclei, with no assumed Boltzmann/exchange weighting. This is an explicit comparison convention, not evidence that each individual H has the experimental group position.

Neutral water stationary-point validation used analytic frequencies and 298.15 K, 1 atm QRRHO thermochemistry (reference 100 cm−1, cutoff 1 cm−1). Screening N had soft imaginary modes −18.83/−14.65 cm−1 and Q1 −6.90 cm−1; their initial printed Gibbs energies were excluded from minimum-population claims. N/Q1 were displaced along those modes (maximum atom displacement 0.15 Å), then all three N/Q1/Q2 models refined consistently with VeryTightSCF, VeryTightOpt and DefGrid3. N and Q1 then had no negative frequencies. Their mapped identities were retained. Refined-geometry CAM spectra test the effect of this correction; the hybrid spectra remain explicitly associated with the screening geometries.

## Water optical explanation and quantitative failures

For the phenol-to-phenolate comparison N→B5758, the bright transitions change from **2.948621 eV, 420.5 nm, f=2.8076 (N S4)** to **2.391526 eV, 518.4 nm, f=3.1633 (B5758 S1)** at CAM. The broadened maxima are 420.513→518.410 nm, a 97.897 nm redshift. The energy contrast is −0.55678 eV, underestimating the observed −0.72458 eV by +0.16780 eV. Absolute residuals remain +70.513 nm for acid and +78.410 nm for base if N is used as the acid-side nonphenolate proxy.

The larger-basis hybrid comparison gives **3.099992 eV/400.0 nm/f=2.9862** for N and **2.557011 eV/484.9 nm/f=3.5272** for B5758. Broadened maxima 399.976→484.884 nm give −0.54280 eV, residual +0.18178 eV. Absolute endpoint errors are +49.976/+44.884 nm. This reproduces the direction and a substantial contrast, but does not quantitatively reproduce both bands.

B4 gives bright CAM 502.9 nm/f=3.7008 and hybrid 482.2 nm/f=3.7243; its hybrid maximum differs by only about 2.7 nm from B5758. The optics therefore do not resolve the two additional core NH losses. Conversely, B1112 alone absorbs near 495.0 nm but fails the large local upfield NMR response.

Spatial evidence comes from actual full-RPA pseudo-NTOs exported from native ORCA files, using symmetric Löwdin populations of S^(1/2)C. At the larger basis, the leading N pair has weight 0.716, with hole fractions core 34.2%, inner aryl 41.1%, terminal rings 16.7%; electron fractions core 47.0%, terminal rings 9.8%. B5758's leading pair (weight 0.656) has terminal-ring hole 39.8%→electron 19.8%, and core hole 15.9%→electron 34.5%. Its second pair (weight 0.279) also transfers terminal-ring contribution toward azo: terminal 56.6%→33.3%, azo 17.9%→37.8%. Phenolic proton loss therefore strengthens terminal donor participation and lowers the bright excitation energy; the excitation is a delocalized π-system/charge-transfer mixture, not a purely local O transition. Fragment percentages describe individual NTO pairs, not total excited-state populations.

Acid A33 and A36 have dominant CAM maxima 479.450 and 512.131 nm, rather than 350 nm. A33 remains red at the larger basis (457.493 nm). Weak UV transitions near the observed band do not override stronger visible transitions. A9 has a 348.5 nm transition but a stronger visible band; AN11 similarly retains a dominant 461.910 nm band. These models do not establish the aqueous acid endpoint.

AC1 genuinely changes the dominant band: CAM 351.324 nm and hybrid 361.343 nm. It also retains secondary long-wavelength absorption (CAM S1 634.1 nm/f=0.543; hybrid S1 580.1 nm/f=0.519). Its UV NTOs are mixed: leading weight 0.615 shifts terminal-ring contribution 57.3%→27.1% and azo 14.8%→46.2%; a secondary pair transfers into the core. Thus proton addition at the conjugated core can redirect the optical response. However, AC1 lies **28.04 kcal mol−1 above A33** in the balanced water monocation electronic comparison and gives only +0.0356 ppm mean NMR change. A matching acid UV maximum alone cannot establish C1 protonation. No pH population is inferred from these electronic energies.

## DMSO NMR discrimination

The appended table gives **every corresponding H45/H46/H55/H56**, its absolute shift and neutral-referenced change for all models. Selected separate comparisons are:

| Model compared with N | ΔH45 | ΔH46 | ΔH55 | ΔH56 | Mean Δ / ppm | Residual against relevant observed Δ / ppm |
| --- | --- | --- | --- | --- | --- | --- |
| Acid A33 | +0.2762 | +0.1331 | +0.2512 | −0.2179 | +0.11065 | −0.03935 |
| Acid A36 | +0.1611 | +0.1293 | +0.0214 | +0.0093 | +0.08028 | −0.06973 |
| Acid AC1 | −0.0697 | +0.2109 | +0.0112 | −0.0100 | +0.03560 | −0.11440 |
| Base B58 | −0.7452 | −0.6270 | +0.1198 | −0.0739 | −0.33158 | +0.36843 |
| Base B5758 | −0.7933 | −0.6589 | −0.5539 | −0.9162 | −0.73058 | −0.03058 |
| Base B4 | −0.8335 | −0.6778 | −0.5765 | −0.9554 | −0.76080 | −0.06080 |
| Core-only B1112 | −0.2969 | +0.1191 | +0.2383 | −0.4209 | −0.09010 | +0.60990 |
| Neutral Q1 | −0.5487 | −0.5072 | +0.2390 | −0.2193 | −0.25905 | +0.44095 vs base |
| Neutral Q2 | −0.6376 | −0.4395 | −0.4236 | −0.6657 | −0.54160 | +0.15840 vs base |

Neutral N has mean δ=7.16871 ppm versus observed 6.80, an absolute +0.36871 ppm error. A33 has mean 7.27936 versus acid 6.95, absolute +0.32936 ppm; B5758 6.43813 versus base 6.10, +0.33813 ppm; B4 6.40791, +0.30791 ppm. The relative trend agrees much better than absolute referencing. No fitted offset was subtracted.

A33's four individual signs are not uniformly downfield, despite the positive group mean. This and the unresolved experimental grouping limit site assignment. A36, A9 and AN11 also give small positive means, so this NMR datum does not uniquely locate an added proton. A33 is a plausible DMSO acid representative supported by its mean trend and lowest electronic energy among the sampled monocations; it is not a joint water/DMSO population determination.

Base B58 affects its own phenolic ring strongly while the other ring changes little. Removing both phenolic protons produces a large upfield change on all four H, consistent with increased local aromatic shielding. The additional core losses in B4 barely alter that conclusion. B1112 is 11.05 kcal mol−1 above B5758 in water and 11.37 in DMSO at the same dianion inventory; both its local NMR and balanced electronic energy disfavor a core-only explanation.

## Neutral redistribution versus net exchange

Q1/Q2 are actual distinct optimized quinone–hydrazone structures, not resonance depictions. Their mapped relocated protons and short quinone C=O bonds are validated geometrically. They produce bright CAM maxima 457.608/471.248 nm and hybrid maxima 439.734/451.472 nm. Relative to N, neutral redistribution therefore can produce a redshift and upfield local NMR. It cannot be ruled out by an isolated 440 nm match.

Nevertheless, the N→Q2 bright-band separation is only about 50.7 nm at CAM and 51.5 nm at the larger basis, substantially below the 90 nm observed endpoint separation. Q1 gives an even smaller separation. These neutral pairs lack an acid-side 350 nm dominant band. K1/K2 can generate UV maxima 360.770/352.448 nm by breaking core conjugation at unchanged H20, but their electronic energies are 23.33/38.72 kcal mol−1 above N and their DMSO mean changes are only +0.02485/+0.01215 ppm. Combining an energetically inaccessible neutral acid-side tautomer with a red neutral band is not evidence for an equilibrium switch.

The balanced hybrid neutral electronic differences are Q1 +4.34 and Q2 +7.69 kcal mol−1 relative to N, compared with r2SCAN values approximately +1.5/+2.9. Method sensitivity is material. The validated r2SCAN QRRHO comparison gives Q1−N **+2.00046 kcal mol−1**, corresponding to a single-geometry ratio exp[−ΔG/(RT)]=0.0342 at 298.15 K before conformer/site degeneracies. This constrains Q1 as a dominant equilibrium alternative in that model; it is not a measured fraction.

Within a fixed neutral inventory, H+ cancels from the equilibrium stoichiometry. Bulk pH alone does not enter an intrinsic N⇌Q equilibrium unless protonation, specific ions, or another environmental interaction changes the states. This is a thermodynamic reason to distinguish pH-coupled proton exchange from internal redistribution, alongside the explicit spectral and energetic controls. Such environmental effects were not modeled explicitly.

The supported conclusion is bounded: **the calculated neutral tautomer set does not provide a convincing equilibrium explanation of the complete principal switch**, while phenolic proton loss best accounts for the base NMR and the direction/electronic character of the water redshift. This is not an exclusion of every neutral zwitterion, conformation, aggregate, or solvent complex.

## Joint assignments and limitations

For base, assign **phenolate-containing species**, represented by B5758 in DMSO; B4 remains an unresolved alternative with additional core deprotonation, and water may have a different distribution. Total charge −2 versus −4 and fractional mono-/dianion populations are not identified by these observations. For acid, retain **phenolic proton inventory on the terminal O sites and a less donating chromophore** as the water-side interpretation; assign azo-protonated A33/A36 as plausible DMSO acid species, with A33 the strongest sampled representative. A unique aqueous added-proton site is unresolved. These separate assignments are supported to different degrees, and the actual optical mismatches prevent a stronger joint microscopic claim.

No charged-state population, pKa, or proton affinity ranking across inventories was computed. Such thermodynamics would require, for example, G(A)−G(N)−G(H+) for N+H+→A, or G(B5758)+2G(H+)−G(N) for N→B5758+2H+, with consistent aqueous standard states and proton chemical potential. Comparing raw E(A), E(N), and E(B) would be unbalanced and was not used.

One starting conformer per model, continuum solvents, missing explicit acid/base/counterions and hydrogen bonding, uncalibrated TD and shielding errors, and sparse experimental grouping limit identification. Frequency validation was concentrated on the neutral alternatives relevant to the unchanged-inventory test. Strong oscillator transitions do not by themselves establish concentration, and computed single-conformer energies do not establish a unique solution population.

## Reproducible evidence and failed attempts

Full calculations remain at their original `outputs/execution_jobs/<job_id>/` paths. The structured report lists native inputs, logs, final geometries, Hessians, analysis code, SHA256 hashes and execution identifiers. Key sources include:

- Screening geometry validation: `outputs/execution_jobs/job_6b87a0fe5a614a508d897f8298d81ba6/outputs/geometry_analysis.json`.
- Refined neutral identity checks: `outputs/execution_jobs/job_dfd71f84a3b7449fb065436c66c200d2/outputs/geometry_analysis.json`.
- Full initial/hybrid observables: `outputs/execution_jobs/job_5a74a6ad2e7840cda69d151d1d5aac6f/outputs/observables.json`; expanded final tables include separate minimum-geometry calculations.
- Refined NTO evidence: `outputs/execution_jobs/job_5d621824d8594fe8b970cf149a94d3af/outputs/nto_analysis.json`.
- AC1 UV character: `outputs/execution_jobs/job_a2c41f8d397e424c9a1ae96a3ab8dc6c/outputs/nto_analysis.json`.
- Reproducible programs: `code/analyze_observables.py`, `code/analyze_geometries.py`, `code/analyze_thermochemistry.py`, `code/analyze_nto.py`, `code/synthesize_evidence.py`.

Initial ORCA MPI failures were repaired by explicit new native runs; they do not constrain chemical alternatives. A slow B5758 water optimization was cancelled and replaced by a water reoptimization from its converged DMSO geometry. The initial combined TMS optimization/NMR route failed and was corrected to a Link1 sequence. An early wavelength parser field was corrected from wavenumber to wavelength while reusing the native spectra; corrected analyses supersede it. A Hessian-file comment parser and an evidence-synthesis variable error were repaired as new managed analysis attempts. Soft imaginary modes triggered tighter-grid refinement. The refined Q2 Hessian was rejected: an independent fresh analytic frequency calculation again produced impossible frequencies up to 3,343,930.59 cm⁻¹ and a zero-point energy of 61.695116 Eh, so no Q2 Gibbs energy is used. Its raw output remains preserved. Successful job termination was never equated with scientific validity.


# Computed evidence tables

Water spectra use full TD-DFT, non-equilibrium LR-CPCM and sigma=0.12 eV energy broadening; no empirical alignment. NMR uses DMSO and computed TMS.

| Model | Method | Bright root | E / eV | lambda / nm | f | Broadened max / nm |
| --- | --- | --- | --- | --- | --- | --- |
| N | CAM-B3LYP/def2-SVPD | 4 | 2.948621 | 420.5 | 2.807623 | 420.513 |
| A33 | CAM-B3LYP/def2-SVPD | 1 | 2.580085 | 480.5 | 2.236712 | 479.450 |
| A36 | CAM-B3LYP/def2-SVPD | 1 | 2.418612 | 512.6 | 2.315989 | 512.131 |
| A9 | CAM-B3LYP/def2-SVPD | 3 | 2.738880 | 452.7 | 1.295345 | 454.179 |
| B58 | CAM-B3LYP/def2-SVPD | 1 | 2.427632 | 510.7 | 1.816794 | 510.693 |
| Q1 | CAM-B3LYP/def2-SVPD | 1 | 2.678034 | 463.0 | 1.927818 | 457.608 |
| Q2 | CAM-B3LYP/def2-SVPD | 1 | 2.630916 | 471.3 | 3.348080 | 471.248 |
| AN11 | CAM-B3LYP/def2-SVPD | 1 | 2.679563 | 462.7 | 1.874893 | 461.910 |
| B1112 | CAM-B3LYP/def2-SVPD | 2 | 2.504962 | 495.0 | 3.118422 | 494.982 |
| K1 | CAM-B3LYP/def2-SVPD | 4 | 3.404120 | 364.2 | 1.510545 | 360.770 |
| K2 | CAM-B3LYP/def2-SVPD | 5 | 3.555764 | 348.7 | 1.240501 | 352.448 |
| B5758 | CAM-B3LYP/def2-SVPD | 1 | 2.391526 | 518.4 | 3.163310 | 518.410 |
| B4 | CAM-B3LYP/def2-SVPD | 2 | 2.465293 | 502.9 | 3.700770 | 502.923 |
| AC1 | CAM-B3LYP/def2-SVPD | 7 | 3.524277 | 351.8 | 1.253701 | 351.324 |
| N_wb97x | wB97X-D3/def2-TZVPD | 4 | 3.099992 | 400.0 | 2.986222 | 399.976 |
| A33_wb97x | wB97X-D3/def2-TZVPD | 1 | 2.703631 | 458.6 | 2.172159 | 457.493 |
| Q1_wb97x | wB97X-D3/def2-TZVPD | 1 | 2.792299 | 444.0 | 1.903855 | 439.734 |
| Q2_wb97x | wB97X-D3/def2-TZVPD | 1 | 2.746023 | 451.5 | 3.527808 | 451.472 |
| B5758_wb97x | wB97X-D3/def2-TZVPD | 1 | 2.557011 | 484.9 | 3.527159 | 484.884 |
| B4_wb97x | wB97X-D3/def2-TZVPD | 2 | 2.571381 | 482.2 | 3.724264 | 482.183 |
| AC1_wb97x | wB97X-D3/def2-TZVPD | 5 | 3.406561 | 364.0 | 0.792386 | 361.343 |

NMR shifts and corresponding differences, ppm. H45/H46 belong to O58 ring; H55/H56 to O57 ring. Group residuals are predicted minus observed, using +0.15 acid and -0.70 base.

| Model | H45 | H46 | H55 | H56 | Mean | dH45 | dH46 | dH55 | dH56 | Mean delta | Acid delta residual | Base delta residual |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| N | 7.2223 | 7.1046 | 7.0033 | 7.3447 | 7.1687 | +0.0000 | +0.0000 | +0.0000 | +0.0000 | +0.0000 | -0.1500 | +0.7000 |
| A33 | 7.4985 | 7.2377 | 7.2545 | 7.1268 | 7.2794 | +0.2762 | +0.1331 | +0.2512 | -0.2179 | +0.1106 | -0.0394 | +0.8106 |
| B58 | 6.4771 | 6.4776 | 7.1231 | 7.2708 | 6.8371 | -0.7452 | -0.6270 | +0.1198 | -0.0739 | -0.3316 | -0.4816 | +0.3684 |
| B1112 | 6.9254 | 7.2237 | 7.2416 | 6.9238 | 7.0786 | -0.2969 | +0.1191 | +0.2383 | -0.4209 | -0.0901 | -0.2401 | +0.6099 |
| Q1 | 6.6736 | 6.5974 | 7.2423 | 7.1254 | 6.9097 | -0.5487 | -0.5072 | +0.2390 | -0.2193 | -0.2591 | -0.4091 | +0.4409 |
| B5758 | 6.4290 | 6.4457 | 6.4494 | 6.4285 | 6.4381 | -0.7933 | -0.6589 | -0.5539 | -0.9162 | -0.7306 | -0.8806 | -0.0306 |
| AN11 | 7.2415 | 7.1638 | 7.0334 | 7.3736 | 7.2031 | +0.0192 | +0.0592 | +0.0301 | +0.0289 | +0.0344 | -0.1156 | +0.7344 |
| Q2 | 6.5847 | 6.6651 | 6.5797 | 6.6790 | 6.6271 | -0.6376 | -0.4395 | -0.4236 | -0.6657 | -0.5416 | -0.6916 | +0.1584 |
| A36 | 7.3834 | 7.2339 | 7.0247 | 7.3540 | 7.2490 | +0.1611 | +0.1293 | +0.0214 | +0.0093 | +0.0803 | -0.0697 | +0.7803 |
| A9 | 7.0347 | 7.3885 | 7.1582 | 7.2730 | 7.2136 | -0.1876 | +0.2839 | +0.1549 | -0.0717 | +0.0449 | -0.1051 | +0.7449 |
| K1 | 7.3508 | 7.0511 | 7.1188 | 7.2536 | 7.1936 | +0.1285 | -0.0535 | +0.1155 | -0.0911 | +0.0248 | -0.1252 | +0.7248 |
| K2 | 7.0108 | 7.3387 | 7.2545 | 7.1195 | 7.1809 | -0.2115 | +0.2341 | +0.2512 | -0.2252 | +0.0122 | -0.1379 | +0.7122 |
| B4 | 6.3888 | 6.4268 | 6.4268 | 6.3893 | 6.4079 | -0.8335 | -0.6778 | -0.5765 | -0.9554 | -0.7608 | -0.9108 | -0.0608 |
| AC1 | 7.1526 | 7.3155 | 7.0145 | 7.3347 | 7.2043 | -0.0697 | +0.2109 | +0.0112 | -0.0100 | +0.0356 | -0.1144 | +0.7356 |

Selected acid/base optical comparisons (all comparisons remain in JSON).

| Acid | Base | Method | delta lambda / nm | delta E / eV | delta E residual / eV | Acid residual / nm | Base residual / nm |
| --- | --- | --- | --- | --- | --- | --- | --- |
| N | B5758 | CAM-B3LYP/def2-SVPD | 97.897 | -0.556782 | +0.167801 | +70.513 | +78.410 |
| N_wb97x | B5758_wb97x | wB97X-D3/def2-TZVPD | 84.908 | -0.542803 | +0.181780 | +49.976 | +44.884 |
| N | B4 | CAM-B3LYP/def2-SVPD | 82.411 | -0.483135 | +0.241448 | +70.513 | +62.923 |
| N_wb97x | B4_wb97x | wB97X-D3/def2-TZVPD | 82.207 | -0.528483 | +0.196100 | +49.976 | +42.183 |
| A33 | B5758 | CAM-B3LYP/def2-SVPD | 38.960 | -0.194345 | +0.530238 | +129.450 | +78.410 |
| A33_wb97x | B5758_wb97x | wB97X-D3/def2-TZVPD | 27.391 | -0.153089 | +0.571493 | +107.493 | +44.884 |
| A33 | B4 | CAM-B3LYP/def2-SVPD | 23.474 | -0.120699 | +0.603884 | +129.450 | +62.923 |
| A33_wb97x | B4_wb97x | wB97X-D3/def2-TZVPD | 24.690 | -0.138769 | +0.585814 | +107.493 | +42.183 |
| AC1 | B5758 | CAM-B3LYP/def2-SVPD | 167.086 | -1.137431 | -0.412848 | +1.324 | +78.410 |
| AC1_wb97x | B5758_wb97x | wB97X-D3/def2-TZVPD | 123.540 | -0.874213 | -0.149630 | +11.343 | +44.884 |
| AC1 | B4 | CAM-B3LYP/def2-SVPD | 151.599 | -1.063784 | -0.339201 | +1.324 | +62.923 |
| AC1_wb97x | B4_wb97x | wB97X-D3/def2-TZVPD | 120.840 | -0.859892 | -0.135309 | +11.343 | +42.183 |

Refined neutral same-inventory electronic energies relative to N (not free energies).

| Model | Method | dE / kcal mol-1 |
| --- | --- | --- |
| N | wB97X-D3/def2-TZVPD | 0.0000 |
| Q1 | wB97X-D3/def2-TZVPD | 4.3403 |
| Q2 | wB97X-D3/def2-TZVPD | 7.6855 |

Same-inventory electronic energies (not population free energies).

| Model | Solvent | Formula | q | Reference | dE / kcal mol-1 |
| --- | --- | --- | --- | --- | --- |
| N | water | C30H20N6O4 | 0 | N | 0.0000 |
| N | DMSO | C30H20N6O4 | 0 | N | 0.0000 |
| A33 | water | C30H21N6O4+ | 1 | A33 | 0.0000 |
| A33 | DMSO | C30H21N6O4+ | 1 | A33 | 0.0000 |
| A36 | water | C30H21N6O4+ | 1 | A33 | 1.5208 |
| A36 | DMSO | C30H21N6O4+ | 1 | A33 | 1.5086 |
| A9 | water | C30H21N6O4+ | 1 | A33 | 18.5317 |
| A9 | DMSO | C30H21N6O4+ | 1 | A33 | 18.4902 |
| B5758 | water | C30H18N6O4-2 | -2 | B5758 | 0.0000 |
| B5758 | DMSO | C30H18N6O4-2 | -2 | B5758 | 0.0000 |
| B1112 | water | C30H18N6O4-2 | -2 | B5758 | 11.0468 |
| B1112 | DMSO | C30H18N6O4-2 | -2 | B5758 | 11.3730 |
| Q1 | water | C30H20N6O4 | 0 | N | 1.5019 |
| Q1 | DMSO | C30H20N6O4 | 0 | N | 1.5807 |
| Q2 | water | C30H20N6O4 | 0 | N | 2.9333 |
| Q2 | DMSO | C30H20N6O4 | 0 | N | 3.0894 |
| K1 | water | C30H20N6O4 | 0 | N | 23.3298 |
| K1 | DMSO | C30H20N6O4 | 0 | N | 23.3782 |
| K2 | DMSO | C30H20N6O4 | 0 | N | 38.7549 |
| AN11 | DMSO | C30H21N6O4+ | 1 | A33 | 23.0308 |
| AC1 | DMSO | C30H21N6O4+ | 1 | A33 | 28.0236 |
| K2 | water | C30H20N6O4 | 0 | N | 38.7173 |
| AN11 | water | C30H21N6O4+ | 1 | A33 | 22.9738 |
| AC1 | water | C30H21N6O4+ | 1 | A33 | 28.0366 |
