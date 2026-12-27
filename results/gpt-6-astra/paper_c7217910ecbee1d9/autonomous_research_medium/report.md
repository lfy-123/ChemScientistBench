# Electron acceptance in gas-phase PAl12[B(C6F5)3]n

This is a bounded, model-dependent investigation, not a determination of all global ground states. The native calculations support the selected-state affinities below; missing or unstable endpoints remain unresolved. No missing family member is replaced by extrapolation.

## Selected own-ZPE affinities

AEA = [(E + ZPE)neutral − (E + ZPE)anion] × 27.211386245988 eV/Eh. The free electron is zero; each endpoint uses its own relaxed geometry and unscaled harmonic ZPE. Positive values mean energetically favorable attachment in the stated domain. Finite-temperature Gibbs energies and orbital eigenvalues are not used as affinities.

| n | Multiplicity N / A | E(N), Eh | ZPE(N), Eh | E(A), Eh | ZPE(A), Eh | AEA, eV |
|---|---|---|---|---|---|---|
| 0 | 2 / 1 | -3250.474800031877 | 0.017480289 | -3250.558239018898 | 0.017234338 | 2.27718 |
| 1 | 2 / 1 | -5458.726965615338 | 0.170533058 | -5458.843569487862 | 0.169621540 | 3.19776 |

**n=2: no complete own-ZPE affinity is established.**
The completed oblique n=2 singlet-anion candidate has E = -7667.094532870965 Eh and positive-real-mode ZPE = 0.322670709412 Eh (243 modes). Its smallest mode is -1.3 cm^-1, so it is a near-minimum candidate rather than an unequivocal strict minimum. The n=2 neutral own-ZPE endpoint and spin ordering remain incomplete; no AEA(2) or second-ligand increment is calculated.

**Effect of ligand 1:** +0.92057 eV in selected structural/spin domain. No calibrated functional/basis uncertainty. Distinct isomer basins and incomplete high-spin searches limit a ground-state-family interpretation.

**Effect of ligand 2:** Unresolved: missing validated endpoint or ZPE. No extrapolation from another composition.

## Structural and state domain

Initial bare-core searches used three unconstrained starts: a perturbed P-centred icosahedron, a cuboctahedral construction, and a P/Al-swapped surface-P construction. Neutral doublets/quartets and anion singlets/triplets were optimized. The surface-P doublet/singlet basin is lower than the P-centred pair at r2SCAN-3c. These are connected clusters; long P-to-opposite-Al distances alone do not establish dissociation.

For n=1, vertex, rotated-vertex, edge and face starts were relaxed for neutral doublets and anion singlets. A quartet neutral was also optimized; triplet-anion attempts encountered SCF nonconvergence. n=2 used opposite, oblique and adjacent full-ligand arrangements, initially doublet/singlet. Additional high-spin attempts and failures are retained in the state/execution records. Surface-P ligation starts were constructed but not relaxed; they do not establish an energetic exclusion. The search is not exhaustive. A comparison using the lower bare surface-P basin and P-centred ligated basins includes core-isomer selection as well as ligand attachment.

Face-start n=1 endpoints break supplied C–F bonds: one in the neutral and four in the anion. Their lower electronic energies cannot silently replace intact-ligand endpoints. They have no complete matched, vibrationally validated reconstruction affinity here. Adjacent n=2 runs also reconstruct and fail geometry/SCF criteria. The intact-ligand comparison is consequently a local-minimum domain, not a claim that intact ligands are globally preferred.

The n=1 singlet anion has a −1.92 cm⁻¹ mode in the numerical Hessian. Its positive-mode ZPE is reported with that qualification, not as proof of a strict minimum. Its maximum possible direct harmonic contribution at that magnitude is about 0.00012 eV, but the existence and depth of a lower conformer are not bounded by that number. Bare-core Hessians contain 39 modes (six projected zero modes); n=1 contains 141. Full frequency arrays and convergence flags are in the audit.

## Redistribution on neutral-fragment binding versus electron addition

The table gives net charges in units of e in order core / ligand A / ligand B. A separated neutral core and each separated neutral ligand have zero net fragment charge by definition; nonzero fragment charges in the neutral bound complex measure redistribution induced by binding under the stated partition. Negative ligand charge denotes electron transfer toward the borane/aryl fragment. This is different from subtracting the neutral complex populations from those of its anion, which describes electron attachment together with relaxation.

| State | Partition | Net fragment charges, e |
|---|---|---|
| 0 N, M=2 | MULLIKEN | -0.00000 |
| 0 N, M=2 | LOEWDIN | +0.00000 |
| 0 A, M=1 | MULLIKEN | -1.00000 |
| 0 A, M=1 | LOEWDIN | -1.00000 |
| 1 N, M=2 | MULLIKEN | +0.75771 / -0.75771 |
| 1 N, M=2 | LOEWDIN | +0.79859 / -0.79859 |
| 1 A, M=1 | MULLIKEN | -0.16964 / -0.83036 |
| 1 A, M=1 | LOEWDIN | +0.25554 / -1.25554 |

