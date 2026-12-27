# Mn ligand environment and acetophenone transfer hydrogenation

## Answer and scope

For the configurations investigated, sulfur coordination stabilizes some resting states but does not uniformly lower the cost of catalysis. The sulfur-bearing NN3 branch (detached S arm, three CO ligands) has lower **resting-state-referenced hydride-transfer demands** than the NNS2 branch (bound S, two CO ligands) in both the Me and tBu series. Isopropanol oxidation is the harder of the two matched half-reaction demands. The result is conditional on the calculated states and pathways; it is not a measured turnover barrier or a determination of catalyst populations.

The supplied experimental control is the distinct sulfur-free **[Mn(HL₀)Br(CO)₃]** precursor. None of the sulfur-bearing NN3 candidates below is that control. The experimental observations establish mild-condition activity of both precursor families and slightly better performance of the sulfur-free control, but do not establish their active species or product ee. The calculations provide a chemically consistent explanation involving coordination accessibility and resting-state stabilization, rather than a quantitative prediction of the small experimental activity difference.

All energies below are kcal mol⁻¹ unless stated otherwise. Primary Gibbs values use 298.15 K and the stated 1 atm thermochemical reference in CPCM isopropanol.

| Configuration | Effective oxidation | Effective S reduction | Effective R reduction | Oxidation − S reduction | Oxidation − R reduction | S − R |
|---|---:|---:|---:|---:|---:|---:|
| Me NN3 | 12.164 | 9.731 | 10.746 | 2.434 | 1.419 | −1.015 |
| Me NNS2 | 18.039 | 15.709 | 15.438 | 2.330 | 2.601 | +0.271 |
| tBu NN3 | 12.060 | 9.820 | 10.831 | 2.240 | 1.230 | −1.010 |
| tBu NNS2 | 18.788 | 16.401 | 16.432 | 2.387 | 2.356 | −0.031 |

These values were recomputed from retained state energies in the [balanced paired comparison](../outputs/execution_jobs/job_cdccea7558524757b92fb1ac16daa6e8/outputs/final_comparison_tables.json), using [this complete analysis program](../code/final_comparison_tables.py). The underlying states, native calculations and precise arithmetic are retained in that file and its named inputs.

## Models, independent choices and validation strategy

The ligand graphs and known precursor charge/coordination were retained. Initial sulfur-containing precursors are cationic Mn(I), NNS, three carbon-bound CO, with external bromide; the sulfur-free control is neutral with coordinated bromide. Candidate activation was not assigned from those precursor structures: amido NN/NNS environments with two and three CO ligands, amine–Mn hydrides, inner-sphere isopropoxides and hydrogen-bonded alcohol complexes were constructed and optimized. Selected triplets and alternative conformers were tested. NN/NNS labels refer to the **optimized** donor environment, not merely the initial seed.

The dependency order was structure/conformer screening, optimization and Hessians, transfer-path searches, reaction-mode/IRC and proton-transfer validation, hybrid single-point sensitivity, then balanced thermochemical analysis. Independent native calculations were submitted concurrently; completed pilots and substrates were reused. All scientific calculations and numerical analyses used managed Chemistry MCP jobs. Native input decks, stdout, Hessians and geometries remain in the corresponding `outputs/execution_jobs/job_.../` directories. The [working plan](research_plan.md) and [recovery record](../outputs/resume_progress.md) document changes and unsuccessful searches.

Primary calculations used **ORCA 6.1.1, r2SCAN-3c**, its native composite basis/dispersion/gCP treatment, TightSCF, and CPCM with dielectric 19.264 and refractive index 1.3776. Selected active states are neutral singlets, formally Mn(I), with amido or amine/hydride proton inventories as specified. The precursor cations, tert-butoxide anion, and screened triplets retain their separate charges/spins. Frequencies supply zero-point, thermal and entropy contributions; quasi-RRHO uses a 100 cm⁻¹ reference and 1 cm⁻¹ cutoff at 298.15 K. Reported electronic profile energies are explicitly distinguished from Gibbs energies.

