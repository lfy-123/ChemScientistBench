The four supplied helicenes show **a nonmonotonic association between progressive lateral annulation and static electronic HRS response**, together with a substantial change in the directional organization of the response tensor. At the primary CAM-B3LYP/6-31+G(d)//B3LYP-D3(BJ)/6-31G(d) level, β_HRS for **1, 3, 5 and 7 is 0.912510, 1.030589, 1.771965 and 0.997636 × 10⁻³⁰ esu**, respectively. This model gives 5 > 3 > 7 > 1. The maximum at 5 survives the assessed DFT geometry, functional, basis, quadrature and overlap-deletion variations. **It does not survive the broader spin-adapted CAS(4,4) model comparison:** that calculation puts 7 and 3 above 5. The evidence therefore supports a conditional DFT structure–response relationship and identifies which stronger claims remain unresolved.

Comparisons retaining their sign across all seven assessed settings: 5>1. This sampled agreement is not a calibrated guarantee of the exact physical order.

| Matched comparison | Range of percentage change b/a−1 | Sign survives all models? |
|---|---|---|
| 1 → 3 | -10.88% to 223.67% | no |
| 1 → 5 | 82.28% to 189.55% | yes |
| 1 → 7 | -0.74% to 322.27% | no |
| 3 → 5 | -10.54% to 104.54% | no |
| 3 → 7 | -9.36% to 30.47% | no |
| 5 → 7 | -47.83% to 45.84% | no |


| Compound | β_HRS (10⁻³⁰ esu) | ‖J=1‖ (a.u.) | ‖J=3‖ (a.u.) | ρ | DR | J=3 HRS intensity |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 0.912510 | 190.819 | 179.386 | 0.9401 | 4.4821 | 27.47% |
| 3 | 1.030589 | 110.379 | 347.836 | 3.1513 | 1.9161 | 80.97% |
| 5 | 1.771965 | 379.792 | 324.270 | 0.8538 | 4.8338 | 23.81% |
| 7 | 0.997636 | 15.910 | 373.396 | 23.4692 | 1.5079 | 99.58% |


These are full-molecule, gas-phase, neutral-singlet, zero-frequency, clamped-nuclei electronic responses. They are not measured values, vibrationally relaxed DC responses, Cartesian components, or β_total. The primary tensor norms count all 27 Cartesian entries. J=1 denotes the vector/trace contribution and J=3 the symmetric traceless contribution. In the primary calculation, 3 and 7 are J=3-dominant in amplitude, whereas 1 and 5 have slightly larger J=1 norms. The fixed classification criterion throughout is ρ=‖β(J=3)‖/‖β(J=1)‖, with crossover at **ρ=1**.

| Compound | Sampled ρ minimum–maximum | Broader amplitude assignment |
|---|---|---|
| 1 | 0.7441–1.3042 | unresolved |
| 3 | 0.9308–9.6300 | unresolved |
| 5 | 0.3148–1.0445 | unresolved |
| 7 | 0.2615–23.4692 | unresolved |


The wider sensitivity matters: the DFT variants cross ρ=1 for both 1 and 5, and CAS(4,4) changes compound 3 from the primary ρ=3.1513 to ρ=0.9308. Thus the broader amplitude balance of all four members is unresolved under the demonstrated model dependence. An intensity-based label cannot repair such a crossing. Compound 7 has sampled ρ=0.2615–23.4692; its broader assignment is unresolved using the same fixed criterion. The table reports actual sampled ranges, not error bars or confidence intervals.

![Static response and tensor-character sensitivity](images/full_series.png)

The complete graphs in [systems.json](../data/systems.json) have formulas C30H18, C36H20, C48H24 and C52H24. All supplied atoms and mapped connectivity were retained. [Candidate mapping](../outputs/execution_jobs/job_4fb494ac5cf449b2b2ad578c484ad2e9/outputs/candidates/mapping.json) relates every generated atom to the supplied maps. Geometry analysis checks atomic numbers/order, covalent C–C and C–H distances and short nonbonded C–C contacts. Quantum inputs explicitly declare charge 0 and multiplicity 1; the spin-adapted calculation additionally verifies S²≈0. No solvent, temperature-dependent conformer population, finite optical frequency or bulk model was introduced. Equilibrium structures and electronic derivatives are evaluated on electronic potential surfaces; harmonic frequencies are stationary-point diagnostics, without thermal corrections to β.

