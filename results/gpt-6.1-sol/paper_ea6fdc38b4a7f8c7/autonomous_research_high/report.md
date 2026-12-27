# Carbonyl-dependent benzoate capture and electrochemical persistence

The calculations support a competition between oxidation, C–O activation and subsequent chemistry. They do not support a single ordering of benzoate yield by oxidation potential, product stability, or steric accessibility. The secondary ketone is easier to fragment than the ester and methyl Weinreb amide in matched molecular models. The primary ketone has a shorter, stronger C–O bond and a less stabilized carbon radical than the secondary ketone, so persistence during CV can coexist with less productive capture. The two Weinreb amides have nearly identical intact-state electronics, but different conformational energetics and different accessible rearranged fragment endpoints. These are molecular explanations for possible branching; the calculations do not establish the rate-determining step or identify the products responsible for irreversible CV waves.

## Experimental frame and molecular identities

The input observations are supplied context, not calculated yields. PI1 is PhCO–CH(Me)–O–TEMPO; PI2 is MeOCO–CH(Me)–O–TEMPO; PI3 is MeO–N(Me)–CO–CH(Me)–O–TEMPO; PI4 replaces that alpha methyl with n-butyl; PI5 is OHC–CH(Me)–O–TEMPO; PI6 is HOCO–CH(Me)–O–TEMPO; PI7 is PhCO–CH2–O–TEMPO. Here TEMPO denotes its piperidine nitrogen framework, with the explicit O–N linkage retained in every molecular graph. Atom-mapped SMILES, element identities, explicit hydrogens and geometry-row mappings are in [screen_manifest.json](../research/screen_manifest.json). The graphs follow the full supplied names and specify no absolute configuration or enantiopurity.

| Substrate | Supplied benzoate outcome | Separate MeCN CV, V vs Fc/Fc+ |
|---|---|---|
| PI1 secondary ketone | 82% isolated | quasi-reversible E1/2 0.86 |
| PI2 methyl ester | 70% crude quantitative 1H NMR; 66% isolated | reversible E1/2 0.90 |
| PI3 methyl Weinreb amide | 44%, yield basis unspecified | largely reversible E1/2 0.87 |
| PI4 butyl Weinreb amide | no desired product reported | irreversible Ep/2 0.86; no additional reverse feature |
| PI5 aldehyde | desired product not detected | irreversible Ep/2 1.0; pronounced additional reverse peak |
| PI6 acid | desired product not detected | irreversible Ep/2 1.1; pronounced additional reverse peak |
| PI7 primary ketone | 12% product and 10% starting material, crude quantitative 1H NMR | reversible E1/2 0.95 |

PI1–PI6 electrolysis used 0.3 mmol substrate in 3.0 mL MeCN, benzoic acid 3 equivalents, collidine 2 equivalents, TBAPF6 0.3 mmol, water 50 microliters, graphite anode/Pt cathode, 15 mA, 13 F/mol at room temperature. PI7 instead used DCM at 0.2 M, collidine 1 equivalent, benzoic acid 3 equivalents, TBAPF6 0.1 M, 15 mA and 6 F/mol; its water content is unspecified. The separate CV experiments used MeCN, substrate 2.5 mM, TBAPF6 0.1 M and 250 mV/s, with ferrocene calibration. Thus Ep/2 is not interchangeable with a reversible E1/2, and CV persistence does not imply survival through preparative electrolysis. Nondetection is not an exact zero and no detection limit is available. The PI7 result is not a matched 82%-versus-12% substitution experiment. See [system.json](../data/system.json).

## Computational model and validation

The dependency-ordered plan and decisions are retained in [plan.md](../research/plan.md). RDKit 2025.09.5 ETKDGv3 (seed 291127), MMFF94s and diverse seed selection generated neutral and electronic-state starting structures. Most intact substrates began from 192 embeddings; the Weinreb amides used 384. There were 163 GFN2-xTB 6.7.1 tight optimizations with ALPB(MeCN). Representative structures were refined in ORCA 6.1.1 with B97-3c, TightSCF, TightOpt and SMD(acetonitrile), followed by analytic frequencies at 298.15 K. Of the initial 80 refinements, 73 were validated minima, six had imaginary modes and one had a native PROPINT failure despite an outer success record. Those seven were excluded. The failed PI4 neutral refinement is job_e85fb025944247a78cb20b553df6bbeb; other valid PI4 neutral conformers were available. Targeted refinements subsequently tested Weinreb rotamers, displaced the PI4 cation's negative mode, and tested acid states.

