Within the declared intact-adduct/local-state domain, AEAs for n=0,1,2 are 2.256, 3.181, 3.930 eV. Both ligand additions increase electron binding at this model level. Neutral ligand withdrawal and increasingly ligand-mixed bonding frontier orbitals account for the computed trend.

The comparison is explicitly scoped: n=0 uses the lowest sampled bare neutral and anion; n=1 and n=2 use intact ligand-bound local minima. Lower same-composition C–F-cleaved n=1 structures exist. Thus this is not a claim that intact adducts are the unrestricted thermodynamic ground states.

The reaction for each composition is PAl12[L]n + e⁻ → PAl12[L]n⁻, with L=B(C6F5)3 and a free electron as zero. AEA = [(E+ZPE)neutral − (E+ZPE)anion] × 27.211386245988 eV/Eh. Each ZPE belongs to its own charge/spin geometry. Positive AEA means binding at 0 K.

| n | Neutral/anion multiplicity | E neutral (Eh) | ZPE neutral (Eh) | E anion (Eh) | ZPE anion (Eh) | AEA (eV) |
|---|---|---:|---:|---:|---:|---:|
| 0 | 2/1 | -3248.300375242222 | 0.01722133 | -3248.382931200735 | 0.01688407 | 2.255639 |
| 1 | 2/1 | -5452.817992950708 | 0.17488725 | -5452.934441064461 | 0.17444173 | 3.180838 |
| 2 | 2/1 | -7657.316799326144 | 0.33275850 | -7657.460850275982 | 0.33238863 | 3.929891 |

The 0 to 1 increment is 0.925198 eV in the declared own-ZPE domain. The diffuse-TZVPD plus SVP-ZPE composite increment is 1.092772 eV; its change is +0.167574 eV. This empirical sensitivity is not a confidence interval or rigorous error bound.

The 1 to 2 increment is 0.749053 eV in the declared own-ZPE domain. The diffuse-TZVPD plus SVP-ZPE composite increment is 0.822446 eV; its change is +0.073393 eV. This empirical sensitivity is not a confidence interval or rigorous error bound.

The individual arithmetic uses the four energy entries in each table row. Diffuse-basis composite checks are:

| n | TZVPD electronic EA on SVP geometries (eV) | TZVPD + SVP ZPE (eV) | Change from SVP AEA (eV) |
|---|---:|---:|---:|
| 0 | 2.089595 | 2.098773 | -0.156867 |
| 1 | 3.179422 | 3.191545 | +0.010707 |
| 2 | 4.003926 | 4.013991 | +0.084100 |

These basis changes test the sign and scale of each increment; they do not bound functional, structural-search or anharmonic error. Rounded values are used for discussion; neither two decimal places nor the full audit precision denotes established absolute accuracy.

State/structure validation and search:

Bare-core screening used centered and surface-P starts with neutral multiplicities 2,4,6 and anion multiplicities 1,3,5. The lowest sampled neutral is the centered doublet and anion the surface-P singlet. Their own Hessians are positive; the P displacement from the Al centroid changes from 0.00027 to 2.7124 Å. For n=1, vertex rotations, edge and face placements were tested; vertex-derived intact doublet/singlet endpoints were lower than their converged quartet/triplet competitors. Edge/face starts accessed C–F-cleaved reconstructions. For n=2, opposite, adjacent and separated placements were explored. Opposite intact doublet/singlet endpoints are the selected local pair; a converged separated singlet anion is higher. Quartet neutral and triplet anion optimizations from relaxed seeds both converged at higher electronic energies, without own Hessians. Adjacent and separated-neutral searches were stopped before convergence and do not establish exclusion. All six selected wavefunctions passed SCF stability analysis at the linked geometries. n=0 and n=1 minimum endpoints were refined with VeryTightOpt; the n=2 neutral uses its TightOpt-converged geometry and positive direct Hessian. Its anion uses a later refined geometry, positive direct Hessian and independently verified VeryTightOpt-level gradient; tighter optimizer displacement convergence had stalled in soft motions. This is a sampled local-state comparison, not an exhaustive ground-state proof.