Minima require converged geometry optimization, normal termination, appropriate composition/coordination and no significant imaginary vibrational modes. A transfer saddle additionally requires one imaginary mode and its chemical assignment; IRC endpoints and relaxed profiles test connection to the intended chemistry. The final Hessian is used, not an initial optimization Hessian or the count of imaginary perturbations. Failed, unconverged, chemically changed and cancelled candidates do not supply claimed barriers. In particular, an earlier invalid tBu NN3 amido structure was replaced by a chemically valid optimization; it is not used for stabilization comparisons.

The hybrid sensitivity is **PBE0-D4/def2-TZVP, RIJCOSX/def2-J, DEFGRID3, TightSCF and the same CPCM**, evaluated on r2SCAN geometries. Its composite Gibbs energy is

`Gcomp = E(PBE0-D4) + G(r2SCAN-3c) − E(r2SCAN-3c)`.

These are method-sensitivity corrections, not independently validated hybrid stationary points. Explicit K⁺/Br⁻ ion pairs, solvent clusters, bulk concentrations and an exhaustive conformational ensemble are omitted. Thus ionic formation energies and sub-kcal stereochemical differences merit particular caution. No 80 °C kinetic extrapolation is made from the 298.15 K calculations.

## Formation, CO inventory and alcohol stabilization

Let P_R⁺ denote [Mn(HL_R)(CO)₃]⁺ and A_R,n the deprotonated amido candidate with n CO. Formation is balanced as

`P_R⁺ + tBuO⁻ → A_R,n + tBuOH + (3−n) CO`.

External Br⁻ and K⁺ cancel as omitted spectators in this model. Sulfur opening retains the entire ligand; it does not delete the S-containing arm. The [exact thermochemical ledger](../outputs/execution_jobs/job_3a8b41ac9fbe46b9befbe1eca9ac2348/outputs/thermo_ledger_exact_standard_state.json) gives every stoichiometric coefficient, component Gibbs energy and native job.

| Formation product | Me | tBu |
|---|---:|---:|
| NN3 amido + tBuOH | −38.881 | −18.904 |
| NNS3 amido + tBuOH | −39.274 | −17.567 |
| NNS2 amido + CO + tBuOH | −28.538 | −8.722 |

For example, Me NN3 formation is `627.509474 × [−2366.44862929 −233.51750454 +2366.89411013 +233.01006270] = −38.8811 kcal mol⁻¹`. The components are product amido, tBuOH, precursor and tert-butoxide, respectively.

At identical three-CO inventory, `G(NNS3)−G(NN3)` is **−0.393 for Me and +1.337 for tBu**. The near-degeneracy makes hemilabile S coordination plausible; the bulky tBu arm shifts this particular pair toward S opening. PBE0 composite differences are −1.399 and +0.282, respectively, so the magnitudes are method-sensitive. The [ligand sensitivity analysis](../outputs/execution_jobs/job_94c59149390b45288e16eb4218dc2c9e/outputs/ligand_stabilization_hybrid_sensitivity.json) retains the native sources.

`NN3 → NNS2 + CO` costs **10.343 (Me), 10.182 (tBu)**. Starting from NNS3 instead costs **10.736 (Me), 8.845 (tBu)**. Thus an attractive NNS2 reaction saddle cannot be compared to a three-CO resting state without including free CO. These are balanced conversion free energies, not CO-dissociation activation barriers.

The [spin/CO screen](../outputs/execution_jobs/job_cfa199bd6ce54be68d877985cbcba7d0/outputs/spin_CO_alternatives.json) disfavors NNS2 triplets relative to the corresponding singlets by 20.675 (Me) and 18.290 (tBu). Although Me NN2 favors a triplet over its singlet by 7.782, NN2 triplet + CO lies 34.018 (Me) or 35.316 (tBu) above NN3. These alternatives were tested, rather than excluded by fixing an active carbonyl count. Spin-crossing kinetics were not calculated.