Electronic comparisons use PBE0-D4/def2-TZVP, RIJCOSX/def2-J, DefGrid3, TightSCF, SMD(MeCN) single points on the B97 structures. The initial 73 hybrid checks all converged. These are not hybrid-optimized stationary points. Every state has explicit charge and multiplicity: intact neutral (0, singlet); intact radical cation (+1, doublet); carbon fragment radical (0, doublet); carbon fragment cation (+1, singlet); TEMPO radical (0, doublet); TEMPO oxoammonium (+1, singlet); benzoate (−1, singlet); benzoate product (0, singlet). Acid-speciation alternatives are specified separately below. Geometry rows and atom maps were preserved; carbonyl C/O are maps 1/2, alpha C is 3, leaving O/N are 4/5, Weinreb N/O/OMe-carbon are 6/7/8, and the first alpha side-chain carbon is 9. Charge/multiplicity in output and input are checked, not inferred from XYZ comments.

Free energies combine hybrid electronic energies with B97 thermochemical corrections. ORCA's native quasi-RRHO treatment was supplemented by an entropy-only floor of 100 cm−1 for positive low modes as a sensitivity model. The 1 M correction is Δn RT ln(24.4654) at 298.15 K. Such harmonic/continuum corrections and incompletely sampled conformer populations have systematic uncertainty; differences near 1 kcal/mol should not be treated as decisive. Symmetry/enantiomer duplicate basins may remain in the broader sampled ensemble. The explicitly compared syn/anti pairs below are not asserted to be complete experimental populations.

The actual inputs, geometries, logs, frequencies and receipts are retained in [xtb_raw.tar.gz](../research/xtb_raw.tar.gz), [dft_raw.tar.gz](../research/dft_raw.tar.gz), [hybrid_raw.tar.gz](../research/hybrid_raw.tar.gz), and the corresponding submission manifests. Each archive retains workspace-relative job paths; a job_id resolves, for example, to `outputs/execution_jobs/<job_id>/stdout.log` inside the archive. Analysis programs are retained under `research/analysis_code/`. [dft_analysis.json](../research/dft_analysis.json) records excluded structures and [hybrid_comparison.json](../research/hybrid_comparison.json) records complete quantities and balanced cycles.

## Carbonyl functionality: productive activation and competing chemistry

The following table uses the lowest modeled qH100 conformer of each state. All energies are kcal/mol. The oxidized radical channel is A•+ → C• + TEMPO+; net capture is A•+ + BzO− → benzoate product + TEMPO•. These are balanced endpoint energies, not barriers or a claim that net capture follows that radical channel.

| Substrate | ΔE homolysis, neutral | ΔE oxidized radical channel | ΔG oxidized channel, 1 M | ΔG net capture, 1 M | relative oxidation, V | C–O neutral / oxidized, Å |
|---|---:|---:|---:|---:|---:|---|
| PI1 | 30.70 | 22.24 | 4.53 | -40.09 | -0.000 | 1.4368 / 1.4811 |
| PI2 | 34.46 | 24.95 | 8.13 | -40.44 | +0.032 | 1.4330 / 1.4755 |
| PI3 | 35.14 | 27.83 | 10.49 | -38.60 | -0.073 | 1.4359 / 1.4894 |
| PI4 | 36.01 | 28.33 | 11.18 | -38.10 | -0.082 | 1.4361 / 1.4877 |
| PI5 | 30.66 | 20.44 | 4.94 | -41.05 | +0.066 | 1.4341 / 1.4769 |
| PI6 | 33.61 | 24.56 | 8.09 | -40.06 | +0.011 | 1.4291 / 1.4746 |
| PI7 | 37.73 | 26.50 | 8.73 | -41.05 | +0.125 | 1.4100 / 1.4620 |

Oxidation is predominantly on the N–O unit: its summed Hirshfeld spin is 0.7446–0.7739 across the seven radical cations, with <S²> approximately 0.755, close to the doublet value 0.75. N–O contracts from approximately 1.45 Å to 1.33–1.34 Å while alpha-C–O lengthens. This is consistent with oxidation activating the alkoxyamine linkage. The alpha carbon itself carries only 0.021–0.030 spin in the intact radical cation. An oxidized alkoxyamine should therefore not be represented as a preformed free alpha-carbonyl radical or carbocation.