| Selected endpoint | Lowest internal frequency (cm⁻¹) | Negative internal frequencies | S² (unrestricted only) |
|---|---:|---|---:|
| n0_center_neutral_freq | 85.49 | [] | 0.781119 |
| n0_surface_anion_singlet_freq | 31.10 | [] | restricted singlet |
| n1_intact_neutral_freq | 4.79 | [] | 0.781095 |
| n1_intact_anion_freq | 3.57 | [] | restricted singlet |
| n2_intact_neutral_freq | 2.55 | [] | 0.801597 |
| n2_refined_anion_freq | 1.84 | [] | restricted singlet |

Spin and structural separations (positive means the first named state is higher):

| Comparison | Electronic gap (eV) | E+ZPE gap (eV) |
|---|---:|---:|
| bare_neutral_isomers | 0.202619 | 0.196105 |
| bare_anion_isomers | 0.292945 | 0.288664 |
| bare_surface_anion_spin | 0.122365 | 0.111607 |
| n1_neutral_spin | 1.424493 | not calculated |
| n1_anion_spin | 0.664416 | not calculated |
| n2_neutral_spin | 1.337683 | not calculated |
| n2_anion_spin | 1.169353 | not calculated |
| n1_reconstruction_neutral | 4.420031 | 4.455291 |
| n1_reconstruction_anion | 6.580925 | not calculated |
| n2_anion_isomer | 0.496916 | not calculated |
| bare_surface_spin_TZVPD | 0.098784 | not calculated |
| bare_neutral_isomers_TZVPD | 0.223091 | not calculated |

The separate P-centered local minima pair (2/3) gives AEA 1.966976 eV from neutral E=-3248.300375242222, ZPE=0.01722133 Eh and anion E=-3248.372165656487, ZPE=0.01672672 Eh. This does not replace the primary family reference.

The separate two-C-F-cleaved reconstructed local minima seeded from the face-neutral endpoint; not the lowest sampled reconstructed anion pair (2/1) gives AEA 3.568865 eV from neutral E=-5452.980426081668, ZPE=0.17359146 Eh and anion E=-5453.110774554114, ZPE=0.17278656 Eh. This does not replace the primary family reference.

Using the centered-core local pair instead would give a first-ligand increment of 1.213862 eV. The main first increment includes the structural advantage of the surface-P bare anion. The second increment minus the first is -0.176146 eV: the marginal enhancement decreases for the second ligand within this domain.

The n=2 anion refinement changed the own-ZPE attachment estimate by +0.000251 eV. The refined Hessian has no negative internal mode; its lowest is +1.84 cm⁻¹, compared with −0.79 cm⁻¹ in the earlier Hessian. At the refined Hessian geometry an independent analytic gradient gave RMS 4.6537×10⁻⁶ and maximum 2.2396×10⁻⁵ Eh/bohr, below the declared VeryTightOpt gradient thresholds (8×10⁻⁶ and 3×10⁻⁵); its SCF stability matrix was positive. The optimizer itself had been stopped before the very tight displacement criteria passed. Thus the minimum assignment is numerical, based on the small independently verified gradient and all 237 positive internal modes, not an optimizer termination flag. The diffuse n=2 energies and MO population comparisons use the earlier linked SVP geometries: the quoted final basis-composite shift also includes this small geometry-refinement difference.

Neutral binding and electron attachment are different comparisons:

| n | Neutral core Q, Mulliken / Löwdin (e) | Neutral ligand Q values, Mulliken / Löwdin (e) | Added electron on core after relaxation, Mulliken / Löwdin (e) |
|---|---|---|---|
| 1 | +0.5610 / +0.4917 | -0.5610 / -0.4917 | 0.6414 / 0.5345 |
| 2 | +0.9284 / +0.7721 | -0.4648, -0.4637 / -0.3862, -0.3858 | 0.3013 / 0.1902 |

Charges sum over the original mapped atom groups. Neutral-fragment reference charges are zero. Added-electron population is Qneutral−Qanion, so positive values locate added density; relaxed differences include geometry response. Fixed-neutral-geometry checks give:

- n=1: vertical electronic affinity 2.906480 eV; anion relaxation contribution 0.262235 eV; fixed-geometry Mulliken added populations (core, ligands) [0.5651350000000002, 0.43486800000000014].
- n=2: vertical electronic affinity 3.638299 eV; anion relaxation contribution 0.281390 eV; fixed-geometry Mulliken added populations (core, ligands) [0.33879800000000015, 0.3306009999999999, 0.33060300000000054].

The measured neutral-binding charge shifts support partial transfer from the mapped PAl12 atom group to the intact B(C6F5)3 groups. The transfer is larger in total for two ligands and smaller per ligand. Mulliken and symmetric-Löwdin partitions agree on this direction; neither defines a unique oxidation state or a literal integer number of donated electrons.

Electron attachment is a separate density comparison. Fixed-neutral-geometry anion calculations and relaxed anion calculations both show substantial ligand participation, increasing at n=2. The shared accepting orbitals are accompanied by shorter Al–B distances and larger Mayer bond orders after attachment. This supports a bonding core–ligand hybrid interpretation, together with an electrostatic lowering of frontier levels as neutral ligands withdraw density. These data do not uniquely decompose the affinity into electrostatics, charge transfer and covalency.

For the neutral doublets the beta LUMO and alpha SOMO are explicitly identified by spin and orbital index. Their spatial overlap is close to one for n=1 and n=2 but nearly zero for the centered bare neutral, so a single unchanged accepting orbital cannot be followed across the entire family. The selected bare anion is a surface-P singlet, while the centered bare triplet is a distinct higher local minimum. Orbital eigenvalues are not total-energy affinities.

Several occupied valence orbitals remain predominantly on the PAl12 group and are distributed over many core atoms. This establishes persistence of delocalized core-like electronic components alongside increasingly mixed core–ligand frontier orbitals in the studied intact adducts. It does not establish an unchanged spherical superatomic shell or a complete shell configuration. A complete assignment would require the full occupied valence space, core-centered angular momentum and radial/nodal projections, occupations, and tracking through structural and spin changes. These statements concern this PAl12 family only.


The Al–B geometry/bonding observations at the relaxed electronic-analysis endpoints are:

| State | Al–B distance(s), Å | Al–B Mayer order(s) |
|---|---|---|
| n1_intact_neutral_freq | 2.38298 | 0.7058 |
| n1_intact_anion_freq | 2.20001 | 0.9694 |
| n2_intact_neutral_freq | 2.45979, 2.46039 | 0.6661, 0.6655 |
| n2_refined_anion_freq | 2.25036, 2.25010 | 0.9186, 0.9186 |

Neutral doublet frontier levels (spin-specific eigenvalues, not affinities):

| n | Alpha SOMO (eV) | Beta LUMO (eV) | Beta LUMO core weight | SOMO–beta-LUMO squared spatial overlap |
|---|---:|---:|---:|---:|
| 0 | -4.426646 | -2.745998 | 1.000000 | 9.7349073e-09 |
| 1 | -5.394090 | -3.795591 | 0.522622 | 0.96481671 |
| 2 | -5.817332 | -4.406442 | 0.331116 | 0.97916829 |

For example, the n=1 neutral alpha orbital 203 has core weight 0.9883 and effective core-atom participation 9.39; n=2 alpha orbital 327 has core weight 0.9720 and participation 9.42. Effective participation is 1/sum(w_i²) after normalizing the core atomic weights. These are delocalization diagnostics, not angular-momentum shell labels. Orbital exports correspond to the explicitly linked electronic-analysis geometries; small later refinements are not silently treated as identical wavefunctions.

Method and execution: all molecular calculations used native managed ORCA 6.1.1 jobs; scientific construction, parsing and algebra used managed Python programs in the quantum runtime (NumPy 2.4.6). PBE0-D3BJ, all-electron def2-SVP, def2/J, RIJCOSX and DEFGRID3 were used for optimizations and analytical Hessians. Restricted singlets and unrestricted open-shell states were explicitly declared. No spatial constraints were applied. Exact convergence keywords and resource allocations are retained in each native input/request. The sequence was fragment/spin screening → independent binding-arrangement searches → state-specific refinement/Hessians → diffuse, vertical and stability checks → population/orbital analysis. Pilot outputs were reused. Harmonic ZPEs are unscaled with default atomic masses; no finite-temperature term enters the affinity.