n=1, MULLIKEN: attachment Δq(core / ligands) = -0.92735 / -0.07265 e.

n=1, LOEWDIN: attachment Δq(core / ligands) = -0.54304 / -0.45695 e.

These population partitions are basis-dependent. Agreement in direction is more useful than treating either as a unique transferred-electron count. Binding can withdraw electron density from the core while the subsequent added electron occupies a mixed core/ligand state; these processes need not have the same partition. The ligand-count trend must be read separately for neutral binding and attachment. This is not an energy-decomposition proof of a single causal mechanism.

## Electronic levels and bonding

| State | Spin block | Highest occupied level, eV | Lowest unoccupied level, eV |
|---|---|---|---|
| 0 N, M=2 | UP | -4.5089 | -3.6531 |
| 0 N, M=2 | DOWN | -5.5327 | -3.5835 |
| 0 A, M=1 | restricted | -1.1134 | -0.2302 |
| 1 N, M=2 | UP | -4.9367 | -3.6053 |
| 1 N, M=2 | DOWN | -5.7136 | -4.2117 |
| 1 A, M=1 | restricted | -2.0677 | -0.8917 |

These are Kohn–Sham eigenvalues from the indicated charge and multiplicity, not electron affinities. For doublets, the two spin channels differ; a beta vacancy corresponding to the singly occupied alpha orbital is not the same as a doubly empty spatial orbital. Level stabilization, neutral-fragment charge withdrawal, and core–borane bonding together provide an electronic explanation for increased acceptance within the tested intact structures. Total-energy affinities additionally include orbital relaxation, spin selection, structural relaxation and ZPE.

| State | Closest core–B maps | Distance, Å | Printed Mayer order |
|---|---|---|---|
| 1 N | 2—14 | 2.3996 | 1.3241 |
| 1 A | 2—14 | 2.2290 | 1.6828 |

Mayer orders are wavefunction/basis-dependent and can contain negative entries in this delocalized cluster. Only printed values above the native threshold are available; absent entries are not zeros. The data demonstrate interaction between the core and ligands, but do not establish a unique localized bonding model.

## Superatomic character and limits

A retained connected metal framework, delocalized atomic spin populations, and core–ligand mixed frontier orbitals are compatible with retained aspects of cluster electronic character. They do not establish a full superatomic shell sequence. In particular, the lower bare-core surface-P basin and the P-centred ligated basins are different structural domains. A complete shell assignment would require an angular-momentum/symmetry-resolved analysis of all relevant occupied orbitals, radial character and occupations, verification of wavefunction stability and state ordering, and a defined separation of core and ligand electrons. Neither formal valence counting nor a HOMO/LUMO shift alone establishes that configuration. No conclusion is extended beyond this PAl12 family.

## Methods, validation and provenance

All quantum calculations used managed ORCA 6.1.1 native jobs. r2SCAN-3c uses the composite mTZVPP basis, D4 dispersion and geometric counterpoise correction. Gas phase, explicit charge/multiplicity, TightSCF/TightOpt screening and VeryTightSCF frequency refinement were used; exact decks are linked in results.json. Numerical Hessians use ORCA's central differences; an analytical Hessian was attempted for the slow n=2 neutral. Zero-point energies are 0 K corrections. Default finite-temperature output from ORCA is not used for AEA. No diffuse-basis convergence, independent functional validation, or systematic SCF stability analysis was completed, so absolute model error and method robustness remain unquantified.

Managed Python programs construct coordinates, audit native outputs, calculate ZPE and energy differences, and aggregate population/bonding evidence. Jobs use 1–20 cores and fit the 48-core/204800-MiB envelope. Several expensive SCF and geometry failures consumed the research budget. Duplicate exploratory core-triplet and n=1-triplet submissions are retained but are not counted as independent corroboration. File hashes and job identifiers make these distinctions auditable.

The final report supersedes erroneous intermediate statements about bare-core dissociation, n=2 quartets, converged n=1 triplets and an incorrectly stated quartet energy gap. Only the audited native data are used below.

## Files and endpoint arithmetic

- n=0 neutral: [job_53070e6354fe47e099314265b33cc2e8](outputs/execution_jobs/job_53070e6354fe47e099314265b33cc2e8/stdout.log); [geometry](outputs/execution_jobs/job_53070e6354fe47e099314265b33cc2e8/input.xyz).
- n=0 anion: [job_b99271636487449cbcb030ecb58074ac](outputs/execution_jobs/job_b99271636487449cbcb030ecb58074ac/stdout.log); [geometry](outputs/execution_jobs/job_b99271636487449cbcb030ecb58074ac/input.xyz).

Arithmetic n=0: (-3250.474800031877 + 0.017480289071 − (-3250.558239018898 + 0.017234338094)) × 27.211386245988 = 2.277183 eV.