The dependency-ordered investigation began with screening: RDKit 2025.09.5 generated 32 seeded embeddings per explicit-H graph and minimized them with MMFF94s, allowing 5,000 iterations. Initial conventional ETKDG constraints failed for 1; the recorded revised distance-geometry search disabled experimental torsion preferences and basic-knowledge constraints. It produced candidates for all four. Labeled heavy-atom distance-matrix RMS differences above 0.12 Å defined distinct candidates; mirror structures are equivalent for the present rotational invariants. The search found one distinct candidate each for 1, 5 and 7 and two for 3. It is a finite search, not a proof of a global minimum.

Refinement used independent GFN2-xTB optimizations (neutral, zero unpaired electrons, accuracy 0.2, `--opt vtight`), then Gaussian 16 C.01 restricted B3LYP-D3(BJ)/6-31G(d), `Opt=Tight`, maximum 200 cycles, `Freq`, `NoSymm`, UltraFine integration and Tight SCF with XQC available. All five geometry optimizations converged and all 3N−6 harmonic modes were positive. The lowest frequencies of the selected configurations of 1, 3, 5 and 7 are 47.4903, 38.3273, 38.2793 and 39.8149 cm⁻¹. These are local minima of the constrained restricted model; orbital-stability limitations of that model are discussed below.

Response refinement used Gaussian analytic static tensors at a common CAM-B3LYP/6-31+G(d) level on both the DFT and xTB geometries. A range-separated hybrid and diffuse basis provide a practical comparative model for polarization of extended π systems. Independent full-series checks used CAM-B3LYP/6-311+G(d,p), B3LYP/6-31+G(d), and CAM with SuperFineGrid/VeryTight SCF. Other DFT settings were UltraFine/Tight SCF. DFT-geometry jobs used `CPHF=Conver=10`; xTB-geometry jobs used default response convergence. No nonzero response frequency was supplied. The larger basis is a sensitivity check, not a complete-basis extrapolation.

| Compound | CAM primary | CAM larger basis | CAM fine grid | B3LYP | CAM on xTB geometry |
|---|---:|---:|---:|---:|---:|
| 1 | 0.912510 | 0.796387 | 0.912687 | 1.199102 | 0.804853 |
| 3 | 1.030589 | 0.937738 | 1.030755 | 1.068589 | 1.196534 |
| 5 | 1.771965 | 1.629399 | 1.771540 | 2.185664 | 1.884021 |
| 7 | 0.997636 | 0.849989 | 0.997127 | 1.190179 | 1.197817 |


All entries are β_HRS in 10⁻³⁰ esu. The finer grid/SCF changes HRS by at most 0.051%; the larger basis changes it by -14.80 to -8.05%. At matched settings, 5 exceeds 1 by 82.28–134.08%, and exceeds 3 by 57.46–104.54%. From 5 to 7, HRS decreases 36.42–47.83% These successful calculations already reverse the small separations among 1, 3 and 7. In particular, the xTB-geometry responses of 3 and 7 (1.196534 and 1.197817) are too close to establish a physical fine ordering. This is evidence from actual sensitivity, not missing work or failed convergence.

Validation also checked basis conditioning. Gaussian's default 10⁻⁶ overlap-eigenvalue deletion retained 589/606, 700/724, 924/960 and 993/1036 functions for primary 1/3/5/7, respectively. The nominal larger basis likewise loses near-dependent combinations, so nominal basis labels alone do not establish basis convergence. A full-series check explicitly used `IOp(3/59=8)`; the outputs report an actual threshold of **8×10⁻⁸**, which is the value used here. Compound 1 and 3 converged at CPHF=10. For 5 and 7 the response iterations stalled near 10⁻⁹ under the requested 10⁻¹⁰ criterion. Those attempts were stopped and retained as diagnostics. A matched four-member set used CPHF=(Conver=8,Separate), preserving the separate-equation solver and reusing checkpoint geometries/orbitals. This numerical change is disclosed rather than calling the interrupted attempts converged tensors.

| Compound | Retained / nominal functions | β_HRS (10⁻³⁰ esu) | Change from primary | ρ |
|---|---|---|---|---|
| 1 | 603 / 606 | 0.942233 | 3.257% | 0.9302 |
| 3 | 716 / 724 | 0.992815 | -3.665% | 3.5710 |
| 5 | 941 / 960 | 1.768087 | -0.219% | 0.8694 |
| 7 | 1014 / 1036 | 1.014224 | 1.663% | 23.3286 |


The available converged CPHF=10 controls for 1 and 3 differ from CPHF=8 by at most 0.00234% in HRS. The matched conditioning check preserves the DFT maximum at 5; all response differences are included in the full sampled comparisons. This check tests the practical effect of deleting near-dependent basis combinations; it does not remove every basis deficiency or calibrate an error bound.

