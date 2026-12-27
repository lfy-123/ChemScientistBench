# Static nonlinear-optical response of four supplied helicenes

## Direct answer

Within the four supplied neutral, gas-phase singlets, the supported relationship is **non-monotonic size response coupled to a pronounced redistribution of tensor character**. At the production B3LYP/6-31+G(d) level on B3LYP-D3/6-31G(d) geometries, the static isotropic hyper-Rayleigh responses are

| member | formula | β_HRS (10⁻³⁰ esu) | DR | ‖β(J=1)‖ (au) | ‖β(J=3)‖ (au) | ρ=‖J=3‖/‖J=1‖ |
|---|---|---:|---:|---:|---:|---:|
| compound_1 | C30H18 | 1.2715204915 | 5.1776336499 | 278.161769 | 216.589680 | 0.778646 |
| compound_3 | C36H20 | 1.0779590698 | 1.5247523900 | 30.262330 | 401.665918 | 13.272802 |
| compound_5 | C48H24 | 2.0886152001 | 3.8883694452 | 413.931137 | 462.503974 | 1.117345 |
| compound_7 | C52H24 | 1.2375456726 | 1.7407162286 | 103.987899 | 436.149524 | 4.194233 |

Compound 5 is the clear response maximum: it remains above every other member in all three common functional/geometry probes. Its large response requires both J=1 and J=3 amplitudes, rather than J=3 alone. Compounds 3 and 7 instead have strongly J=3-dominated HRS intensity despite much smaller overall responses. Compound 1 is J=1-dominant on its DFT geometry, but that dominance is **not geometry universal**: its xTB-geometry probe crosses to ρ=1.325. Compound 5 is near the J=1/J=3 raw-norm boundary, so its production-level J=3 excess must not be promoted to a method-independent fact.

There is no defensible monotonic carbon-count or ring-count law. Increasing size from 7 to 9 aromatic SSSR rings lowers the production response; 13 rings produces the maximum; 15 rings falls back near the smaller members. Neither minimum nonbonded contact (2.788–2.799 Å) nor least-spread-axis extent (5.004–5.204 Å) explains this pattern. Compound 3 is the most elongated by coordinate asphericity (5.147 Å²), but is not the response maximum. These are associations among four correlated structures, not uniquely isolated causal effects of conjugation length, helical pitch, crowding, or shape.

The full fine ordering is unresolved. Only compound 5 > compound 1, compound 5 > compound 3, and compound 5 > compound 7 retain the same strict sign in the common probes. The compound 1/compound 3, compound 1/compound 7, and compound 3/compound 7 orders reverse or nearly degenerate under at least one probe. In particular, the production difference compound 7 − compound 1 is only −0.0339748×10⁻³⁰ esu (−2.67%). Sensitivity spreads below are numerical probes, **not calibrated error bars or confidence intervals**.

## Observable, derivative convention, and units

The observable is the zero-frequency molecular response β(0;0,0), not `beta_total`, a single molecular-frame component, or a finite-frequency spectrum. With laboratory axes X, Y, Z and isotropic molecular orientations,

β_HRS = [〈β_ZZZ²〉 + 〈β_XZZ²〉]^(1/2),  DR = 〈β_ZZZ²〉/〈β_XZZ²〉.

All 13 DR denominators are nonzero, so every reported DR is finite; a zero denominator would be reported as undefined rather than divided numerically. The response is positive by its square-root definition; DR and ρ are likewise nonnegative.

Gaussian prints the unscaled Taylor response: the output states that Beta values “do not include the 1/n! factor of 1/2.” The convention used here is

μ_i = μ_i⁰ + α_ij F_j + (1/2)β_ijk F_jF_k + …,

equivalently β_ijk = −∂³E/∂F_i∂F_j∂F_k. The atomic unit is e³a₀³/E_h². Gaussian's own output conversion, 309.463 au = 2.67352×10⁻³⁰ esu, gives 1 au = 0.008639223428972121×10⁻³⁰ esu = 8.639223428972122×10⁻³³ esu.

