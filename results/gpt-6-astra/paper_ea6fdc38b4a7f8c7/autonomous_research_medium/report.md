# PI1–PI7 alpha-carbonyl TEMPO alkoxyamines

The calculations support a two-stage explanation. The first oxidation is similar across the series: the relaxed +1 states are TEMPO N–O-centered radical cations, with the Cα–Oalkoxy bond lengthened and the N–O bond shortened. Carbonyl identity then controls which follow-up states are accessible. Productive benzoate capture therefore depends on post-oxidation persistence and selectivity, not on the initial oxidation free energy alone.

## Computational workflow and validation

Neutral graphs and zero-based site maps were generated from `data/system.json` with RDKit ETKDGv3/MMFF. All neutral substrates were calculated as charge 0 singlets; oxidized alkoxyamines were calculated as charge +1 doublets. The main calculations used ORCA 6.1.1, r2SCAN-3c/TightSCF/TightOpt/Freq/CPCM(acetonitrile), 298.15 K and 1 atm quasi-RRHO thermochemistry. Selected PI1/PI2/PI7 oxidation comparisons used WB97X-D4/def2-TZVPP/CPCM(acetonitrile). Stationary-point records were checked for normal termination, optimization convergence, 3N frequency counts, imaginary modes, charge/spin sums and mapped connectivity.

The linked cleavage cycles use the following stoichiometry, where A•+ is the alkoxyamine radical cation, C+ or C• is the carbon fragment, and T• or T=O+ is the TEMPO fragment:

`A•+ → C+ + T•` and `A•+ → C• + T=O+`.

For either channel I used

`ΔG_native = [G(C fragment) + G(TEMPO fragment) − G(A•+)] × 627.509474 kcal mol−1`,

then applied the 1 M correction for the extra solute, `RT ln(RT C°/p°) = 1.894 kcal mol−1`, giving `ΔG1M = ΔGnative + 1.894`. For example, the PI1 carbon-cation channel has native ΔG = 15.9275 kcal mol−1 and therefore `15.9275 + 1.8943 = 17.8219 kcal mol−1`; the radical/oxoammonium channel is `3.8938 + 1.8943 = 5.7882 kcal mol−1`. These are endpoint thermodynamics, not activation barriers.

Native outputs and managed analyses are retained under `outputs/execution_jobs/`. The machine-readable linked synthesis is [results.json](results.json). Key derived files are [converged scan comparison](../outputs/execution_jobs/job_23a8efc2bf1b4fb4abf09bd416a722f3/outputs/converged_scan_comparison.json), [HAT pathway audit](../outputs/execution_jobs/job_5d3ce9f6f7594973a9edd5bd9e5ae34d/outputs/hat_pathway_audit.json), and [Weinreb refinement audit](../outputs/execution_jobs/job_4d89082442a447c0b94146d97c6f8c1a/outputs/weinreb_refinement_audit.json).

## Carbonyl functionality and benzoate capture

The supplied electrolysis outcomes in the MeCN baseline are: PI1 secondary ketone, 82% isolated benzoate and quasi-reversible E1/2 = 0.86 V; PI2 methyl ester, 70% crude qNMR and 66% isolated with reversible E1/2 = 0.90 V; PI3 methyl Weinreb amide, 44% with largely reversible E1/2 = 0.87 V; PI4 butyl Weinreb amide, no desired product reported with irreversible Ep/2 = 0.86 V; PI5 aldehyde, target not detected with irreversible Ep/2 = 1.00 V and an extra reverse feature; PI6 acid, target not detected with irreversible Ep/2 = 1.10 V and an extra reverse feature. Nondetection is not an exact zero, and Ep/2 is not E1/2.

The relative molecular oxidation free energies versus PI1 are 0.000, +0.071, −0.023, −0.028, +0.030, +0.079 and +0.155 eV for PI1–PI7, respectively, at r2SCAN-3c. PI1–PI6 therefore span only about 0.10 eV, while their follow-up endpoint energies are more differentiated. The 1 M corrected carbon-cation + TEMPO-radical channel gives 17.82 (PI1 ketone), 26.94 (PI2 ester), 11.61 (PI3 methyl Weinreb), 11.18 (PI4 butyl Weinreb), 31.62 (PI5 aldehyde) and 28.23 kcal mol−1 (PI6 acid). The carbon-radical + oxoammonium channel gives 5.79, 4.25, 7.21, 7.96, 2.27 and 3.80 kcal mol−1 in the same order. Several carbon-cation minima are closed by neighboring-group contacts, so these numbers compare relaxed endpoints rather than open carbocations.