Orbital stability exposed a more substantial model limitation. Gaussian real internal/external `Stable=Opt` tests began from saved checkpoints at the corresponding method/basis. Primary CAM references for 1 and 5 were stable, while 3 and 7 lowered their energies upon unrestricted spin-symmetry breaking. Compound 3 also showed an external instability at the B3LYP geometry and diffuse-basis B3LYP response references; B3LYP references for 1, 5 and 7 were stable. The audit retains the original restricted and resulting unrestricted energies and S² values:

| Reference diagnostic | Initial restricted E (Eh) | Final unrestricted E (Eh) | Final S² |
|---|---|---|---|
| compound_3_cam_stability | -1383.13244593 | -1383.14150947 | 1.0604 |
| compound_3_geom_b3_stability | -1384.08584233 | -1384.08690452 | 0.472 |
| compound_7_cam_stability | -1995.05799347 | -1995.05869689 | 0.4234 |
| compound_3_response_b3_stability | -1383.94703050 | -1383.94793110 | 0.4425 |


An unrestricted determinant with these nonzero S² values is not a pure singlet and was **not substituted** as a neutral-singlet response result. External instability does not by itself establish an internal singlet response singularity. The restricted tensors remain well-defined constrained approximations, but their convergence does not validate a stable exact ground-singlet description. [Stability audit](../outputs/execution_jobs/job_a4b9d6e8b24145d5af11c6ac38b65afa/outputs/stability_audit.json) links the native diagnostic outputs.

To assess that limitation with a different, explicitly spin-adapted wavefunction, all four selected DFT geometries were calculated with PySCF 2.13.1 density-fitted CASSCF(4,4)/Cartesian 6-31G(d), weigend auxiliary basis and `direct_spin0` FCI. The four frontier starting orbitals were optimized with the active space. Zero-field screens converged for all four. The local-normal carbon-p diagnostic in [active orbital analysis](../outputs/execution_jobs/job_ca69a961405a4b52a968fa71580f0647/outputs/cas_orbital_character.json) gives π weights 0.878–0.956 for the active orbitals, accounting for at least 0.9797 of their carbon-p character. This verifies a π active space, not completeness of the π treatment.

For each molecule, finite-field response used zero plus 18 nonzero vector fields at each of h=0.002 and 0.001 a.u. (37 distinct calculations). Second central differences of the full molecular dipole yield diagonal and mixed derivatives. CASSCF energy/gradient convergence was 10⁻¹⁰ Eh/10⁻⁶, FCI tolerance 10⁻¹³ and tightened augmented-Hessian controls. Field tensors were permutation-symmetrized; `(4β(h/2)−β(h))/3` was extrapolated at the tensor level before computing HRS and irreducible norms. All field calculations converged with S²≈0; active-subspace overlaps monitor continuity of the solution. The completed calculations retained the density-fitted method without a method-changing Newton fallback.

| Compound | CAS β_HRS (10⁻³⁰ esu) | ‖J=1‖ (a.u.) | ‖J=3‖ (a.u.) | ρ | DR | J=3 intensity |
|---|---|---|---|---|---|---|
| 1 | 0.440831 | 97.311 | 72.410 | 0.7441 | 5.3477 | 19.18% |
| 3 | 1.426816 | 299.181 | 278.464 | 0.9308 | 4.5180 | 27.08% |
| 5 | 1.276406 | 306.962 | 96.634 | 0.3148 | 7.9109 | 4.07% |
| 7 | 1.861504 | 450.527 | 117.801 | 0.2615 | 8.2132 | 2.85% |


| Compound | HRS at h=.002 / .001 | HRS step change | Maximum permutation residual | Minimum active overlap | Zero-field active occupations |
|---|---|---|---|---|---|
| 1 | 0.445620 / 0.442027 | -0.806% | 0.00373 | 0.999782 | 1.94668, 1.94662, 0.05497, 0.05173 |
| 3 | 1.394227 / 1.418629 | 1.750% | 0.01382 | 0.996683 | 1.98777, 1.90620, 0.09187, 0.01416 |
| 5 | 1.278182 / 1.276850 | -0.104% | 0.00340 | 0.999777 | 1.93318, 1.89900, 0.10385, 0.06396 |
| 7 | 1.868547 / 1.863264 | -0.283% | 0.00386 | 0.999737 | 1.93413, 1.89524, 0.10733, 0.06330 |