For PI1/PI2/PI3, the neutral homolysis energies are 30.70/34.46/35.14 kcal/mol and oxidized radical-channel energies are 22.24/24.95/27.83 kcal/mol. Their modeled 1 M free energies are 4.53/8.13/10.49 kcal/mol. The ketone-derived radical has more delocalized spin: alpha-carbon Hirshfeld spin 0.531 versus 0.592 for the ester and 0.588 for the methyl Weinreb amide. These independent comparisons support carbonyl-dependent radical stabilization and fragmentation thermodynamics, making productive activation of PI1 more favorable than PI2/PI3 along this candidate channel. They are compatible with, but cannot quantitatively explain, the supplied yield ordering. The Weinreb amide also has a locally crowded geometry: the probe-free backside-accessibility descriptor is 39.48%, versus 69.53% for PI1 and 68.77% for PI2. It measures point accessibility at 3 Å within a 45° cone outside Bondi spheres, not a benzoate transition-state barrier.

The relative oxidation model gives PI2 +0.032 V and PI3 −0.073 V versus PI1. It captures similar accessibility of oxidation, but does not accurately reproduce the small measured PI3–PI1 difference (+0.01 V). No absolute Fc-referenced potential was computed. A favorable oxidation is therefore insufficient to ensure a high capture yield. Net benzoate capture is strongly exergonic for all seven (−38.10 to −41.05 kcal/mol in this model), including the failed substrates. Product stability alone cannot explain the productive/nonproductive divide.

The aldehyde PI5 is particularly instructive. Its radical-channel electronic cost is only 20.44 kcal/mol and alpha-radical spin is 0.512, consistent with a delocalized, readily accessible radical endpoint. Yet it gives no detected benzoate. Its separately optimized carbon cation does not remain the named alpha cation: the aldehydic hydrogen moves to the alpha carbon, producing an acylium-type connectivity. The relaxed cation + TEMPO• endpoint is only +2.71 kcal/mol electronically relative to intact PI5•+. This establishes an alternative low-energy structure, not the barrier for reaching it or an observed side product. Thus an aldehyde can undergo chemical follow-up and lose CV reversibility without delivering productive benzoate capture. The extra reverse peak remains unassigned.

Neutral PI6 behaves much like PI2 in the molecular model: oxidized radical-channel ΔG is 8.09 versus 8.13 kcal/mol and relative oxidation is only +0.011 V versus PI1. That model does not explain the measured irreversible 1.1 V half-peak or identify its additional reverse peak. The acid introduces protonation equilibria and a distinct carboxylate redox manifold, which require an explicit sensitivity test; one cannot explain its behavior simply by renaming it an ester or by assuming decarboxylation.

## Methyl versus butyl Weinreb amides

The replacement of methyl by n-butyl is not a large change in the intact electronic oxidation site. PI3/PI4 have radical-cation C–O lengths 1.4894/1.4877 Å, N–O lengths 1.3315/1.3312 Å, alpha-carbon Hirshfeld charges +0.0844/+0.0824 e and N–O spin sums 0.7637/0.7660. Their relative oxidation predictions differ by only about 0.009 V. The relaxed radical-channel energies differ by 0.50 kcal/mol electronically (27.83/28.33), with modeled free energies 10.49/11.18 kcal/mol. Their net capture free energies also differ by only about 0.51 kcal/mol. These differences cannot by themselves account convincingly for 44% versus no reported desired product or largely reversible versus irreversible CV.

Both favor an anti Weinreb rotamer, defined by Ocarbonyl–Ccarbonyl–Nweinreb–Oweinreb torsion near ±170°, rather than syn near 0°. But oxidation strengthens that preference much more for PI3:

| Pairwise syn minus anti, kcal/mol | PI3 methyl | PI4 butyl |
|---|---:|---:|
| Neutral, hybrid qH100 | 1.84 | 2.00 |
| Radical cation, hybrid qH100 | 5.15 | 2.32 |
| Radical cation, B97 qH100 sensitivity | 4.94 | 2.49 |

The two-basin Boltzmann model gives syn fractions 0.000167 for PI3•+ and 0.01969 for PI4•+ at 298.15 K. These quantify a markedly smaller syn penalty in PI4, not measured populations or reaction rates. Structurally, the anti radical cations bring the Weinreb methoxy oxygen close to alpha C (2.659 Å in PI3 and 2.665 Å in PI4), whereas syn opens that distance to 3.749 and 3.719 Å. Consequently, the side chain changes the energetic accessibility of distinct local geometries even though the lowest anti conformers have nearly identical electronics. The data test conformational gating as a plausible contributor, but do not identify which rotamer undergoes productive capture or unproductive reaction.

