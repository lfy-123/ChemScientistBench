# Mechanistic investigation of Ir(III)-catalyzed diaza[6]helicene annulation

## Executive answer

The supplied product graph is consistent with an Ir-mediated annulation in which cyclometalation is followed by alkyne incorporation through **N2–C and phenanthrene–C bond formation**, subsequent proton removal, and release of the neutral diaza[6]helicene. Graph matching conserves all 27 substrate bonds and maps the new annulation connections. The net formula balance is

\[
\mathrm{C_{21}H_{14}N_2 + C_{14}H_{10} \rightarrow C_{35}H_{22}N_2 + H_2}.
\]

This is an elemental balance only; it does **not** establish free H2 evolution, the proton acceptor, or product release.

Three local saddle pathways survived Hessian and IRC checks:

| Model and validated transformation | Imaginary mode (cm⁻¹) | Local ΔE‡ (kcal mol⁻¹) | Local ΔG‡ at 323.15 K (kcal mol⁻¹) |
|---|---:|---:|---:|
| Ligand-free N2–alkyne insertion | −435.72 | 53.8440 | **49.3773** |
| O-bound positive-ligand C12–Ca-bonded minimum → Ir–H/Ir–C11-cleavage direction | −439.29 | 34.0679 | **30.0181** |
| O-bound positive-ligand C11–Ca-bonded minimum → intended C11–Cb closure | −48.74 | 27.7402 | **24.9781** |

The second row is **not N insertion and not complete annulation**. The third is a local ring-closure event between two regioisomeric metal-associated minima, not neutral product release; its small imaginary mode makes the assignment and barrier more model-sensitive. The three calculations differ in transformation, charge, and proton inventory; their values cannot be subtracted to claim a ligand acceleration. The ligand-free N-insertion saddle is the most difficult **connectivity-validated local product-forming transformation tested**, but the investigation does not establish an overall rate-determining step or a helicity-setting stage.

The specified ligand remains genuinely O-bound and retains the required positive axial sign along the accepted ligand pathway. That validates the model, not a stereochemical explanation. No competing M/P saddle pair or complete helical product-release pathway was obtained, so the observed **M configuration and 91% ee remain unexplained quantitatively**. The supplied **82% yield and 91% ee are experimental endpoint observations**, not kinetic evidence.

## 1. Identity, charge, and connectivity

### Exact fragments

All models use the supplied **1-tert-butyl-2,3,4,5-tetramethylcyclopentadienyl** ligand, C13H21(−1), rather than Cp*. Ir(III) contributes +3.

- The 96-atom ligand-free model is a neutral singlet containing Cp(−1), an N,C-cyclometalated substrate fragment(−1), neutral N2 coordination, and neutral diphenylacetylene. Its proton inventory is unchanged.
- The 154-atom neutral ligand model adds neutral C33H22NOP. It preserves protons but is not the anionic model used for the final ligand-bound barrier.
- The final 153-atom ligand model deletes N1–H and has total charge −1 and singlet multiplicity: Cp(−1) + doubly anionic cyclometalated substrate + neutral alkyne + neutral O-bound ligand + Ir(III). The proton acceptor and counterion are outside this local fragment model.

The atom inventory was checked in [`model_atom_inventory.json`](../outputs/execution_jobs/job_0aed7fba8fcb4c90bed454c4341e663a/outputs/model_atom_inventory.json).

### Product connectivity

Managed graph matching ([results](../outputs/execution_jobs/job_c04c0d3f1fca48c9aee457130ea97bdc/outputs/connectivity_analysis.json)) found a 23-heavy-atom MCS and conserved all 27 substrate bonds. In the selected product mapping:

- PRODUCT-01–PRODUCT-03 corresponds to substrate N2 bonding to an alkyne carbon;
- PRODUCT-11–PRODUCT-07 corresponds to phenanthrene C11 bonding to the other alkyne carbon;
- PRODUCT-03–PRODUCT-08 and PRODUCT-13–PRODUCT-07 retain the alkyne phenyl groups.

The graph supports the atom-economical annulation but does not prescribe the sequence of C–N/C–C formation.

### Ligand enantiomer and coordination

The prescribed signed volume is evaluated exactly as

```text
u = p[L+6]  - p[L+4]
v = p[L+2]  - p[L+4]
w = p[L+10] - p[L+6]
signed_volume = u dot (v cross w)
```

Only positive-sign geometries were accepted. An early path had Ir–O ≈ 9.5–10.8 Å and negative signed volumes and was rejected ([audit](../outputs/execution_jobs/job_80f58a45dedd49479556791270095e6c/stdout.log)). Independently built models replaced it.