Alcohol binding is `A + iPrOH → alcohol-containing complex`; the optimized isopropoxide includes ligand protonation and retains the same total atoms. Association Gibbs energies are:

| Alcohol-containing state | Me NN3 | Me NNS2 | tBu NN3 | tBu NNS2 |
|---|---:|---:|---:|---:|
| Mn-bound isopropoxide/N–H | +2.457 | +1.132 | +2.579 | +6.017 |
| Outer hydrogen-bonded alcohol | +7.057 | +5.962 | +6.957 | +7.073 |

These standard-state values are not bulk populations in neat isopropanol. The tBu NNS2 isopropoxide is substantially less accessible relative to separated amido + alcohol than the Me analogue. Matched NNS3 hydrogen-bonded alcohol references were also optimized. One Me trial instead formed an **alkoxycarbonyl**, with OiPr–C_CO ≈1.409 Å; it was chemically reassigned and excluded from the matched intact-alcohol comparison ([assignment evidence](../outputs/execution_jobs/job_1d8becbfdcf94972ab5686cdb9338a06/outputs/NNS3_rest_audit.json)).

For conversion to a hypothetical 1 M solute standard state, add `Δn × RT ln(RTc°/p°) = Δn × 1.89432845 kcal mol⁻¹`. Association has Δn=−1; CO release has Δn=+1. Same-component differences and the effective balanced reduction comparison have Δn=0. Older exploratory files using 1.889 are superseded by the exact ledger; primary conclusions here use 1 atm throughout.

## Oxidation and reduction: intrinsic versus effective demand

The tested chemistry couples the amido/amine proton relay to Mn hydride transfer. In the reduction direction, an amine–Mn hydride donates H to ketone carbon; the ligand N–H proton subsequently reaches oxygen. The reverse sequence oxidizes isopropanol. Optimized inner-sphere isopropoxide and outer hydrogen-bonded references were compared; a local low reduction barrier from a preformed hydride need not imply easy hydride generation.

The two local, separated-reactant references are

`ΔG‡ox,sep = G(TSox) − G(amido) − G(iPrOH)`

`ΔG‡red,hydride = G(TSred) − G(amine–Mn hydride) − G(acetophenone)`.

The common alcohol-bound reference B instead gives

`ΔG‡ox,eff = G(TSox) − G(B)`

`ΔG‡red,eff = G(TSred) + G(acetone) − G(B) − G(acetophenone)`.

Consequently, `ΔGeff(ox−red) = G(TSox)+G(acetophenone)−G(TSred)−G(acetone)`. Acetone explicitly balances the two donated hydrogen atoms. Subtracting unrelated oxidation and reduction local barriers would not make this comparison.

The [paired calculation](../outputs/execution_jobs/job_cdccea7558524757b92fb1ac16daa6e8/outputs/final_comparison_tables.json) gives NNS2−NN3 effective oxidation differences of **+5.874 (Me), +6.728 (tBu)**. Effective reduction differences are **+5.978/+4.692 for Me S/R** and **+6.580/+5.601 for tBu S/R**. However, from preformed hydride + ketone, Me NNS2 reduction is locally *lower* than NN3 by 0.515 (S) or 1.801 (R); tBu NNS2 is higher by only 1.142 (S) or 0.162 (R). This distinction is why donor-state accessibility and stabilization must accompany a ligand-dependent barrier comparison. Both tBu NN3 hydride conformers were checked; their Gibbs difference is only 0.085, and the direct barriers use the geometry-matched donor ([conformer audit](../outputs/execution_jobs/job_6c36458718974287814b17047485dfc8/outputs/tBuNN_hydride_conformer_comparison.json)).