Simple longer-chain shielding is a weak explanation in the tested geometry. Overall backside accessibility is 39.48% for PI3 and 37.25% for PI4; the side-chain-only occlusion is 8.21% and 8.45%. The Weinreb group dominates the local crowding more than the extra butyl atoms in this descriptor. Explicit nucleophile, ion-pair and solvent effects are absent, so this does not establish equal capture barriers.

The butyl chain also supplies additional hydrogen-transfer/rearrangement possibilities. A targeted PI4 carbon-fragment optimization, displaced along a previously negative mode, found a true minimum with 81 frequencies and no imaginary mode (lowest positive mode 35.98 cm−1). Relative to the original fragment mapping, H row 18 moves from beta C row 7 toward carbonyl O row 1 (O–H 0.9865 Å), and H row 20 moves from gamma C row 8 to alpha C row 6 (C–H 1.0925 Å). The hybrid energy of this rearranged cation + TEMPO• is +1.66 kcal/mol relative to PI4•+, whereas the PI3 relaxed cation channel is +31.20 kcal/mol and has a short carbonyl-O/alpha-C contact. The endpoints have different connectivity; this is not a 29.5 kcal/mol difference between equivalent unrearranged ions or between activation barriers. It demonstrates additional thermodynamic escape structures available to the butyl substrate. The second displaced PI4 structure retained a −39.13 cm−1 mode and was excluded.

Taken together, these tests favor a branching explanation involving conformational access and subsequent chemistry over a large shift of initial oxidation or simple extra alkyl shielding. They do not establish the actual irreversible pathway. Elimination, further oxidation, hydrogen transfer, fragmentation or intramolecular capture remain possible chemical fates rather than experimentally identified products. See [profile_hybrid_analysis.json](../research/profile_hybrid_analysis.json), [targeted_partial_analysis.json](../research/targeted_partial_analysis.json) and [PI4_cation_analysis.json](../research/PI4_cation_analysis.json).

## Primary versus secondary ketones

PI7 has a shorter neutral C–O bond than PI1 (1.4100 versus 1.4368 Å), and the radical-cation bond remains shorter (1.4620 versus 1.4811 Å). Neutral homolysis costs 37.73 versus 30.70 kcal/mol; the oxidized radical channel costs 26.50 versus 22.24 kcal/mol, or 8.73 versus 4.53 kcal/mol with modeled 1 M free-energy corrections. The primary carbon radical is less delocalized (alpha spin 0.618 versus 0.531). Removing the alpha methyl therefore increases the thermodynamic resistance to the tested C–O cleavage channel despite reducing crowding. The point-accessibility descriptor actually favors PI7 (87.82% versus 69.53%); simple steric inhibition of primary substitution is contradicted by that model.

The calculated relative oxidation difference is +0.125 V for PI7 versus PI1, consistent in sign and approximate scale with the measured +0.09 V difference between their MeCN E1/2 values. The primary radical cation can thus be harder to form and more resistant to carbon-radical separation while still having a reversible CV wave. Once benzoate product is formed, it is no less favorable: net capture ΔG is −41.05 versus −40.09 kcal/mol. Persistence is a property of redox cycling on the CV timescale; productive capture requires access to chemical pathways under preparative electrolysis conditions. These are distinct requirements.

The molecular comparison explains why reversibility and efficient capture need not coincide. It does not assign the full 82%-versus-12% difference to primary/secondary substitution: the PI7 electrolysis used DCM, different concentration/base/water information and 6 rather than 13 F/mol. Only 10% starting material remained in that screening entry, so reversible CV also cannot be equated with overall preparative recovery. The unaccounted material and relative roles of solvent, charge passed, decomposition and capture kinetics remain unresolved.

## Acid-speciation sensitivity

PI6 was also modeled as a carboxylate (−1, singlet), its one-electron-oxidized species (0, doublet), a decarboxylated carbon radical retaining the C–O–N linkage (0, doublet), and CO2 (0, singlet). All four B97 Opt/Freq structures were minima and all four hybrid single points converged with the declared states. This calculation tests an alternative protonation state; it does not assign a carboxylate fraction under either experiment.