For the accepted 153-atom pathway, the zero-based mapping is Ir 34, N2 37, C11 45, C12 46, C11-bound H 63, ligand O 95, and alkyne Ca/Cb 136/137. At the TS, Ir–O = 2.39931 Å and signed volume = +2.08615 Å³. The two IRC minima have signed volumes +2.10914 and +2.09001 Å³ ([geometry audit](../outputs/execution_jobs/job_8b25994df4e648339d65e6009b9b2ec5/outputs/balanced_irc_connectivity.json)).

## 2. Ligand-free N2–alkyne insertion

### Native TS and connectivity evidence

The accepted structure is [`ts_opt.xyz`](../outputs/execution_jobs/job_e3aa417f63204f89b87a7ce52fe01043/outputs/locate_transition_state/pysisyphus/7eed39663c48/ts_opt.xyz). Its analytical Hessian ([job_61a1128a3c8f486694d51eed97012384](../outputs/execution_jobs/job_61a1128a3c8f486694d51eed97012384/stdout.log)) has exactly one significant imaginary mode, −435.72 cm⁻¹.

The [IRC](../outputs/execution_jobs/job_e7352f96a9df46b98d6cb1830bbf5f4b/stdout.log) and relaxed endpoints support the intended bond change:

| Point | N2–Ca (Å) |
|---|---:|
| TS | 1.69559 |
| Inserted relaxed endpoint | 1.47654 |
| Opposite relaxed endpoint | 2.34043 |

The inserted endpoint is a **metal-bound** minimum, not the released neutral diaza[6]helicene. Its optimization is [job_5e61a42b4ada49ce9030e4a098883e35](../outputs/execution_jobs/job_5e61a42b4ada49ce9030e4a098883e35/outputs/optimize_geometry/xtb/c040ce5557dc/xtbopt.xyz), and its Hessian has zero imaginary modes ([job_c18dfde0f27546c1a356e007abb56847](../outputs/execution_jobs/job_c18dfde0f27546c1a356e007abb56847/stdout.log)). The independently optimized reactant also has zero imaginary modes ([job_89d3d328b8a84900b41fcad81fcdb405](../outputs/execution_jobs/job_89d3d328b8a84900b41fcad81fcdb405/stdout.log)).

### Local energies

The consolidated, traceable values are in [`validated_barriers.json`](../outputs/execution_jobs/job_58a841a234d54a4c9a735c3d3d89c724/outputs/validated_barriers.json):

| Quantity | Hartree | kcal mol⁻¹ |
|---|---:|---:|
| ΔE‡ = E(TS) − E(reactant) | 0.085805857848 | 53.8440 |
| ΔG‡ = G(TS) − G(reactant) | 0.078687677951 | **49.3773** |
| ΔG(inserted metal-bound minimum) − G(reactant) | −0.044479175401 | **−27.9111** |

ALPB(CH2Cl2) single points on the same gas-phase geometries give ΔE‡ = 53.2878 kcal mol⁻¹ ([reactant](../outputs/execution_jobs/job_551f8909e2c64791aa494272bbc3aa59/stdout.log), [TS](../outputs/execution_jobs/job_21958fcba22d496683fbf16e94f850e0/stdout.log)). These are electronic corrections, not solvated Hessians or full solution free energies.

## 3. Corrected ligand-bound C12–Ca/Ir–H pathway

### Why the earlier N-insertion label was rejected

A neutral 154-atom candidate initially looked like an N-insertion saddle from filenames and scans. Its native IRC instead reported C137–C46 bond formation in one direction and H64–Ir34 formation plus Ir34–C45 cleavage in the other. N2–Ca remained approximately 2.6 Å. The managed [connectivity audit](../outputs/execution_jobs/job_13f4262b58a54d7cba3c000d813ce3b3/outputs/ligand_saddle_connectivity_audit.json) mapped those indices to alkyne Ca–SUBSTRATE-12 and C11-bound H–Ir. The earlier “N-insertion” labels and associated 34.20/34.55 kcal mol⁻¹ descriptions are therefore superseded.

The final calculation uses a charge-balanced 153-atom anionic model. Its [TS](../outputs/execution_jobs/job_447e9a5c175b4285ac7da7f9a14df1f2/outputs/locate_transition_state/pysisyphus/1f91302b1f25/ts_opt.xyz) has one −439.29 cm⁻¹ mode in the [analytical Hessian](../outputs/execution_jobs/job_669c9de27c05436a9d8aae6052cd6ea3/outputs/calculate_hessian/xtb/2f97b4fdd46b/stdout.log). An earlier nonconverged attempt with multiple imaginary modes was not accepted.

### IRC assignment

The native [IRC log](../outputs/execution_jobs/job_ee978ab82ec14e7cb4dcc66c199c3046/stdout.log) reports:

- **Forward:** C136–C46 bond formation, meaning alkyne Ca–phenanthrene C12;
- **Backward:** Ir34–H63 formation and Ir34–C45 cleavage.

Optimized geometric measures are:

| Quantity (Å) | TS | Forward C12–Ca minimum | Backward Ir–H minimum |
|---|---:|---:|---:|
| C12–Ca | 2.25436 | **1.52271** | 3.63302 |
| N2–Ca | 2.60676 | 2.64945 | 2.68740 |
| Ir–C11 | 2.78764 | 2.85315 | 3.08062 |
| Ir–H(C11) | 2.53436 | 2.78926 | **2.12609** |
| Ir–O | 2.39931 | 2.36901 | 2.24676 |

Both endpoints have zero imaginary modes: [C12–Ca minimum Hessian](../outputs/execution_jobs/job_7c60b5eb02c74d2dbca3a6539e7d8493/outputs/calculate_hessian/xtb/d20b475f9d85/stdout.log) and [Ir–H minimum Hessian](../outputs/execution_jobs/job_7637ac6566384b29ab39bd2cde92ef32/outputs/calculate_hessian/xtb/194bad27e21a/stdout.log).

From the C12–Ca-bonded minimum to the TS, ΔE‡ = 34.0679 and ΔG‡ = 30.0181 kcal mol⁻¹. That direction forms Ir–H and breaks Ir–C11 and C12–Ca. The reverse direction has a different local reference. Neither direction is N insertion or the full annulation. This pathway shows that a ligand-bound C–C-coupled intermediate can undergo metal/hydride rearrangement while retaining the ligand enantiomer; it does not explain M selection.

## 4. Final C–C closure and remaining product-release chemistry

A ligand-free post-insertion C11–Cb scan ([job_4ecbc682332a4af6b0b2a7acdb3a974a](../outputs/execution_jobs/job_4ecbc682332a4af6b0b2a7acdb3a974a/request.json)) reached a ridge near 1.816 Å, but its refined candidate had zero imaginary modes ([Hessian](../outputs/execution_jobs/job_4dcb34d0c42642d7b768ed82b0cf3a79/stdout.log)). It was rejected as a TS. An earlier ligand C-closure endpoint had ten significant imaginary modes and gradient norm 0.2291245 Eh/a0 ([job_d1c39c5a7c3f4b5e84287b5ff5ae1073](../outputs/execution_jobs/job_d1c39c5a7c3f4b5e84287b5ff5ae1073/stdout.log)); it was likewise rejected.

For the final charge-balanced ligand model, an RFO scan failed with an inhomogeneous-force-array exception ([job_32a2f9a03ddd4248a70a3cd9458d06ec](../outputs/execution_jobs/job_32a2f9a03ddd4248a70a3cd9458d06ec/status.json)). Subsequent LBFGS scans located a short-range ridge but were not treated as TS evidence. The first ridge refinement, [job_509737b175a64b43b9e10a420dff326e](../outputs/execution_jobs/job_509737b175a64b43b9e10a420dff326e/status.json), did not converge in 120 cycles. Re-refinement produced the accepted [C11–Cb closure TS](../outputs/execution_jobs/job_389222d5e44d4e5eae8afa548f63e975/outputs/locate_transition_state/pysisyphus/733a50b60630/ts_opt.xyz), with one −48.74 cm⁻¹ mode in the [analytical Hessian](../outputs/execution_jobs/job_339faa7e86824c0bbf1eeee990527530/outputs/calculate_hessian/xtb/0de425837d16/stdout.log).

### Closure IRC and regiochemistry

The native [IRC log](../outputs/execution_jobs/job_1c7bfb6716444542af17470b57afafa5/stdout.log) reports:

- **Forward:** C137–C45 bond formation, the intended alkyne Cb–phenanthrene C11 closure;
- **Backward:** C136–C45 bond formation, the alternative alkyne Ca–C11 closure.

Both tight optimized endpoints have zero imaginary modes ([forward Hessian](../outputs/execution_jobs/job_d5314e68599f4be18bec5b347f0ee878/outputs/calculate_hessian/xtb/ebebde522dba/stdout.log), [backward Hessian](../outputs/execution_jobs/job_94468f9b5c35469f825a71595724eb48/outputs/calculate_hessian/xtb/20f654bc8a23/stdout.log)). The managed [geometry audit](../outputs/execution_jobs/job_e10e60182edc4ef9aaf686283d692d5b/outputs/C11Cb_path_connectivity.json) gives:

| Quantity (Å unless noted) | TS | Forward intended C11–Cb minimum | Backward alternative C11–Ca minimum |
|---|---:|---:|---:|
| C11–Ca | 2.53733 | 2.42464 | **1.56964** |
| C11–Cb | 2.54089 | **1.57417** | 2.45545 |
| C12–Ca | 1.48997 | 1.45747 | 1.55428 |
| Ir–C11 | 3.87577 | 4.20396 | 3.30165 |
| Ir–O | 2.40085 | 2.40080 | 2.41327 |
| Signed volume (Å³) | +2.09765 | +1.97000 | +2.08766 |

Only the forward C11–Cb product matches the supplied annulation connectivity. Both closed structures remain metal-associated/local fragment models, not released neutral product. An independently relaxed [C11–Cb minimum](../outputs/execution_jobs/job_17888f36f2094097b507af369187ff0f/outputs/optimize_geometry/xtb/dda3cf0f26e7/xtbopt.xyz) and its [zero-imaginary Hessian](../outputs/execution_jobs/job_82f9322928b1409eb0add077764caa3c/outputs/calculate_hessian/xtb/a304d0074c4a/stdout.log) corroborate the intended closed connectivity; its QH free energy is 0.9312 kcal mol⁻¹ above the tight forward IRC minimum, consistent with nearby conformational/minimum differences rather than a separate reaction assignment.

From the backward C11–Ca-bonded minimum through the saddle to intended C11–Cb formation, ΔE‡ = 27.7402 and ΔG‡ = **24.9781** kcal mol⁻¹. The reverse direction from the C11–Cb minimum to alternative C11–Ca formation has ΔG‡ = 16.3845 kcal mol⁻¹. The intended C11–Cb minimum lies 8.5937 kcal mol⁻¹ above the C11–Ca endpoint. All values, endpoint identities, and differences are consolidated in [`all_validated_barriers.json`](../outputs/execution_jobs/job_b76242afec6c466c8830106912f6b4e1/outputs/all_validated_barriers.json).

The small −48.74 cm⁻¹ mode warrants more numerical/model caution than the two large-imaginary-mode saddles. Moreover, the saddle connects two regiochemical closures, so it does not by itself establish exclusive product regioselectivity. Neutral product release, full proton transfer, and catalyst regeneration remain unresolved.

## 5. Ligand effect, hardest tested step, and helicity

### What is supported

The ligand can remain O-bound and retain its prescribed positive axial identity during the accepted C12–Ca/Ir–H and C11–Cb closure pathways. The accepted ligand pathways also have lower numerical local barriers than the separately modeled ligand-free N-insertion pathway.

### What is not supported

This numerical ordering is **not a controlled ligand effect**, because the pathways differ in bond changes, composition, charge, and reference minima. There is no matched ligand-bound N-insertion barrier or matched ligand-free counterpart for either ligand-bound pathway. Likewise, the largest validated local value (49.3773 kcal mol⁻¹) cannot be called the overall catalytic rate-determining barrier while ligand-bound N insertion, proton removal, and release are unresolved and the closure saddle has regioisomeric branching.

Free M and P products are enantiomers and are isoenergetic in an achiral environment. Their product stability cannot explain 91% ee. A defensible explanation requires at least matched M- and P-leading diastereomeric saddle pathways, followed by connectivity to the helical product. No such pair was validated. Thus:

- **M formation is accepted as an experimental observation, not a computed result.**
- **No numerical ee prediction is made.**
- **No stage is assigned as helicity-determining.**

## 6. Thermochemistry and uncertainty

GoodVibes 4.3.0 calculations use 323.15 K, 1 mol L⁻¹ solution standard state, Grimme quasi-harmonic entropy and Head–Gordon quasi-harmonic enthalpy with 100 cm⁻¹ cutoffs, frequency and ZPE scale factors 1.0, no symmetry correction, retained imaginary frequencies, and global free-rotor inertia.

GFN2-xTB is semiempirical. Conformer coverage is incomplete, and no DFT-level validation or full solvated Hessian calculation was completed. ALPB values are single-point electronic corrections on gas-phase geometries. Explicit AgOTf, water, counterions, nitrile binding, proton acceptors, ligand exchange, and catalyst regeneration are not comprehensively modeled. These limitations are especially important for selectivity, where small energy differences matter.

Every reported barrier is a local difference \(G(\mathrm{TS})-G(\mathrm{matched\ local\ minimum})\). Absolute free energies of the ligand-bound and ligand-free models are never subtracted.

## Evidence index

A fuller scientific ledger is in [`research/evidence_summary.md`](../research/evidence_summary.md), and accepted/rejected job roles are listed in [`research/job_index.csv`](../research/job_index.csv). The machine-readable conclusions and quantities are in [`report/results.json`](results.json). Native structures, Hessian logs, IRC logs, endpoint optimizations, and failed calculations remain under [`outputs/execution_jobs/`](../outputs/execution_jobs/).
