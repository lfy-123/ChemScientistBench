The full Me and tBu ligands support a neutral singlet Mn(I) amido/aminohydride cycle with both nitrogen donors and three carbon-bound CO ligands retained and sulfur pendant. Sulfur opening is easier for tBu, but its intrinsic transfer demands from the open amido or aminohydride references are slightly higher. Stabilization of an accessible coordination state and lowering the subsequent reaction barrier are therefore distinct ligand effects. The computed sulfur-free HL_0 states support a qualified explanation of the supplied slightly better NN-control activity; HL_0 is a separate molecular identity, never a sulfur-pendant Me/tBu model.

The matched r2SCAN-3c/CPCM saddle inventories give **oxidation the greater standard-state activation demand** for the tested paths. Including the separate proton and hydride saddles, oxidation exceeds S-producing reduction by 0.918 kcal/mol for Me and 1.087 kcal/mol for tBu in RRHO Gibbs energy, or 0.378 and 0.626 kcal/mol with a 100 cm−1 entropy floor. These small differences support a conditional ordering for the calculated paths, not a uniquely established ensemble turnover bottleneck. The larger saddle in each half-reaction is the hydride saddle. Both Me/tBu oxidation and S reduction now have validated joined proton/hydride connections.

Identity-preserving gas-phase GFN2 paths favor the **R-producing** saddle over the selected S-producing saddle by 2.467 kcal/mol for Me and 2.786 kcal/mol for tBu for explicitly defined positive-core catalyst conformations. Reflection reverses the preference without changing energy. Equal mirror populations cancel macroscopic ee. These selected-conformation electronic preferences do not determine experimental ee, solution conformer populations or catalyst enrichment. DFT R refinements reached conformational saddles and are excluded as reduction barriers. The submission status is partial because the solution R-face path and competing alkoxide kinetics remain unresolved.

**Identity, coordination and hydrogen accounting.** Full ligand graphs are retained: HL_Me = `Cn1ccnc1CNCCSC`, HL_tBu = `Cn1ccnc1CNCCSC(C)(C)C`, and sulfur-free HL_0 = `Cn1ccnc1CNCC`. Chemical imidazole N3 maps to ligand atom_id 5; chemical C2 to atom_id 6; its methylene to 7; amine/amido N to 8; sulfur to 11. Chemical numbering and JSON atom_id are separate systems. In the native Mn-first XYZ structures Mn has zero index 0 and these ligand heavy-atom zero indices equal atom_id. XYZ atom numbering is one higher. Hydrogen/substrate mappings vary with model and are explicitly declared in the manifests.

The supplied sulfur precursors are Mn(I), charge +1 NNS/three-CO cations with external Br−. HL_0 starts as neutral NN/inner-sphere-Br/three-CO Mn(I). No absolute configuration or enrichment is supplied. Proposed active forms are independently tested rather than equated with these starting structures. Formal activation inventory is precursor + KOtBu → neutral amido A + tBuOH + KBr, releasing external or coordinated bromide as appropriate. This accounts for one amido-generation equivalent; the supplied precursor:base ratio is 1:4. Activation energies and actual active-state populations were not calculated.

A_R = [MnI(L_R−)(CO)3], charge 0, singlet, is tested as closed κ3-NNS and open κ2-NN/S-pendant amido. H_R = [MnI(H−)(HL_R)(CO)3], charge 0, singlet, is κ2-NN/S-pendant aminohydride. H has two additional hydrogens relative to A: ligand NH and MnH. Formal Mn(I) remains unchanged. The balanced half-reactions are:

- A_R + (CH3)2CHOH → H_R + (CH3)2CO.
- H_R + PhCOCH3 → A_R + PhCH(OH)CH3.

The alcohol OH hydrogen becomes ligand NH; its carbinol hydrogen becomes MnH. Reduction transfers NH hydrogen to ketone oxygen and MnH hydrogen to carbonyl carbon. All atoms and net charge balance. Their sum is acetophenone + isopropanol → 1-phenylethanol + acetone. The full sulfur arm remains in every Me/tBu active model even when unbound.