The optimized oxidized carboxylate retains its carbonyl-carbon/alpha-carbon bond at 1.6117 Å, with C–O distances in COO of 1.2366 and 1.2479 Å. Its hybrid Hirshfeld spin is distributed: 0.5910 on the alkoxyamine N–O unit and 0.1991 on COO. It is not a purely localized acyloxyl radical. Relative to oxidation of neutral PI6, oxidation of this carboxylate is 0.329 V easier in the balanced exchange model. That sensitivity makes neutral-acid-only potential predictions inadequate, but does not reproduce or assign the experimental irreversible peak.

The balanced endpoint reaction, oxidized carboxylate → decarboxylated radical + CO2, has ΔE = −5.30 kcal/mol and modeled ΔG(1 M, 298.15 K) = −18.12 kcal/mol. Thus decarboxylation is thermodynamically available if this manifold is populated. A transition state, rate and experimental side product were not established; mixed spin localization further cautions against assuming immediate Kolbe-type decarboxylation. Acid/base speciation, hydrogen bonding, ion pairing and proton-coupled chemistry can change the active redox population. The acid calculation identifies a plausible competing sink and why the neutral ester analogy fails, while leaving the reverse-peak identity unresolved. Sources: [acid_states_analysis.json](../research/acid_states_analysis.json), [acid_sensitivity_final.json](../research/acid_sensitivity_final.json), [acid_states_raw.tar.gz](../research/acid_states_raw.tar.gz), [acid_hybrid_raw.tar.gz](../research/acid_hybrid_raw.tar.gz).

## Independent constrained-path check

Seven radical-cation C(alpha)–O relaxed scans were attempted in SMD(MeCN), each from its matched intact minimum to 3.3 Å in 15 constrained steps. PI1/PI2/PI3/PI5/PI6 completed all steps. PI4 reached 12 converged points through 2.9116 Å; PI7 reached eight through 2.3810 Å. Both then hit an optimization-cycle limit and terminated in PROPERTIES/SHARK. Their outer managed status was success, but the native calculation was scientifically incomplete. Failed points are excluded and 3.3 Å energies are unavailable. The retained prefixes are useful for early stretching comparisons; a late endpoint was not reconstructed.

At point 5 (approximately 2 Å), hybrid electronic energy rises are 16.00/17.72/17.60/18.07/15.82/17.71/20.61 kcal/mol for PI1–PI7. The PI7–PI1 difference independently supports greater primary-ketone resistance to C–O extension. PI3 and PI4 remain close along the tested early path; their experimental difference is not explained by a large change in initial C–O activation. The small differences between these points also include slightly different fixed distances because each scan starts at its own optimized bond length.

At 3.3 Å, complete paths give the following values. All energies are relative electronic energies, in kcal/mol; endpoint spin is B97 Mulliken spin on the N–O unit and is not directly interchangeable with Hirshfeld populations.

| Substrate | B97 rise at 3.3 Å | PBE0 rise at 3.3 Å | endpoint NO Mulliken spin |
|---|---:|---:|---:|
| PI1 | 14.02 | 20.97 | 0.109 |
| PI2 | 14.02 | 21.70 | 0.128 |
| PI3 | 15.50 | 24.74 | 0.218 |
| PI4 | unavailable | unavailable | unavailable |
| PI5 | 11.45 | 17.45 | 0.068 |
| PI6 | 14.15 | 21.40 | 0.099 |
| PI7 | unavailable | unavailable | unavailable |

![Constrained C–O stretching profiles; PI4 and PI7 stop at their last converged points](../research/cleavage_profiles.svg)

The complete paths transfer much of the spin toward the carbon fragment as C–O extends; no hydrogen reassignment is detected along the retained scan points. They therefore test a different, constrained branch from the separately relaxed rearranged cations. The aldehyde path is relatively low in energy, while productive capture still fails experimentally. This reinforces the distinction between activation and productive branching. Neither a scan maximum nor a 3.3 Å energy is a validated transition state, activation free energy, dissociation rate or yield. The scans omit benzoate and alternative coordinates. Source records are in [final_profiles.json](../research/final_profiles.json), with native failure logs in [PI4_PI7_partial_scan_raw.tar.gz](../research/PI4_PI7_partial_scan_raw.tar.gz).

## Energy definitions, arithmetic and reference conventions