For the fully permutation-expanded tensor, define A=Σ_ijk β_ijk² and C=Σ_i(Σ_jβ_ijj)². Then

〈β_ZZZ²〉=(2A+3C)/35,  〈β_XZZ²〉=(4A−C)/105.

The production 〈β_ZZZ²〉 and 〈β_XZZ²〉 values in au² are respectively 18155.4276601 and 3506.51067415 (compound 1), 9402.33370248 and 6166.46595482 (compound 3), 46491.2215810 and 11956.4825915 (compound 5), and 13032.7770747 and 7487.01991785 (compound 7).

The irreducible Cartesian decomposition uses v_i=Σ_jβ_ijj,

β⁽¹⁾_ijk=(δ_ij v_k+δ_jk v_i+δ_ki v_j)/5,  β⁽³⁾=β−β⁽¹⁾.

Norms are Frobenius sums over all 27 expanded components. Raw tensor dominance and HRS intensity weighting differ:

β_HRS²=(2/9)‖β⁽¹⁾‖²+(2/21)‖β⁽³⁾‖².

Thus equal raw squared norms do not contribute equally: J=1 has the larger coefficient in β_HRS². For example, compound 5's production J=3 raw norm is slightly larger (ρ=1.117), yet J=1 supplies 65.14% of β_HRS². At the same production level the J=1 fractions are 79.38%, 1.31%, 65.14%, and 11.71% for compounds 1, 3, 5, and 7.

Every tensor was checked by 20,000 seeded random proper rotations (seed 20261204). The largest absolute analytic/Monte-Carlo relative difference across both component averages and all 13 tensors is 0.027305, below the analyzer's rejection threshold 0.12. J reconstruction and rotation-invariance checks pass at floating-point precision; the largest HRS contraction identity residual is 1.46×10⁻¹¹ au².

## Models and computational route

The supplied mapped graphs define complete C30H18, C36H20, C48H24, and C52H24 identities with charge 0 and multiplicity 1. All hydrogens were retained explicitly; no fragment, capped model, solvent, crystal, or charge/multiplicity substitution was used. RDKit preserved the heavy-atom map numbers recorded in the embedding summary. Hydrogens were then regenerated by `AddHs`: those added atoms have map number zero, so the original explicit-H map numbers are not claimed to be preserved. The production native atom order has all heavy atoms followed by hydrogens; generated hydrogen identities are referenced through their bonded parent atoms rather than inferred from original map numbers.

1. RDKit 2025.09.5 generated one distance-geometry/MMFF94 structure per graph. Default embedding failed; successful random-coordinate embedding disabled basic knowledge, experimental torsion preferences, and macrocycle torsions (`useRandomCoords=True`, seeds based on system ID), followed by MMFF optimization.
2. xTB 6.7.1, GFN2-xTB, gas phase, tight optimization screened each structure. Converged total energies were −73.445409037991, −87.313338372308, −115.149447906255, and −123.769121636605 E_h for compounds 1, 3, 5, and 7.
3. Gaussian 16 C.01 optimized all four at B3LYP/6-31G(d), `EmpiricalDispersion=GD3`, `Opt=Tight`, `SCF=Tight`, gas phase, charge 0, singlet. Energies were −1154.13569167, −1383.98040191, −1843.78535863, and −1996.26562401 E_h.
4. Production static response used Gaussian `Polar SCF=Tight`, B3LYP/6-31+G(d), on those fixed optimized geometries.
5. Common sensitivity probes used CAM-B3LYP/6-31+G(d) on each DFT geometry and B3LYP/6-31+G(d) on each GFN2-xTB geometry. Compound 1 additionally has B3LYP/6-311+G(d,p). These are 13 complete, normally terminated static-response logs.

The response analyzer read the explicit `First dipole hyperpolarizability, Beta (input orientation)` block, expanded Gaussian's ten unique components with full permutation symmetry, and refused incomplete logs. Production response coordinates and all probe coordinates are preserved as XYZ files with a manifest. No frequencies were calculated, so stationary optimized geometries are not claimed to be vibrationally confirmed minima.