The model difference is physically material: CAS gives 7 > 3 > 5 > 1 and puts both 3 and 7 below the amplitude crossover despite their strong J=3 character in every tested DFT variant. The finite-field step and permutation diagnostics are much smaller than the DFT-to-CAS shifts. Nonetheless, **CAS(4,4) is not an accuracy standard**: it omits dynamic correlation, uses a nondiffuse basis, treats only four π electrons/orbitals explicitly, and lacks an active-space/basis convergence sequence. Changes from DFT combine these approximations. The calculations establish sensitivity to electronic description; they do not isolate “static correlation” as the unique cause, prove a ground-state ordering, or furnish a calibrated correction to DFT.

The observable convention is E(F)=E₀−μᵢFᵢ−αᵢⱼFᵢFⱼ/2−βᵢⱼₖFᵢFⱼFₖ/6+…, so βᵢⱼₖ=−∂³E/∂Fᵢ∂Fⱼ∂Fₖ=∂²μᵢ/∂Fⱼ∂Fₖ, without a factorial absorbed into β. Gaussian explicitly prints that its tensor excludes the 1/2 factorial in the dipole expansion. One atomic unit of β is 8.6393×10⁻³³ esu, or 0.0086393 in units of 10⁻³⁰ esu.

For a uniformly isotropic distribution of molecular orientations, incident polarization is laboratory **Z** and analyzed polarization is **Z** (parallel) or perpendicular **X**. β_HRS=√(⟨β_ZZZ²⟩+⟨β_XZZ²⟩), and DR=⟨β_ZZZ²⟩/⟨β_XZZ²⟩. At zero frequency the tensor is fully symmetric. Gaussian's ten archive components are xxx,xxy,xyy,yyy,xxz,xyz,yyz,xzz,yzz,zzz; all permutations reconstruct the 27-entry tensor. CAS retains both the raw derivative tensor and its symmetric projection.

Define vᵢ=Σⱼβᵢⱼⱼ, β⁽¹⁾ᵢⱼₖ=(vᵢδⱼₖ+vⱼδᵢₖ+vₖδᵢⱼ)/5 and β⁽³⁾=β−β⁽¹⁾. These SO(3) components are Frobenius-orthogonal. With A₁=‖β⁽¹⁾‖² and A₃=‖β⁽³⁾‖²,

⟨β_ZZZ²⟩=A₁/5+2A₃/35; ⟨β_XZZ²⟩=A₁/45+4A₃/105;

β_HRS²=2A₁/9+2A₃/21.

Thus amplitude equality occurs at ρ=1, whereas equal HRS intensity contributions require ρ=√(7/3). The reported J=3 intensity fractions apply the latter weights; they never redefine amplitude dominance. “Octupolar” in this tensor sense asserts neither an exact threefold molecular point group nor a pure J=3 tensor. The managed analysis checks orthogonality, sphere quadrature, invariance under a generic rotation and agreement with Gaussian's separately printed dipole-oriented tensor. Complete tensors and validation are retained in [original response analysis](../outputs/execution_jobs/job_e91495667b034e998623b94558234a48/outputs/response_invariants.json) and [final numerical synthesis](../outputs/execution_jobs/job_d93c69181a254dabb2e911e5b60fe82f/outputs/final_comparison.json).

The informative structural description comes from the supplied graphs. They contain 7, 9, 13 and 15 fused six-membered rings, with nested annulation around a common seven-ring helicene subgraph. The ring-fusion graph diameter remains six edges while branching/condensation increases. This is increasing **lateral annulation**, rather than simply increasing helicene length. [Structural comparisons](../outputs/execution_jobs/job_3ddfb4cc907d47ad911544cd58b9f6e2/outputs/structural_comparisons.json) retain the exact subgraph matches and geometry differences.

| Compound | Rings | Mean adjacent-ring angle (°) | Carbon best-plane RMS (Å) | Carbon Rg (Å) |
|---|---:|---:|---:|---:|
| 1 | 7 | 11.3082 | 1.1824 | 3.2001 |
| 3 | 9 | 9.3698 | 1.1522 | 3.6309 |
| 5 | 13 | 9.2398 | 1.0345 | 4.0373 |
| 7 | 15 | 7.9787 | 0.9696 | 4.2688 |


Adjacent-ring angles are acute unsigned angles between fitted six-carbon ring-plane normals across a shared edge, not total signed helix torsion. Best-plane RMS describes global carbon nonplanarity; carbon radius of gyration measures extent. Mean local angle and global nonplanarity decrease through the series, while size grows. Neither scalar reproduces the primary nonlinear response sequence. In particular, 3 and 5 have nearly equal mean adjacent-ring angles but substantially different primary HRS.