Independent alternatives include NNS/two-CO states plus free CO, triplet amido states, imine–hydride tautomers and amino/isopropoxide states. No ligand truncation is used. Potassium, bromide, excess base and explicit solvent molecules are omitted from the active-state models; their equilibria are not inferred from the calculations.

**Execution and conventions.** The dependency order was full-ligand/electronic-state screening; independent closed/open, hydride, control and alternative-state refinement; paired oxidation/reduction path searches; vibration, hydrogen-identity and both-endpoint validation; then balanced energy and stereochemical analysis. Independent work ran concurrently within the evaluator's 48-core/204800-MiB/GPU0 envelope. Pilot outputs were reused. Saved submissions were reconciled after interruption; none was resubmitted merely to recover a response.

All scientific construction and code analysis ran as managed jobs in the single selected `quantum` runtime, with declared JobContext inputs/outputs. Packages were NumPy 2.4.6, SciPy 1.17.1, ASE 3.29.0, TBLite 0.4.0 and RDKit 2025.9.5. Native calculations used ORCA 6.1.1. No unmanaged scientific interpreter or foreign site-packages were used.

GFN2-xTB screening uses neutral singlets in the gas phase and electronic energies. Released NEB/dimer or eigenvector-following paths were checked by finite-difference Hessians (central force differences, 0.004 Å, translations/rotations projected), reaction-mode derivatives, both downhill endpoints, hydrogen-parent preservation and product CIP. Invalid paths were excluded.

DFT uses r2SCAN-3c with its composite basis, dispersion and gCP, TightSCF, explicit charge/multiplicity and CPCM ε=19.92/refractive index 1.377 as an isopropanol approximation. Final minima use TightOpt; saddles use OptTS, computed/recomputed Hessians and explicit iteration/trust settings. Temperature is 298.15 K, frequency scale 1.0, standard state 1 atm ideal-gas RRHO on solvent electronic energies. Gfloor changes only vibrational entropy by replacing positive frequencies below 100 cm−1; ZPE and enthalpy are retained. This is a sensitivity calculation, not a full solution entropy model. Equal-component balanced expressions cancel a uniform 1-atm→1-M shift; association and CO loss do not. No calculation at 80 °C is used; the supplied 80 °C observation is context.

ORCA stages the seed as `geometry.xyz` and writes optimized coordinates to `input.xyz`. All final geometry assignments use `input.xyz`. Native inputs, full logs, geometries and Hessians are retained under `outputs/execution_jobs/<job_id>/`; results.json and audit manifests provide exact paths. Normal termination and one imaginary mode alone were never accepted as proof of reaction connectivity.

**Stabilization and accessibility.** The stable states below have converged optimizations and zero imaginary frequencies. Values are kcal/mol. Me/tBu comparisons are balanced within each ligand; their unequal absolute energies are never directly subtracted.

| Balanced expression | ΔE | ΔH | ΔG RRHO | ΔG floor100 |
|---|---:|---:|---:|---:|
| Me open A − intact closed A | 1.84 | 2.12 | 0.13 | 2.50 |
| tBu open A − intact closed A | 0.12 | 0.38 | −1.45 | 0.58 |
| Me imine–H − open amido A | 5.24 | 3.13 | 3.73 | 2.62 |
| Me triplet − open singlet A | 27.64 | 26.41 | 24.98 | 24.79 |
| tBu triplet − open singlet A | 27.63 | 26.43 | 24.82 | 25.12 |
| Me A(2CO) + CO − closed A(3CO) | 23.65 | 22.16 | 10.53 | 10.69 |
| tBu A(2CO) + CO − closed A(3CO) | 22.37 | 20.81 | 8.87 | 8.99 |
| Me H(2CO) + CO − H(3CO) | 22.01 | 20.39 | 10.90 | 9.40 |
| tBu H(2CO) + CO − H(3CO) | 23.44 | 21.80 | 11.94 | 10.37 |
| Me oxidation, NN/3CO | 5.16 | 3.53 | 3.24 | 2.20 |
| tBu oxidation, NN/3CO | 4.70 | 3.07 | 2.90 | 2.22 |
| Me reduction, NN/3CO | −3.19 | −1.84 | −2.13 | −1.16 |
| tBu reduction, NN/3CO | −2.74 | −1.37 | −1.79 | −1.18 |
| HL_0 oxidation | 2.93 | 1.25 | 0.80 | 0.30 |
| HL_0 reduction | −0.96 | 0.45 | 0.30 | 0.74 |
| Net transfer hydrogenation | 1.96 | 1.69 | 1.11 | 1.04 |