Referencing the two-CO NNS branch to its intact three-CO NNS3 alcohol complex requires **+CO on the TS side**. This raises Me NNS demands to 28.187 for oxidation and 25.857/25.586 for S/R reduction; tBu gives 31.618 and 29.230/29.261. The [common-rest analysis](../outputs/execution_jobs/job_605deb59a977418487a44826fb56419b/outputs/hybrid_effective_demands.json) and [tBu R extension](../outputs/execution_jobs/job_2c3b14518a9248638d67f0e0b087eea7/outputs/tBuNNS_hybrid_face_comparison.json) retain the complete arithmetic. These are thermodynamic activation requirements from a specified resting state. Uncomputed sulfur-opening/CO-loss or alkoxide-to-outer-sphere barriers can increase the full pathway demand; none is assumed zero.

PBE0 composite values retain the higher oxidation demand: tBu NN3 oxidation is 12.566, versus 9.812/10.903 for S/R reduction ([native-linked comparison](../outputs/execution_jobs/job_a8ed81ace7e44dfba4a08822a6a2968a/outputs/tBuNN_hybrid_effective_barriers.json)). Oxidation exceeds S reduction by 2.960 for Me NN3, 2.874 for Me NNS2, 2.754 for tBu NN3 and 2.979 for tBu NNS2. This supports the half-reaction ordering within the tested model without establishing a unique experimental rate-determining step.

## Pathway evidence and its limits

Reaction-mode and coordination audits establish hydride-transfer saddles with the intended NN3 versus NNS2 inventories. The [Me mode audit](../code/audit_transfer_ts_modes.py), [tBu NN S audit](../outputs/execution_jobs/job_13a2b890a15645c59008429b1759451f/outputs/tBuNN_AP0_TS_audit.json), [tBu NN R audit](../outputs/execution_jobs/job_eebeacab58814e989ff80de44d67d6da/outputs/tBuNN_AP1_TS_audit.json) and [tBu NN oxidation audit](../outputs/execution_jobs/job_e9b44fcf8cda4c1dbd3010a6e4ae8bac/outputs/tBuNN_acetone_TS_audit.json) point to native inputs, geometries, Hessians and outputs. The tBu NN R saddle has one hydride mode at −215.48 cm⁻¹; its completed backward IRC reaches a donor/ketone complex with Mn–H 1.575 Å and C···H 2.007 Å ([endpoint audit](../outputs/execution_jobs/job_de78b539836d4862bb46436a3cdd1a8b/outputs/tBuNN_AP1_backward_endpoint_audit.json)). A single forward IRC displacement was also refined by unconstrained Opt/Freq to a 183-mode minimum with no imaginary frequencies. The state retains a partially shared hydride (Mn–H 1.801 Å, C–H 1.228 Å) and a distant relay proton (N–H 1.088 Å, O–H 1.511 Å), so it is not treated as completed product connectivity ([chemical audit](../outputs/execution_jobs/job_9ef00d6261fa479f8697f53952f00163/outputs/tBuNN_AP1_endpoint_chemical_audit.json)).

Hydride transfer alone does not complete proton delivery. For Me NN R reduction, the separate proton saddle is converged with a single −697.95 cm⁻¹ mode and bidirectional IRC. Its Gibbs energy is **3.525 below** the hydride saddle. The Me NN acetone proton saddle has one −651.10 cm⁻¹ mode and lies **3.788 below** the oxidation hydride saddle in Gibbs energy; the normal mode has N–H extension and O–H contraction ([stationary audit](../outputs/execution_jobs/job_e28fbc4ef69d4c6cac3fd2359a760795/outputs/MeNN_acetone_proton_TS_audit.json), [mode audit](../outputs/execution_jobs/job_fbdb86aaec7e4c498759bbb0f669b3c2/outputs/MeNN_acetone_proton_mode_audit.json)).