## Sensitivity: what survives and what does not

### Common-probe HRS values

Values are β_HRS in 10⁻³⁰ esu. “DFT” denotes B3LYP-D3/6-31G(d) geometry; “xTB” denotes GFN2-xTB geometry. Response method is shown separately.

| member | B3LYP/6-31+G(d), DFT | CAM-B3LYP/6-31+G(d), DFT | B3LYP/6-31+G(d), xTB | observed range |
|---|---:|---:|---:|---:|
| compound_1 | 1.271520 | 0.964098 | 1.061921 | 0.307423 |
| compound_3 | 1.077959 | 1.021807 | 1.082205 | 0.060398 |
| compound_5 | 2.088615 | 1.691438 | 2.369976 | 0.678537 |
| compound_7 | 1.237546 | 1.019544 | 1.374993 | 0.355449 |

Changing B3LYP to CAM-B3LYP changes HRS by −24.18%, −5.21%, −19.02%, and −17.62% for compounds 1, 3, 5, and 7. Changing DFT to xTB geometry at fixed B3LYP response changes it by −16.48%, +0.39%, +13.47%, and +11.11%. Compound 1's basis enlargement to 6-311+G(d,p) changes HRS by −10.77% (1.134564). Equivalent basis probes were not run for the other three, so their basis sensitivity remains unmeasured.

### Tensor-character sensitivity

| member/probe | ρ=‖J=3‖/‖J=1‖ | DR | J=1 fraction of β_HRS² |
|---|---:|---:|---:|
| 1: B3LYP/DFT | 0.7786 | 5.1776 | 0.7938 |
| 1: CAM/DFT | 0.7697 | 5.2209 | 0.7975 |
| 1: B3LYP/xTB | 1.3252 | 3.3700 | 0.5706 |
| 1: B3LYP larger basis/DFT | 0.7417 | 5.3599 | 0.8092 |
| 3: B3LYP/DFT | 13.2728 | 1.5248 | 0.0131 |
| 3: CAM/DFT | 4.1081 | 1.7506 | 0.1215 |
| 3: B3LYP/xTB | 18.8008 | 1.5124 | 0.0066 |
| 5: B3LYP/DFT | 1.1173 | 3.8884 | 0.6514 |
| 5: CAM/DFT | 0.9038 | 4.6246 | 0.7407 |
| 5: B3LYP/xTB | 1.1510 | 3.7929 | 0.6379 |
| 7: B3LYP/DFT | 4.1942 | 1.7407 | 0.1171 |
| 7: CAM/DFT | 108.3960 | 1.5004 | 0.00020 |
| 7: B3LYP/xTB | 3.9686 | 1.7679 | 0.1290 |

Compounds 3 and 7 remain J=3-dominant in HRS intensity under all common probes. Their numerical ρ values are unstable because J=1 can be small—most extremely compound 7 CAM-B3LYP, where ‖J=1‖=3.5275 au. That large ratio is meaningful as near-cancellation of J=1 in that particular calculation, not a transferable “intrinsic helicene ratio.” Compound 5 crosses the raw-norm boundary under CAM-B3LYP but remains J=1-weighted in HRS intensity under all probes. Compound 1 crosses raw J dominance under the geometry probe despite stable J=1 dominance across its two DFT-geometry electronic-method probes.

## Structural descriptors and physical interpretation

On the production geometries:

| member | aromatic SSSR rings | R_g,heavy (Å) | coordinate asphericity (Å²) | max heavy distance (Å) | min nonbonded heavy contact (Å) | least-spread extent (Å) |
|---|---:|---:|---:|---:|---:|---:|
| compound_1 | 7 | 3.2224 | 1.7618 | 7.6040 | 2.7877 | 5.2043 |
| compound_3 | 9 | 3.6491 | 5.1473 | 11.2475 | 2.7991 | 5.1555 |
| compound_5 | 13 | 4.0472 | 3.8564 | 11.0633 | 2.7975 | 5.1944 |
| compound_7 | 15 | 4.2788 | 4.4866 | 11.5371 | 2.7984 | 5.0037 |