Opening shortens the amido Mn–N bond and allows an NN/three-CO geometry without removing a CO. Closed Me Mn–S=2.368 Å and C7–N8=1.465 Å confirm intact NNS amido identity. Sulfur lies about 5.3 Å from Mn in the reaction models. The smaller tBu opening cost survives the entropy-floor sensitivity, but exact open/closed populations do not: raw RRHO even changes the preferred tBu form. The ~25 kcal/mol triplet penalty disfavors the tested triplets; spin-crossing mechanisms were not determined. CO loss adds ~9–12 kcal/mol standard-state Gibbs demand and is less favorable thermodynamically than sulfur opening; it is not kinetically excluded.

The tBu−Me oxidation thermodynamic double difference is −0.343 kcal/mol RRHO but +0.018 kcal/mol with floor100, so thermodynamics alone do not rank activity. The tBu group also stabilizes the amino/isopropoxide relative to A+iPrOH: association ΔG/floor is +2.00/+2.01 versus Me +5.14/+4.60. H+acetone−alkoxide is +0.90/+0.21 for tBu versus −1.90/−2.40 for Me. This can favor substrate capture while deepening a resting well; it is not evidence of a lower β-H barrier. Independent β-H searches reached incorrect connections, so their 107.20/60.66 kcal/mol search energies are excluded. Several initial amido searches formed imine–hydride tautomers; these were identified by changed C7/N8 and hydrogen connectivity and excluded from intact-amido comparisons. Two-CO NNS oxidation ΔG is +3.74/+4.53 for Me/tBu, with reduction −2.64/−3.42; these exclude the separate CO-loss cost.

[Stable-state audit](../outputs/execution_jobs/job_5a1731d7255d4b1995295702533736bb/outputs/stable_native_summary.json), [matched thermodynamics](../outputs/execution_jobs/job_9e20248562524262ad8578b2aef8a495/outputs/stable_comparisons.json), [CO-loss comparisons](../outputs/execution_jobs/job_5f8f77145e814e3483ee7f11ccef1841/outputs/final_COloss_comparisons.json), [alkoxide comparisons](../outputs/execution_jobs/job_686e33fe23d74b74aeea1d0d4f1c7dc8/outputs/alkoxide_comparisons.json).

For Q=E/H/G/Gfloor the managed analysis uses ΔQox=Q(H)+Q(acetone)−Q(A)−Q(iPrOH), and ΔQred=Q(A)+Q(alcohol)−Q(H)−Q(ketone). A and H cancel in the sum. The net Gibbs arithmetic in Eh is:

−385.88456837−193.06265451+384.71234829+194.23663850 = 0.00176391 Eh ×627.509474 = +1.10687 kcal/mol.

These are standard-state values. Donor solvent excess and actual product/substrate activities change the reaction free energy; the value is not a conversion prediction.