The complete nine-point [Me NN acetone proton profile](../outputs/execution_jobs/job_d34879c59b1f418085dfdf24959e423e/outputs/MeNN_acetone_complete_proton_profile.json) has a small rise, not a barrierless assignment. The [Me NNS S profile](../outputs/execution_jobs/job_c67b8f8ab80a4883824588171c401bcc/outputs/MeNNS_AP0_proton_profile.json) is monotonically downhill on the sampled constrained electronic-energy path and reaches a separately validated protonated minimum. The [Me NNS R profile](../outputs/execution_jobs/job_c3ff6e36f69b4e2b89d1c2983aae670b/outputs/MeNNS_AP1_proton_profile.json) remains at least 7.928 below its hydride saddle but has a small local rise. Its relaxed protonated endpoint is now independently optimized and frequency-checked as a zero-imaginary-frequency minimum with C-H 1.104 Å, O-H 0.985 Å, N-H 1.989 Å, Mn-S 2.298 Å and two intact CO ligands. The endpoint is 12.446 kcal mol⁻¹ below the hydride-transfer saddle in Gibbs energy; that difference is an energy ordering, not a proton-transfer barrier ([endpoint audit](../outputs/execution_jobs/job_b069aa74648d4e819a2f55ae70553b7f/outputs/MeNNS_AP1_proton_endpoint_audit.json)). The [tBu NNS S profile](../outputs/execution_jobs/job_b692d3c8f92145c5bc03811e842e7965/outputs/tBuNNS_AP0_proton_profile.json) is downhill over all nine converged points; its final C–H/O–H distances are 1.103/0.980 Å. A constrained electronic scan does not prove a zero Gibbs barrier or establish every solvent-mediated route. The final tBu NNS2 protonated product-side geometry has now been separately optimized and frequency-checked: it is a zero-imaginary-frequency minimum with Mn–S 2.314 Å, two intact CO ligands, C–H 1.103 Å, O–H 0.980 Å and N–H 2.069 Å. Its Gibbs energy is 16.597 kcal mol⁻¹ below the hydride-transfer saddle; this is an energy ordering, not the proton-transfer activation barrier. See the [endpoint audit](../outputs/execution_jobs/job_33935cccc1074f0eae22df6aa039a761/outputs/tBuNNS_protonated_endpoint_audit.json) and retained native input, Hessian and geometry under [retained native input](../outputs/execution_jobs/job_17e9abe3afc0435da4e7075cfb20bdc5/input.inp).

For Me NN3 S-face reduction, the combined nine-point [proton scan](../outputs/execution_jobs/job_12e044042f7b4282b630fc26f21e3a19/outputs/MeNN_AP0_complete_proton_profile.json) retains four converged points from an interrupted first segment and five converged points from its completed serial continuation. Its highest point is 0.082 kcal mol⁻¹ above the first point in constrained electronic energy; the final scan point lies 10.297 kcal mol⁻¹ below the hydride-transfer saddle electronically. The scan is not a Gibbs barrier. A separate product-side Opt/Freq minimum has zero imaginary frequencies and C–H/O–H/N–H distances of 1.103/0.977/2.088 Å; its Gibbs energy is 4.017 kcal mol⁻¹ below the hydride saddle ([audit](../outputs/execution_jobs/job_49e487df93bf4fa0b0a8bfedf21feb78/outputs/MeNN_AP0_profile_endpoint_audit.json)).

For tBu NNS2 isopropanol oxidation, the completed nine-point [acetone-side proton scan](../outputs/execution_jobs/job_2969d0c342034387aba7f5604835594b/outputs/tBuNNS_acetone_proton_profile.json) optimizes every constrained point and decreases monotonically by 11.669 kcal mol⁻¹ in electronic energy from the first to final point. The N–H distance extends from 1.065 to 2.202 Å while O–H contracts from 1.670 to 0.980 Å. This supports the proton-relay assignment after hydride transfer; it is a constrained electronic profile and does not establish a barrierless Gibbs path. The separately optimized tBu NNS2 acetone-side product minimum is now frequency-checked with no imaginary modes; Mn–S is 2.318 Å, C–H/O–H/N–H are 1.103/0.976/2.203 Å, and two CO ligands remain. Its Gibbs energy is 16.597 kcal mol⁻¹ below the hydride saddle, an energy ordering rather than the proton-transfer barrier ([endpoint audit](../outputs/execution_jobs/job_4faf22e00daf45d28af9f3d679fed85e/outputs/tBuNNS_oxidation_endpoint_audit.json)).