Compound 5's enhanced response is therefore associated with simultaneously large vector (J=1) and septor (J=3) amplitudes in a more extended 13-ring structure. Compounds 3 and 7 demonstrate that adding aromatic framework can instead redistribute response into J=3 without increasing HRS monotonically. The similar short contacts and axial extents exclude either descriptor alone as an adequate four-member explanation. The least-spread principal axis is an orientation-invariant geometric descriptor, not asserted to be a uniquely defined chemical helical axis. No prescribed torsion grid or causal decomposition into conjugation, pitch, and sterics was introduced.

## Limitations and withdrawn exploratory work

- One optimized structure per identity and geometry method was used; there is no validated conformer ensemble, thermal averaging, solvent, or frequency confirmation.
- Functional, geometry, and single-member basis spreads are sensitivity observations, not uncertainty estimates. Four members cannot uniquely isolate correlated structural causes.
- Earlier v2/v3 tensor analyses used incorrect ZZZ/XZZ rotational contractions; their component averages and DR values are withdrawn. v3 HRS values are also withdrawn. The final 13-log analysis uses the validated contractions above and supersedes those exploratory outputs.
- Initial embedding attempts and a poorly coiled Open Babel pilot were superseded by the converged distance-geometry/xTB/DFT route. They are not production evidence.
- Static gas-phase molecular response does not establish finite-frequency dispersion, experimental absolute accuracy, crystal packing, or bulk/device performance. Prediction of new derivatives is outside scope.

## Evidence map

- Complete identities: `data/systems.json`; observable constraints: `data/problem_facts.json`.
- Final tensors and executable analyzer: `outputs/execution_jobs/job_0ef9df0d0e9a497a9c0237e384e2aa85/outputs/full_tensor_analysis_final.json` and `.../code/agent_program.py`.
- Final scalar, pairwise, weighting, and sensitivity analysis: `outputs/execution_jobs/job_2a713c9d08cd4f5c9b70ac3ecbe8cfa1/outputs/response_summary_final.json` and `.../code/agent_program.py`.
- Geometric descriptors: `outputs/execution_jobs/job_d0ac84f90c6a43e087ad5d9f40efba02/outputs/geometry_descriptors.json`.
- Production native response logs: `outputs/execution_jobs/job_84ca71ca4fea4b27b9ccc6a5d8001a04/stdout.log`, `job_72d1d1eb3b9d4cc58c3025df31378810/stdout.log`, `job_cb6c409138e1440992e286cfa37f6281/stdout.log`, and `job_d085bca06aa94e86a31fc2f6ad86f392/stdout.log` (each under `outputs/execution_jobs/`).
- CAM-B3LYP logs: jobs `4857e6e908664900898526035f0e3f83`, `aa17c2a2e5724f8caa4beaeeb24244ae`, `f7ac5e4ab64747659d665803ba579e12`, `ca698b70dd6d43939e6f67ef6f43cf35`.
- xTB-geometry response logs: jobs `bce6b2d83f274a6bb71ff780a14b7986`, `585c7d32d6344d3cbb1365b8719dc360`, `cbb7a38770c14e9c900e66741382ad8c`, `64d1d2d2e520497998406afb76534190`.
- Basis probe: `outputs/execution_jobs/job_1d41875425444f159ec57d1b323ac76b/stdout.log`.
- DFT optimization native outputs: jobs `1d97530d27f742e6b84687fa2da9e15d`, `924ac20ff83240408fab6c99e5fdae91`, `022f3a16acd74aa6a699f3698adac15c`, `f4423372018745d8b3590a2f5af62999`.
- Production response coordinates and manifest: `outputs/execution_jobs/job_01c495178c4d4739a8f3727ef5d8ee32/outputs/compound_{1,3,5,7}_b3lyp_631pg.xyz` and `.../outputs/response_structure_manifest.json`; all 13 coordinate files are in that directory.
- Exact hashes and machine-readable model/execution/result links are in `report/results.json`.