**Reaction connectivity and activation demand.** GFN2 gives complete two-H relay paths at the screening level. Local electronic demands relative to their own associated minima are Me oxidation 12.776, S reduction 16.860 and R reduction 14.819 kcal/mol; tBu values are 15.091, 16.444 and 14.690. Those different minima cannot be used directly to identify the greater effective cycle demand. On the balanced inventory TSox+acetophenone−TSred−acetone, oxidation is higher by Me/tBu 1.921/1.766 for S and 4.388/4.552 for R. For example, the Me R comparison is [−1968.77563014−687.00381580+2287.68608083+368.28365563]eV×23.0605478306=+4.38820 kcal/mol. [Balanced GFN2 inventory](../outputs/execution_jobs/job_7c3a9fe0c3bf40d6ba1d8c8444a14560/outputs/GFN2_balanced_cycle_comparisons.json).

DFT refines the relay into two steps through a hydrogen-bridged intermediate. Oxidation proceeds A+iPrOH → proton saddle → bridge → hydride saddle → H+acetone; reduction reverses the corresponding sequence for acetophenone, H+ketone → hydride saddle → bridge → proton saddle → A+alcohol. The substrate oxygen stays outside the first coordination sphere in these models; Mn–O is around 3.4–4.1 Å along the checked connections. This is distinct from the separately tested bound isopropoxide alternative.

| DFT path | Proton saddle imaginary cm−1 | Hydride saddle imaginary cm−1 |
|---|---:|---:|
| Me oxidation | −600.04 | −208.24 |
| tBu oxidation | −618.52 | −210.15 |
| Me S reduction | −686.02 | −224.06 |
| tBu S reduction | −690.15 | −223.61 |

Proton modes principally interchange NH/OH while the hydride remains bridged. Hydride modes principally interchange CH/MnH; Me/tBu S normalized d(CH)/ds=−1.146/−1.147 and d(MnH)/ds=+0.377/+0.378. Mode signs are arbitrary. All accepted saddles retain every original nonrelay hydrogen parent and intact imidazole/side-chain connectivity. The bridge has NH≈1.09, MnH≈1.80, CH≈1.23, OH≈1.50 and CO≈1.32 Å. It is neither separated aminohydride+ketone nor amido+alcohol.

Each local connection uses ±0.25 Å displacement along its normalized imaginary mode followed by unconstrained optimization and frequency analysis. The independently optimized proton/hydride bridge structures agree at all-atom RMSD 0.00249 Å for Me oxidation, 0.00098 Å for tBu oxidation and 0.01702 Å for Me S reduction, with electronic differences ≤0.00011 kcal/mol. Both sides of these hydride saddles are converged minima with zero imaginary frequencies and unchanged nonrelay hydrogen attachments. Their hydride-side endpoints have NH≈1.02, MnH≈1.59–1.60, CH≈2.77–2.92 and CO≈1.23 Å; their alcohol-side proton endpoints have intact CH/OH and broken NH/MnH. This validates joined local pathways; a complete IRC trajectory was not calculated.

The tBu S plus endpoint optimized but its first analytic frequency calculation segfaulted in SCF response. A fresh same-level frequency job on the saved optimized geometry terminated normally and gave zero imaginary frequencies. The original optimization and separate frequency output are retained and distinguished. The opposite endpoint also converged with zero imaginary frequencies and intact hydrogen identity, assigning aminohydride+acetophenone (NH1.020, MnH1.592, CH2.783, CO1.230 Å). The bridge matches its independently optimized proton-side structure within0.00102 Å all-atom RMSD and0.000664 kcal/mol electronically. Thus all four tested half-reactions have joined two-step connectivity. Constrained scan maxima were used only to seed unconstrained TS refinement, never as barriers. [Final tBu reduction endpoints](../outputs/execution_jobs/job_a3334b86893641699b7bba80979c5dfc/outputs/tBu_S_hydride_both_final_endpoint_audit.json), [joined tBu reduction path](../outputs/execution_jobs/job_6a50744e9c5045b3bc56b315888e6c38/outputs/tBu_S_complete_hydride_connections.json).

