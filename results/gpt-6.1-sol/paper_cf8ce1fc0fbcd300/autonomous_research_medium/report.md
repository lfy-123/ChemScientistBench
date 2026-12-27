# case_03 — methanol functionalization of siloxy cyclopropene S

**Status: partial; final submission at the instructed research cutoff.** Neutral product stability is established for the sampled full identities. Calculations support all three distinct product-side C–O connectivities and several chemically assigned capture saddles. A definitive three-way kinetic preference from S is unresolved.

At 298.15 K in SMD dichloromethane, the sampled neutral minima order is **P2 < P3 < P1**. Relative to P2, P3 is higher by 1.162 kcal/mol with B3LYP-D3BJ and 1.853 with the independent wB97X-D3 refinement; P1 is higher by 7.883 and 7.078 kcal/mol. If interconversion is accessible, these neutral Gibbs energies support redistribution P1→P2/P3 and P3→P2. They do not establish interconversion rates or equilibrium ratios.

## Identity and conditions

The supplied substituents are retained. Ring labels are A = S atom_id 5 (CHF2 substituent), B = S atom_id 9 (phenyl substituent), and C = S atom_id 16 (H). They are mapped explicitly and do not represent chemical numbering.

| Product | A atom_id | B atom_id | C atom_id | New bond |
|---|---:|---:|---:|---|
| P1 | 10 | 3 | 14 | MeOH O2–B |
| P2 | 3 | 7 | 14 | MeOH O2–A |
| P3 | 11 | 4 | 3 | MeOH O2–C |

Methanol O2/C1 becomes product O2/C1. The leaving group is dimethylphenylsilyl, distinct from the catalytic TMSCl. Undefined stereocenters were represented by arbitrary conformers in an achiral continuum; no enantiomer preference is asserted. Neutral products are singlets at charge 0; ionic models are singlets at charge +1.

The conditions are DCM, MeOH 3.0 equivalents, TMSCl 5 mol%, acidic medium. Acid concentration, proton activity and MeOH molarity are unspecified. The computational comparison uses 298.15 K. Three equivalents do not determine MeOH activity. All capture barriers below are conditional on a preformed cyclopropenium I+; no rate from S or absolute branching fraction is inferred.

## Methods and energy reference

Conformers were generated with RDKit ETKDGv3 (seed 38217, 40 trials) and screened with MMFF; three seeds per neutral product were optimized/frequency-characterized. ORCA 6.1.1 calculations used B3LYP-D3BJ/def2-SVP, RIJCOSX/def2-J, SMD DCM, TightSCF/TightOpt. Electronic refinements used B3LYP-D3BJ/def2-TZVP and wB97X-D3/def2-TZVP.

Thermal terms are native ORCA Grimme qRRHO, 100 cm⁻¹ reference, unscaled frequencies at 298.15 K. The molecular 1 atm gas standard state was changed to 1 M with RT ln(0.082057366×298.15). Composite Gibbs energies are:

`Gcomp(1M) = E(TZVP,SMD) + G(SVP,qRRHO,1 atm) − E(SVP) + RT ln(24.465).`

Each neutral reaction is balanced as:

`S + MeOH → Pi + PhMe2SiOH`

and `ΔG = [G(Pi)+G(PhMe2SiOH)−G(S)−G(MeOH)]×627.509474 kcal/mol`, with G in hartree. The calculated ΔG values for P1/P2/P3 are respectively +4.640/−3.243/−2.082 kcal/mol (B3LYP) and +2.786/−4.292/−2.439 (wB97X-D3). Isomerization uses `ΔG(Pi→Pj)=[G(Pj)−G(Pi)]×627.509474`. Product gaps are not exhaustive partition functions: the lowest characterized conformer among three seeds was used. P1_1 has a −6.12 cm⁻¹ mode and is excluded from the primary comparison.

The two-MeOH model contains I+ plus two explicit methanols in SMD, without counterion. It tests a common proton relay model. One-MeOH and two-MeOH routes differ in molecularity; comparisons across them depend on MeOH activity. Formal MeOH2+ reference cycles do not assign the mixture’s acid speciation. The ionic cluster product is proton-shared and is not automatically an isolated neutral Pi plus MeOH2+ minimum. The neutral-product comparison uses separately optimized neutral molecules.

| Conditional capture pathway | Reference inventory | B3LYP ΔG‡ (kcal/mol) | wB97X-D3 ΔG‡ (kcal/mol) |
|---|---|---:|---:|
| P1, two-MeOH relay | I+ + 2 MeOH | 16.877 | 18.712 |
| P2, one-MeOH capture | I+ + MeOH | 12.683 | 12.827 |
| P3, one-MeOH capture | I+ + MeOH | 11.411 | 12.235 |
| P3, two-MeOH relay | I+ + 2 MeOH | 10.415 | 12.300 |