Write A for an intact alkoxyamine, C for its alpha-carbonyl carbon fragment, T• for TEMPO radical and T+ for TEMPO oxoammonium. Neutral homolysis is A → C• + T•, with ΔE = E(C•)+E(T•)−E(A). The oxidized radical channel is A•+ → C•+T+, with ΔE = E(C•)+E(T+)−E(A•+). The alternative cation channel is A•+ → C+ + T•; each C+ endpoint is labeled by its actual optimized connectivity. Net capture is A•+ + BzO− → benzoate product + T•, with ΔE = E(product)+E(T•)−E(A•+)−E(BzO−). This balanced net reaction is a thermodynamic reference and does not prescribe its microscopic sequence.

For every cycle, ΔG1M = 627.509474 ΣνGqH100 (Hartree) + Δn RT ln(24.4654), where R = 0.001987204259 kcal mol−1 K−1 and T = 298.15 K. Atom-count and charge residuals were explicitly checked to be zero. Relative oxidation uses the balanced exchange Ai + A1•+ → Ai•+ + A1, divided by F = 23.060548 kcal mol−1 V−1; PI7 gives 2.892215/23.060548 = +0.125418 V. It removes the absolute electrode/free-electron reference. Values are therefore relative predictions, not computed absolute volts versus Fc/Fc+.

For acid decarboxylation, ΔE = [−561.866847703252 + (−188.467270877087) − (−750.325671503754)] × 627.509474 = −5.300621 kcal/mol; qH100 and 1 M corrections give −18.122551 kcal/mol. The carbon/oxygen/hydrogen/nitrogen and charge balances are exact. The full signed terms and arithmetic for representative cleavage, capture, exchange and acid cycles are supplied in [energy_arithmetic.md](../research/energy_arithmetic.md); all seven cycles are in [hybrid_comparison.json](../research/hybrid_comparison.json).

## Scope, remaining uncertainty and reproducibility

The supported molecular factors are carbonyl-dependent radical stabilization, oxidation-induced bond reorganization, Weinreb conformational energetics, availability of rearranged fragment structures, and primary/secondary C–O strength. These factors explain why CV persistence and productive benzoate capture can diverge. The calculations narrow the explanation but do not uniquely determine the operative pathway for PI4, PI5 or PI6. In particular, conformer preferences and endpoint energies cannot establish which intermediate is reached on the experimental timescale. No side product or reverse peak is assigned.

Explicit water, benzoate association, collidinium, electrolyte ion pairs, electrode surfaces, applied potential, diffusion and proton-coupled paths were not modeled. A matched DCM kinetic comparison for PI7 was not performed. Continuum and thermochemical errors, incomplete conformer sampling and approximate charge/spin partitions limit small numerical differences. The finite set of constrained paths has no transition-state/IRC validation. These limitations preclude exact yield, stereochemical or full-network predictions, which are outside scope.

All scientific generation, electronic calculations, parsing, numerical comparisons and plotting ran as observable managed native or analysis jobs. Infrastructure recovery queried original saved submissions; it did not authorize duplicates. Independent calculations were submitted concurrently within the 48-core, 204800 MiB, zero-GPU envelope. Most ORCA jobs used four cores; selected later checks used eight. PI1 scan single points requested eight cores while their input PAL remained four, leaving part of that allocation unused; all actual and requested settings are retained. Analysis jobs used one core. The audit summary below reports sampled CPU accounting rather than claiming exact utilization. Failed analysis versions and excluded native results remain auditable.

[artifact_resolution.md](../research/artifact_resolution.md) explains how every analysis job_id resolves to archived native inputs, output logs and geometries. [results.json](results.json) links hypotheses, investigations, numerical evidence and conclusions. The retained [analysis code](../research/analysis_code/build_submission.py), submission receipts, [archive member index](../research/archive_members.txt) and [hash list](../research/artifact_hashes.sha256) support reproduction.

The resource-audit snapshot contains 372 managed jobs (370 outer successes and two failed analysis versions), followed by one successful final submission-authoring job. Sampled process-tree user plus system CPU usage totals 481.09 CPU-hours; summed job wall time is 134.54 hours, which is not elapsed run time because jobs ran concurrently. Missing usage counters can undercount CPU use. Native scientific failures within outer successes are separately documented above. Full definitions and budget are in [resource_summary.json](../research/resource_summary.json); final report-job records are retained in `research/final_report_job_raw.tar.gz`.