[Me oxidation hydride saddle](../outputs/execution_jobs/job_2f34764fb677414cbf51673e768c726e/outputs/Me_ox_hydride_TS_audit.json), [Me oxidation joined path](../outputs/execution_jobs/job_ad97d28a741e4ab98b506ca48c56a41f/outputs/Me_ox_complete_hydride_connections.json), [tBu oxidation joined path](../outputs/execution_jobs/job_e6b1eabda47245da86d02607a331bc28/outputs/tBu_ox_complete_hydride_connections.json), [Me S joined path](../outputs/execution_jobs/job_492baedf148049a785d25ca12ed0f45e/outputs/Me_S_complete_hydride_connections.json), [tBu S saddle](../outputs/execution_jobs/job_c9d8844fa6a44258a7863855814a2f70/outputs/tBu_S_hydride_TS_audit.json), [tBu S repaired frequency audit](../outputs/execution_jobs/job_e9efbb45593344dabb47f91ba5d966eb/outputs/tBu_S_repaired_hydride_plus_audit.json).

The following matched demands include both proton and hydride saddles. All are kcal/mol. Each ligand's common reference is Aclosed+iPrOH+acetophenone; oxidation saddles include spectator ketone and reduction saddles spectator acetone, so atom and charge inventories are identical. The open/H reference rows are useful intrinsic comparisons but use different reactant states.

| Reference and demand | Me RRHO G | tBu RRHO G | Me Gfloor100 | tBu Gfloor100 |
|---|---:|---:|---:|---:|
| Oxidation maximum − Aopen − iPrOH | 13.098 | 13.863 | 12.959 | 14.524 |
| S reduction maximum − H − ketone | 8.939 | 9.878 | 10.383 | 11.682 |
| Balanced oxidation maximum − reduction maximum | 0.918 | 1.087 | 0.378 | 0.626 |
| Oxidation maximum from closed A + IPA + ketone | 13.232 | 12.417 | 15.464 | 15.109 |
| Reduction maximum from closed A + IPA + ketone | 12.315 | 11.331 | 15.086 | 14.483 |

For each energy type the analysis takes the higher of the proton/hydride saddles in each half. The resulting common comparison is Qox,max+Qketone−Qred,max−Qacetone. The larger saddle is the hydride saddle for every E/H/G/Gfloor comparison. Oxidation−reduction differences are Me 1.262/1.666/0.918/0.378 and tBu 1.496/1.873/1.087/0.626 kcal/mol (E/H/G/Gfloor). The shared-reference Gibbs ordering therefore survives the entropy-floor test, unlike the earlier proton-only comparison, whose ordering reversed. The incomplete proton-only values are not used as full barriers.

Sulfur opening favors tBu relative to its closed state, but tBu−Me intrinsic open-state oxidation demand is +0.765/+1.564 kcal/mol (G/floor), and hydride-state S reduction demand +0.939/+1.299. When referenced to closed A, tBu's opening advantage offsets those increases. The computed differences are small and cannot establish an experimental Me/tBu ordering, which is not supplied. Negative E/H demands from separated reactants arise from association stabilization; they are not negative local kinetic barriers. These standard-state saddle inventories are not a full ensemble energetic-span or turnover-frequency calculation. [Complete matched saddle energies, references and arithmetic](../outputs/execution_jobs/job_34e4b6145eef43358ebd98fff625f73c/outputs/matched_complete_DFT_saddle_inventories.json).

**Explicit stereochemistry.** The accepted GFN2 positive-core configurations have trans pairs N3/COa, N8/COb and H/COc and positive det[N3−Mn,N8−Mn,H−Mn]. S-path determinant volumes are Me7.727/tBu7.779 Å3; R-path values are 7.832/7.850 Å3, with trans angles about 170–171°,166°,179°. Explicit saddle geometries define the remaining ligand conformation. Sulfur-arm determinants are negative; this explains historical Cminus filenames without changing the defined positive hydride core. CO-carbon zero indices are 25/27/29 for Me and 37/39/41 for tBu; hydride indices31/43.