This pattern is consistent with the productive ketone/ester/Weinreb subset and with loss of a reversible couple for aldehyde/acid substrates, but it does not identify the irreversible reaction. Low radical-cleavage endpoint free energies for PI5/PI6 are compatible with strong follow-up driving force; they do not prove a specific aldehyde/acid fate, a rate, or a yield. The constrained Cα–O scans reinforce that the carbonyls have different profiles but are not barriers: the endpoint rises from 1.50 to 3.60 Å are 12.59 (PI1), 15.44 (PI2), 17.62 (PI3) and 12.71 kcal mol−1 (PI5). PI1 and PI5 show a profile maximum near 2.20 Å; PI2 and PI3 rise toward the long-distance endpoint. PI4 was incomplete and PI6/PI7 ended in ORCA GUESS/Startup errors, so no scan value is assigned to them.

## Methyl versus butyl Weinreb amides

PI3 is C14H28N2O3 and PI4 is C17H34N2O3: the butyl side chain adds three carbons. Matched DFT refinement gives cis-minus-trans free-energy gaps of 2.756 (PI3 neutral), 2.820 (PI3 cation), 2.928 (PI4 neutral) and 2.307 kcal mol−1 (PI4 cation), all favoring trans. The refined cation carbonyl-O···TEMPO-N distances are 2.513 Å for PI3 and 2.849 Å for PI4; matched neutral trans distances are 3.886 and 3.929 Å. These are conformer descriptors, not barriers or populations.

The local electronic descriptors are similar enough that they do not explain the experimental contrast by themselves. In neutral matched parents, the Mulliken alpha/carbonyl-C/carbonyl-O charges are approximately −0.024/+0.040/−0.478 e for PI3 and +0.002/−0.113/−0.446 e for PI4. In the cations they are +0.139/−0.041/−0.406 e and −0.031/+0.014/−0.432 e. The computed oxidation free energies and both cleavage channels are also close, yet PI3 gives 44% and PI4 has no reported target.

The new H-transfer calculations provide a concrete but incomplete possible distinction. PI3 uses the terminal methyl C0–H19 map; PI4 uses a butyl-chain C2–H28 map. Each OptTS/Freq calculation converged a +1 doublet with one prominent imaginary frequency: −1702.48 cm−1 for PI3 and −1502.84 cm−1 for PI4. Relative to the selected cation minimum, the candidate HAT free-energy differences are 24.54 and 16.31 kcal mol−1, respectively. Their donor C–H/H···N distances are 1.339/1.326 Å (PI3) and 1.362/1.351 Å (PI4). One IRC branch for each follows C–H elongation and H···N shortening to an H-transfer-like endpoint. The reverse PI3 branch stopped after a partial donor-side path with an ORCA startup error; the reverse PI4 branch reached 20 iterations without convergence. Thus HAT is a supported mechanistic possibility and a useful hypothesis for side-chain-dependent diversion, but it is not a predicted rate, yield, product identity or complete reaction network.

## Primary versus secondary ketone

PI7 is the primary phenyl ketone and PI1 the secondary phenyl ketone. At matched r2SCAN-3c conditions PI7 is harder to oxidize by +0.155 eV; the WB97X-D4 sensitivity comparison gives +0.191 eV. This agrees with the direction of the MeCN CV shift from PI1 E1/2 = 0.86 V to PI7 E1/2 = 0.95 V. A connectivity-preserving PI7 carbon-cation endpoint has a 1.562 Å alpha-carbonyl-O contact and a 1 M corrected cleavage ΔG of 22.45 kcal mol−1, compared with 17.82 kcal mol−1 for PI1. That relaxed endpoint supports substantial post-cleavage structural relaxation and possible diversion or persistence, but it is not a persistence lifetime or capture barrier.

The PI7 electrolysis result is 12% crude qNMR benzoate with 10% substrate remaining, but it was measured in a different DCM screen: different concentration, base, supporting electrolyte and water definition, and 6 F/mol rather than the 13 F/mol MeCN baseline used for PI1–PI6. The primary/secondary calculation therefore supports a harder oxidation and a different cation-relaxation landscape, while the yield comparison remains confounded by reaction conditions.

## What is supported and what remains unresolved

The strongest support is for (i) a common TEMPO-centered oxidation followed by carbonyl-dependent endpoint/follow-up energetics, (ii) similar methyl/butyl Weinreb equilibrium descriptors that do not explain the product contrast, with candidate HAT pathways offering a testable diversion hypothesis, and (iii) a primary-ketone oxidation penalty consistent with the CV direction. The identity of the irreversible PI4–PI6 chemistry, the exact benzoate-capture transition state, explicit benzoate/base/water roles, conformer populations under electrolysis, and a quantitative relation between any computed barrier and yield remain unresolved. No absolute configuration or enantiopurity was assumed.

All conclusions are limited by implicit solvent, absent electrode/interface and ion-pair models, no Fc-referenced calibration of computed free energies, incomplete reaction networks, and different experimental yield bases. Exact product yields were not inferred from computation.