Three initial native runs (n=1 vertex singlet, n=2 opposite singlet, n=1 face singlet) suffered MPI/engine interruption despite wrapper success; normal termination and chemical convergence were checked directly, and successful restarts were used. Several long structural/spin branches and tighter n=2 refinements were deliberately stopped; the n=2 spin competitors were subsequently resumed and converged. Some canceled-before-launch job directories became unavailable after infrastructure recovery; their saved submission/cancellation records were retained and no scientific results were inferred from missing indexes. Reconstructed n=1 neutral and its seeded anion have complete own Hessians, but the independently obtained three-C–F-cleaved anion is still lower electronically and lacks a Hessian. No unrestricted reconstructed-family AEA trend is claimed.



Selected structures and native outputs (SHA256 values and all additional provenance are in results.json):

- n0_center_neutral_freq: [structure](../outputs/execution_jobs/job_c9203b22a0c1433ca39ae5f93d3e151d/input.xyz), [native output](../outputs/execution_jobs/job_c9203b22a0c1433ca39ae5f93d3e151d/stdout.log).
- n0_surface_anion_singlet_freq: [structure](../outputs/execution_jobs/job_ac9e218477e34e72be9ea2c35a2502c1/input.xyz), [native output](../outputs/execution_jobs/job_ac9e218477e34e72be9ea2c35a2502c1/stdout.log).
- n1_intact_neutral_freq: [structure](../outputs/execution_jobs/job_5572340aec694571a56fe4f4c13ac956/input.xyz), [native output](../outputs/execution_jobs/job_5572340aec694571a56fe4f4c13ac956/stdout.log).
- n1_intact_anion_freq: [structure](../outputs/execution_jobs/job_c1c4ad40c92f414f97a49ca315bcfe7e/input.xyz), [native output](../outputs/execution_jobs/job_c1c4ad40c92f414f97a49ca315bcfe7e/stdout.log).
- n2_intact_neutral_freq: [structure](../outputs/execution_jobs/job_392b22538a914852b70cf19914f4da19/geometry.xyz), [native output](../outputs/execution_jobs/job_392b22538a914852b70cf19914f4da19/stdout.log).
- n2_refined_anion_freq: [structure](../outputs/execution_jobs/job_3c9b50802ced4fc0808bd9fe0de44321/geometry.xyz), [native output](../outputs/execution_jobs/job_3c9b50802ced4fc0808bd9fe0de44321/stdout.log).

Full numerical observations, state/charge/multiplicity records, execution outcomes and SHA256-indexed provenance are in [results.json](results.json). The final scientific summary is [here](../outputs/execution_jobs/job_74af48d6ec6a47d7b52cef99394604a0/outputs/final_summary.json). The orbital analysis is [here](../outputs/execution_jobs/job_8c57456ed20a4f8b94de15e893197a86/outputs/orbital_analysis.json).

Remaining limits: Finite, deliberately bounded structural/spin search: intact-adduct affinities are not unrestricted global-ground-state affinities. C–F-cleaved n=1 endpoints have lower energies. PBE0-D3BJ is approximate. Diffuse triple-zeta single points test basis sensitivity only; no statistical confidence interval, functional error bound, anharmonic correction or complete-basis extrapolation was obtained. Very soft ligand modes limit harmonic/numerical precision. Numerical digits in the audit are not physical accuracy. No solvent, counterion, bulk, graphene or device inference; only the supplied full-composition PAl12 family is studied. n=2 remains very soft (lowest neutral/anion internal modes 2.55/1.84 cm^-1). Its refined anion is validated numerically by positive curvature, small independent gradient and determinant stability, although the tighter optimizer displacement thresholds had not passed.

The [managed bookkeeping audit](../outputs/execution_jobs/job_7d36520f6e7d4551bb6f0b4e4bc5c3c8/outputs/submission_audit.json) passed internal-reference, indexed-hash and affinity-arithmetic checks. The public submission contract also passed; these checks validate records and format, not the accuracy of the density functional.