- n=1 neutral: [job_42205e332f9a4aad9c0792dc4625171c](outputs/execution_jobs/job_42205e332f9a4aad9c0792dc4625171c/stdout.log); [geometry](outputs/execution_jobs/job_42205e332f9a4aad9c0792dc4625171c/input.xyz).
- n=1 anion: [job_285b2db05ed4489d9a88fbb55222614c](outputs/execution_jobs/job_285b2db05ed4489d9a88fbb55222614c/stdout.log); [geometry](outputs/execution_jobs/job_285b2db05ed4489d9a88fbb55222614c/input.xyz).

Arithmetic n=1: (-5458.726965615338 + 0.170533057819 − (-5458.843569487862 + 0.169621540170)) × 27.211386245988 = 3.197757 eV.


Full state audit: [outputs/execution_jobs/job_758285ba922f4c4a9d599d03a5e3d7ac/outputs/audit/states.json](outputs/execution_jobs/job_758285ba922f4c4a9d599d03a5e3d7ac/outputs/audit/states.json). Native input/output/structure/Hessian hashes are in results.json.

## Direct neutral-state comparison and orbital projection

This additional comparison uses the P-centred n=0 doublet, the intact n=1 doublet, and the opposite-site n=2 doublet. It is a matched structural-domain descriptor comparison; the primary n=0 affinity instead uses the lower surface-P basin.

| n | Mulliken core charge, e | Loewdin core charge, e | Alpha HOMO, eV | Beta LUMO, eV |
|---|---|---|---|---|
| 0 | -0.00000 | +0.00000 | -3.9760 | -3.1597 |
| 1 | +0.75771 | +0.79859 | -4.9367 | -4.2117 |
| 2 | +1.68791 | +1.29832 | -5.4000 | -4.8470 |

Both partitions show net transfer from the neutral core toward the neutral ligand fragments upon binding, increasing in total from n=1 to n=2. They disagree on whether transfer **per ligand** grows or shrinks: Mulliken is about 0.758 e for n=1 versus 0.840/0.848 e for n=2; Loewdin is about 0.799 e versus 0.651/0.648 e. Thus increased total withdrawal is supported, but a unique per-ligand charge-transfer trend is not.

| n | Alpha SOMO core weight | Beta LUMO core weight | Alpha first-empty core weight |
|---|---|---|---|
| 0 | 1.00000 | 1.00000 | 1.00000 |
| 1 | 0.51870 | 0.52395 | 0.98795 |
| 2 | 0.27265 | 0.30023 | 0.57127 |

Weights are sums of squared coefficients after symmetric AO orthogonalization, S^(1/2)C, not electron-transfer amounts. CᵀSC normalization and AO dimension matching were checked. The SOMO core share decreases from 1 to about 0.519 to 0.273 as ligands are added; the beta vacancy also becomes strongly ligand-mixed. Nevertheless, some nearby orbitals remain core-rich: the alpha first-empty n=1 orbital is about 98.8% core. This supports persistence of core-derived electronic states alongside strong frontier hybridization, **not** an unchanged, complete superatomic shell configuration. The isolated-core frontier participation measures span several atoms, but no angular-momentum assignment is available.

## Resolution of the ligand increments

The n=1 repeated vertex/rotated-vertex neutral and vertex/edge-converged anion electronic energies span a combined 0.004041 eV. This is an observed local optimization spread, not a confidence interval or a bound on unexplored minima. The P-centred bare-core doublet/triplet affinity is 1.960310 eV, compared with 2.277183 eV for the lower surface-P pair. Thus the first-ligand increment is 1.237447 eV on the matched P-centred branch versus 0.920574 eV with the lower bare-core basin. The enhancement is resolved against the observed local optimization spread in both comparisons, but not certified against unknown spin states, reconstructed structures or functional/basis error.

The second-ligand increment has no quantitative resolution because a complete valid n=2 own-ZPE pair is missing. A sign, zero change, or exclusion cannot be inferred from that absence.

Projection artifact: [outputs/execution_jobs/job_87aa5782c6f24bedab0cf4868a900a28/outputs/orbital_projections.json](outputs/execution_jobs/job_87aa5782c6f24bedab0cf4868a900a28/outputs/orbital_projections.json).


Additional n=2 partial evidence: [native ORCA log](outputs/execution_jobs/job_985f902ec3ef490cb406f8cc46e0c2e2/stdout.log), [optimized geometry](outputs/execution_jobs/job_985f902ec3ef490cb406f8cc46e0c2e2/input.xyz), [input deck](outputs/execution_jobs/job_985f902ec3ef490cb406f8cc46e0c2e2/input.inp), and [managed ZPE JSON](outputs/execution_jobs/job_e338158a5ac74152a2b6d7896320c41a/outputs/n2_oblique_anion_zpe.json). The geometry follows the supplied atom map recorded in the system-specification artifact.