Viewed from incoming hydride, carbonyl priorities O>phenyl>methyl define Re/Si. Me carbonyl C/O/phenyl/methyl/hydride zero indices are33/34/35/32/31; tBu45/46/47/44/43. S-producing paths attack Re, R-producing paths Si. Product CIP is assigned separately from face labels.

Replacement R saddles have projected imaginary frequencies −404.67/−394.08 cm−1 and maximum force residuals0.01976/0.01977 eV Å−1. Both endpoint pairs are minima with zero projected imaginary modes and unchanged nonrelay hydrogen parents; alcohol CIP is R. Continued R alcohol endpoints reach fmax0.00133/0.00191 eV Å−1. Me S/oxidation screening saddles have imaginary modes−450.01/−522.52 and residuals0.01412/0.01497; tBu S/oxidation−558.75/−645.88 and0.02344/0.02450, with endpoint soft-mode cleanup. These checks support the stated electronic S/R differences for the defined configurations.

Full-coordinate mirrors reverse the determinant, Re/Si and S/R while their energies agree within2×10−7 kcal/mol. An equal mirror ensemble therefore gives zero net ee even though each member discriminates faces. An enriched catalyst configuration could give a preference, but no enrichment, interconversion kinetics or population weights are supplied. We do not convert the selected electronic differences to experimental ee.

Earlier R searches exchanged ligand/substrate C–H attachments and their +21.93/+12.42 kcal/mol differences are withdrawn. Their DFT descendants were excluded. Later identity-preserving R DFT refinements converged to conformational saddles−72.49/−76.07 cm−1 with negligible transfer-mode derivatives, also excluded as reduction barriers. Thus DFT S/R selectivity remains unresolved; the GFN2 comparison is the accepted configuration-specific evidence. [Intact R audit](../outputs/execution_jobs/job_36adf6430a0242b1841f5d6512cae354/outputs/intact_R_path_audit.json), [R endpoint cleanup](../outputs/execution_jobs/job_9d9b8947013e4477863c2a02a1c53eb6/outputs/intact_R_relaxed_endpoints.json), [face audit](../outputs/execution_jobs/job_554da8f14b4c448283622da520825e2d/outputs/facial_identity_and_reference_audit.json), [withdrawn identity-changing paths](../outputs/execution_jobs/job_441510ee56b34816b2b7ed260df74c0c/outputs/R_hydrogen_identity_audit.json), [excluded R DFT conformational saddles](../outputs/execution_jobs/job_cd3256600f0041108b55df24425e0ccf/outputs/completed_R_DFT_TS_audit.json).

**Activity interpretation and limits.** The supplied mild-condition activity of both NNS precursors and the distinct NN control is consistent with an NN reactive coordination sphere. Sulfur can stabilize a closed precursor/resting form yet detach to expose a metal–ligand relay; its retained arm influences opening, association and transfer geometry. HL_0 requires no sulfur-opening event and its tested hydride regeneration is less uphill (ΔG0.805 versus3.241/2.898 kcal/mol for Me/tBu; floor0.301 versus2.198/2.216). This supports a plausible explanation of its slightly better supplied performance, but no HL_0 reaction barrier or rate is claimed. More favorable hydride regeneration thermodynamics do not alone prove faster turnover.

Actual active populations, activation chemistry, explicit base/ions/solvent, broad conformer coverage and ensemble kinetics remain unresolved. The competing bound alkoxide route remains unresolved. The small oxidation-versus-reduction difference and the selected S-path DFT scope limit any unique rate-determining assignment. Exact rates, bulk ee and an experimental Me/tBu activity ranking are not inferred.

The full structured evidence is [results.json](results.json). Native inputs/outputs and final geometries are referenced there and in the linked audits; all remain under `outputs/execution_jobs/`. [Model scope](model_scope.md), [dependency plan](resumed_plan.md) and [continuation record](recovery_20261029_1628.md) document model choices, reused pilots, rejected calculations and interruption recovery.