Several tBu NN and NNS IRC attempts have now terminated without fully validated product-side connectivity. The tBu NN AP0 and oxidation IRCs did not converge to an endpoint, and the tBu NNS AP1 job likewise did not establish a converged endpoint. The tBu NN R-face forward branch reached only the refined near-transfer minimum described above. These limitations do not affect the assigned local hydride-transfer saddles or the independently optimized protonated minima, but they leave selected cycle legs unconnected; no complete catalytic cycle is claimed.

## Configuration-specific stereochemistry and the macroscopic ensemble

A catalyst configuration is defined here by the retained full geometry and atom map, with the same sign of `det(N3−Mn, Namine−Mn, Hhyd−Mn)` across its face pair. This orientation test is a consistency check, not a standalone universal metal R/S descriptor. JSON atom IDs, chemical ring numbering and zero-based geometry indices are distinct. The construction manifests preserve graph-to-geometry mappings; the transfer manifests additionally identify Mn, hydride H, proton H, ketone C and O. For example, Me NN and transferred tBu NN models use Mn26/N7/Hhyd33/Hprot34/C36, with O37 for acetophenone and O38 for acetone. Native tBu NNS uses Mn35/Hhyd40/Hprot41/C43/O44 for acetophenone. Ring N3 is geometry atom 4 in these ligand orderings. Full model mappings are retained in the [screen manifest](../outputs/screen_manifest.json), [tBu NN mapping](../outputs/execution_jobs/job_da3b05de8a9444dcbd9d9846c18cfcfa/outputs/tbu_nn_mapping.json) and [transfer mapping](../code/transfer_ts_mode_maps.json).

Accurate CIP assignment on the product connectivity embedded in each saddle geometry maps **face seed 0 → S alcohol and face seed 1 → R alcohol**. Here “S/R face” means the resulting alcohol configuration, not an assumed Re/Si label. The corresponding [Me](../outputs/execution_jobs/job_09920471ed854d278465112ea4cbd447/outputs/face_pairs_accurate_CIP.json), [tBu NN](../outputs/execution_jobs/job_22e05e4a523d4f13934b36c0b8f75e33/outputs/tBuNN_face_pair_CIP.json) and [tBu NNS](../outputs/execution_jobs/job_668992953d81489296505faaad95d5e9/outputs/tBuNNS_face_pair_CIP.json) audits retain coordinates, orientation signs and reflected labels.

For the explicitly sampled configurations, ΔΔG‡=G‡S−G‡R is −1.015 (Me NN3), +0.271 (Me NNS2), −1.010 (tBu NN3) and −0.031 (tBu NNS2). PBE0 composite values are −1.101, −0.151, −1.091 and −0.525, respectively. Thus NN3 has a consistent approximately 1 kcal mol⁻¹ S preference for these configurations; Me NNS2's small preference changes sign with method, and tBu NNS2 is nearly degenerate at r2SCAN. Conformer/solvent uncertainties preclude a strong NNS face-selectivity claim.

Reflection interchanges the product S/R labels and reverses ΔΔG‡ while retaining energies in an achiral environment. This is a symmetry inference supported by reflected CIP assignments, not an additional mirror-path quantum calculation. Equal mirror-related catalyst populations consequently give equal total S/R flux even when either individual configuration is selective. No catalyst stereochemical enrichment is supplied, so a nonzero experimental ee cannot be inferred from these fixed-configuration barriers. Unequal populations or additional configurations would require ensemble weighting and interconversion kinetics.

The calculations therefore connect activity to accessible coordination states and hydride generation, and connect stereochemistry to a specified catalyst configuration. They do not determine exact populations, absolute rates, experimental ee, or the unique active structure of the sulfur-free control.