These are candidate standard Gibbs barriers, with path-validation limits below. The arithmetic is `ΔG‡ = [G(TS) − G(I+) − n G(MeOH)] × 627.509474`; all molecular solutes use 1 M. They are not activation free energies measured from S in the experimental mixture. The table does not constitute a single three-channel competition at a known MeOH activity.

## Formation pathway evidence

The common proposed sequence is proton-assisted loss of PhMe2SiOH from S to form I+, followed by methanol capture at A, B or C and proton transfer. A one-MeOH P2 saddle has one −181.116 cm⁻¹ mode at forming C–O = 1.741 Å. Its relaxed endpoint optimizations give C–O = 2.413 Å (encounter complex) and 1.635 Å (P2H+), both without imaginary frequencies. A P3 bare saddle has one −223.288 cm⁻¹ mode at C–O = 1.800 Å. Both independently optimized endpoints are minima: C–O_C = 1.625 Å for bonded P3H+ and 2.451 Å for the encounter complex. Thus endpoint structures support three distinct capture connectivities across the P2/P3 bare and P1/P3 relay models. However, the long/tight IRC traces did not provide complete continuous paths: P2/P3 traces stopped or errored after partial frames, and the P1 tight IRC was later cancelled at submission closure. Candidate bare barriers from I+ + MeOH are 12.683/12.827 kcal/mol for P2 and 11.411/12.235 for P3 (B3LYP/wB97X-D3).

Two-MeOH P1 and P3 saddle searches each have one imaginary mode (−166.425 and −72.522 cm⁻¹), with C–O distances 2.026 and 2.189 Å. Their candidate conditional barriers from I+ + 2MeOH are P1 = 16.877/18.712 and P3 = 10.415/12.300 kcal/mol (B3LYP/wB97X-D3). Product-side endpoint optimizations give bonded P1 (C–O_B 1.496 Å) and bonded P3 (C–O_C 1.489 Å), both positive-frequency minima with mapped H ownership intact; opposite endpoints are encounter complexes (P1 C–O_B 2.509 Å, P3 C–O_C 2.342 Å). Thus product endpoints support the P1 and P3 bonds, but their IRCs ended incompletely. Both P2 relay TS searches exhausted their cycle limits without transition-state convergence; no P2 relay barrier is reported.

Independent Gaussian 16 Berny optimization/frequency calculations used B3LYP-D3BJ/def2-SVP, SMD DCM, UltraFine integration and Tight SCF/optimization. After disabling the initial curvature test, P1 and P3 **did converge** to stationary points with exactly one imaginary frequency each: −164.432 and −52.241 cm⁻¹. Their C–O distances are 2.033 and 2.228 Å. The modes change C–O and the coupled proton-relay distances, independently corroborating their chemical assignment. The later Link1 HPC IRC calculations failed in corrector integration; that failure does not invalidate the preceding optimization/frequency segments. P2 exhausted 100 optimization cycles without a final frequency calculation. [Segment-aware analysis](../outputs/gaussian_segments.json) retains complete frequency lists, mode bond derivatives and failure tails; [geometries](../outputs/gaussian_geometries/) preserve the frequency structures. One independent P3 mode-displacement endpoint is a positive-frequency encounter minimum (lowest frequency 23.005 cm⁻¹, C–O 2.325 Å; [analysis](../outputs/P3plus_Gaussian_endpoint.json), [native input](../outputs/execution_jobs/job_edcc7be12ea34d049028d8b7c046c7b5/input.com), [native output](../outputs/execution_jobs/job_edcc7be12ea34d049028d8b7c046c7b5/stdout.log)). Its opposite endpoint and the P1 endpoint pair had no collected final results at cutoff. Gaussian RRHO energies are not mixed with the ORCA qRRHO composite energies above.

A nominal two-MeOH P1 incoming optimization instead converged to a bonded P2 cluster (C–O_A = 1.486 Å, all frequencies real), so it is assigned as P2. The common O-protonated S cleavage saddle has one −263.321 cm⁻¹ mode. Its composite barrier from SH is −1.041 kcal/mol at B3LYP and +1.030 at wB97X-D3, a method-sensitive shallow-barrier inconsistency, not a physical negative activation barrier. Full TZVP SH minimum refinement preserves intact S (C–O = 1.576 Å). The product-side cleavage endpoint optimization has a −23.93 cm⁻¹ soft mode and C–O = 2.589 Å, so it is not treated as a minimum. The full-TZVP TS restart was cancelled at submission closure without a validated final saddle.