The primary isotropic linear polarizability increases monotonically (345.05, 529.39, 594.45 and 685.97 a.u.). The primary 5→7 comparison makes the nonlinear distinction clear: HRS falls 43.70%, the J=1 norm falls 95.81%, while the J=3 norm grows 15.15% and linear polarizability grows 15.39%. The trace/vector part nearly cancels in 7, while its J=3 norm remains substantial. Loss of the more heavily HRS-weighted J=1 contribution explains the primary decrease at the **tensor level**, even as the framework becomes larger and more linearly polarizable. For the limited CAS model the corresponding 5→7 changes are HRS +45.84%, J=1 norm +46.77%, J=3 norm +21.90%. These decompositions establish how the calculated tensor produces the scalar signal, without uniquely assigning it to one ring, bond or excitation.

The primary CAM Kohn–Sham gaps are about 6.071, 3.131, 4.036 and 3.435 eV. These are orbital diagnostics, not optical excitation energies. Their sequence does not supply a one-gap explanation of the HRS results. No transition-resolved sum-over-states, charge-transfer-state assignment, fragment additivity or fitted two-state model is claimed. Topology, π extent, equilibrium shape and electronic spectrum co-vary across the four members, so their association with response cannot establish a unique torsional or size-only cause.

The xTB→DFT heavy-atom distance-matrix RMS changes are 0.09145, 0.07759, 0.06096 and 0.05095 Å. These modest geometrical changes alter HRS and trace contractions appreciably and reverse close comparisons. A distinct higher compound 3 configuration provides a separate geometry check: it has all positive harmonic modes, lies 35.781607 kcal/mol above the selected minimum in restricted B3LYP-D3BJ/6-31G(d) electronic energy, has labeled all-atom distance-matrix RMS difference 1.0200 Å and mean adjacent-ring angle 20.2418°. Its CAM HRS is 2.622119×10⁻³⁰ esu and ρ=1.4100. No ZPE/thermal correction or population was assigned, and it was not pooled into the selected-configuration rankings. Finite candidate search and local optimization do not prove a global conformer minimum.

The workflow used managed Chemistry MCP native jobs (Gaussian and xTB) and explicitly selected analysis runtimes (core for tensor/graph/report analysis; quantum for PySCF). Typical native allocations were 8 cores/20 GB Gaussian memory for response/geometry, 4 cores for xTB, 12 cores for stability; CAS used 12 cores and a 28 GB reservation. Independent calculations ran concurrently within the 48-core/204800-MiB envelope. Saved submissions were queried after infrastructure interruptions; existing jobs were collected without duplicate resubmission. The initial embedding failure, unsuccessful Gaussian CAS(2,2) syntax/basis/memory/convergence attempts, the first PySCF response attempt and stopped overlap iterations are retained in the structured provenance. None supplies physical evidence of non-identifiability. The successful spin-adapted and DFT comparisons supply the stated model-sensitivity evidence.

| Compound | DFT geometry/frequencies | Primary static response |
|---|---|---|
| 1 | [native output](../outputs/execution_jobs/job_5a61a8d5a4574154825941b19abdc5c2/stdout.log) | [native output](../outputs/execution_jobs/job_49a5fdfb07a8426eb17fc338f89ad0e6/stdout.log) |
| 3 | [native output](../outputs/execution_jobs/job_ce0e0c4e98ed4487b68252887bb1699a/stdout.log) | [native output](../outputs/execution_jobs/job_b7fd16effa124d4984bbcec5b320d015/stdout.log) |
| 5 | [native output](../outputs/execution_jobs/job_d470c03fbbaa4c86a0b3895d263aa63a/stdout.log) | [native output](../outputs/execution_jobs/job_eac84132e98a41738ced14f28a9d4c1a/stdout.log) |
| 7 | [native output](../outputs/execution_jobs/job_04e648be8047460598f5045f4f4c77ab/stdout.log) | [native output](../outputs/execution_jobs/job_435d774b2cb841a39783fb8e5f199784/stdout.log) |


[results.json](results.json) records evidence hashes, states, models, methods, native inputs/outputs, actual response measurements and the conditional and unresolved findings. The numerical synthesis and figure use [final numerical synthesis](../outputs/execution_jobs/job_d93c69181a254dabb2e911e5b60fe82f/outputs/final_comparison.json). All native outputs and executable programs remain in their original managed execution directories. No inference is made for new derivatives, finite frequencies, thermal/vibrational response or bulk performance. The demonstrated sensitivities are not calibrated uncertainty bounds; the supported relationship remains confined to these four supplied graphs, the located configurations and the explicitly calculated electronic models.