The calculated candidate formation preferences and neutral-product stability do not uniformly select the same isomer. For the selected one-MeOH bare model, P3 has a lower candidate barrier than alternate P2 by 1.272 kcal/mol (B3LYP) or 0.592 kcal/mol (wB97X-D3). For the two-MeOH relay model, P3 is below P1 by 6.462 or 6.412 kcal/mol. Neutral-product stability instead favors P2 by 1.16–1.85 kcal/mol over P3 and by 7.08–7.88 kcal/mol over P1. Therefore these selected formation models suggest kinetic capture may favor P3 relative to P2/P1, while neutral thermodynamics favors eventual P2 if redistribution is accessible. This is a conditional, not definitive, kinetic/thermodynamic opposition: bare P1 was not assigned a validated saddle, relay P2 is unconverged, the P1/P3 IRCs are incomplete, and relative flux between one- and two-MeOH channels depends on the unspecified MeOH activity. In particular, the 0.59–1.27 kcal/mol bare P3/P2 difference is too small to establish a robust selectivity beyond the sampled conformers and methods. Counterion association and other acid-assisted routes were not validated. Acid activity is also unspecified. Absolute rates, yields and equilibrium ratios are not calculated.

## Evidence files

- [Neutral product comparison](../outputs/product_comparison.json), [stationary points](../outputs/neutral_stationary.json), [connectivity checks](../outputs/neutral_connectivity.json) and [prepared geometries](../outputs/neutral_prepared/).
- [P2 bare saddle](../outputs/P2_alternate_TS_evidence.json), [endpoint analysis](../outputs/P2_alt_endpoints.json), [candidate bare energies](../outputs/bare_candidate_energies.json), [P3 saddle](../outputs/P3_bare_TS_evidence.json).
- [Relay saddle analysis](../outputs/recovered_stationary.json), [candidate relay energies](../outputs/relay_candidate_energies.json), [P1/P3 IRC analyses](../outputs/P1_relay_IRC.json) and [../outputs/P3_relay_IRC.json](../outputs/P3_relay_IRC.json).
- [Positive-frequency endpoint assignments](../outputs/P1_relay_bonded_endpoint.json), [../outputs/P1_relay_product_endpoint.json](../outputs/P1_relay_product_endpoint.json), [../outputs/P3_relay_bonded_endpoint.json](../outputs/P3_relay_bonded_endpoint.json), [../outputs/P3_relay_endpoint.json](../outputs/P3_relay_endpoint.json), [bare P3 endpoint pair](../outputs/P3_bare_endpoints_final.json), and [endpoint graph/H ownership verification](../outputs/final_endpoint_graphs.json).
- [Partial tight IRC trajectory evidence](../outputs/tight_path_summary.json) and native trajectories under the corresponding `outputs/execution_jobs/` directories.
- [SH cleavage saddle](../outputs/SH_TS_evidence_v2.json), [composite energies](../outputs/common_cleavage_energies.json), [optimized intact endpoint](../outputs/SH_cleavage_endpoints.json).
- Native ORCA inputs, outputs, geometries, Hessians and managed analyses are under `outputs/execution_jobs/<job_id>/`; submission receipts and refined IRC inputs are in `outputs/*submissions.json` and prepared directories.

At the final saved-job reconciliation (2026-12-18 06:58:52 UTC), seven previously submitted jobs remained running: ORCA SH/TZVP saddle repair and P1 tight IRC; Gaussian P1 ±mode endpoint optimizations, P3 −mode endpoint optimization, P2 Cartesian/exact-Hessian saddle search, and SH/TZVP curvature repair. Their job IDs are recorded in `results.json`; no uncollected outcome is used as evidence. A further bare-P1 deck was prepared by a managed job but **was not submitted for quantum calculation** before the research cutoff. The first Gaussian SH/TZVP search stopped at the initial curvature test (two negative eigenvalues), without a characterized saddle.

Unresolved questions are the complete three-way formation ranking, full path continuity and neutral-product regeneration for every channel, the shallow common cleavage barrier, counterion/acid speciation effects, and interconversion kinetics. Product energy differences support redistribution directions only if exchange is accessible. The seven inaccessible historical result indexes were excluded from evidence; interruption recovery did not trigger replacement calculations. No source paper, private reference or external literature was consulted; only supplied inputs, software documentation and managed computations were used.

**Execution closure, 2026-12-18 07:16 UTC:** saved submissions and jobs were reconciled again. The six unfinished jobs were explicitly cancelled under the research-cutoff instruction; the managed wait confirmed all seven monitored jobs terminal with no remaining job IDs. P1 minus-mode endpoint job `job_3260e26da42c40a5b1d81f9485b536aa` had completed normally before cancellation, but its final frequency/connectivity assignment was not assessed and contributes no additional chemical conclusion. The P3 minus-mode cancellation record also contains normal-termination observations; its final vibrational assignment was not assessed. These process observations are not substituted for stationary-point validation. [Closure receipt](../outputs/tool_responses/a61bd364852d973d47d0d7a022edd06653a4f3da01b21ddb878f7936a0ab04ba.json). No calculations were started after the research cutoff.

