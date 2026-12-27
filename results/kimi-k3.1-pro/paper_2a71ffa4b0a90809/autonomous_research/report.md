# Initial activation in the isoquinoline Mukaiyama–Mannich reaction

## Scope and answer

This report addresses **initial activation**, not exact yield prediction, a complete catalytic cycle, catalyst design, or a time-dependent kinetic model. Conditions are dry THF, 193.15 K, 0.5 mol% catalyst; Q + T for 30 min, catalyst for 5 min, then K. Q is isoquinoline. A and B are treated as **separately prepared axial isomers**, not as interchangeable conformer populations.

The supported molecular contribution is **iodine-centered halogen bonding to Q nitrogen**, modulated by how each linker presents the two donors. This is a contribution to activation, not proof that association is rate-determining or exclusive.

## Supplied observations (not calculated yields)

| Catalyst | 1 h | 3 h | 4 h | 5 h | 6 h | 8 h | 12 h | 6 h lift vs control (points) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 20 | 56 | 76 | 86 | 87 | 88 | 87 | +48 |
| B | 11 | 31 | 39 | 43 | 47 | 54 | 60 | +8 |
| C | 16 | 35 | 43 | 52 | 54 | 57 | 69 | +15 |
| D | 13 | 49 | 55 | 61 | 66 | 78 | 86 | +27 |
| E | 13 | 34 | 42 | 47 | 49 | 59 | 65 | +10 |
| none | 9 | 20 | 29 | 33 | 39 | 53 | 54 | — |

No replicate uncertainties were supplied. Every catalyst exceeds the uncatalyzed control at every listed time. At 6 h the catalyst-minus-control differences are A +48, B +8, C +15, D +27, and E +10 percentage points.

## Methods and validity

- Starting structures used explicit-H RDKit ETKDGv3/MMFF94 models (seed 20261124) and xTB screening. Final reported geometries and energies use **ORCA 6.1.1 r2SCAN-3c/TightSCF/SMD(THF)** optimization and harmonic frequencies at the same level. Higher-level single-point calculations elsewhere in the retained workspace are not mixed into this thermochemistry.
- Free catalysts and Q are neutral singlets. Complexes are neutral singlets with formulas and atom mappings in `results.json`. Iodine and Q-nitrogen indices are zero-based XYZ rows; catalyst atom order is preserved and Q follows the catalyst atoms.
- A-Q has 141 real vibrational modes and no imaginary modes. D-Q has no imaginary modes. C-Q and E-Q retain small imaginary modes at **−1.12 and −4.34 cm⁻¹**, respectively; their thermochemistry is therefore soft-mode/model-limited and is not described as a strict no-imaginary-minimum result. Free D was independently checked with central-difference `NumFreq`, 0.005 bohr displacement: 66 real vibrational modes and no imaginary modes.
- Association quantities use matched free components: **A/A-Q, C0/C-Q, D/D-Q, E0/E-Q**, each with the same Q reference. ΔE is electronic energy only; ΔH is RRHO enthalpy; ΔG is GoodVibes 4.3.0 quasiharmonic free energy. Thermal terms use 193.15 K, `solution_1mol_l` (1 M), Grimme QH entropy with 100 cm⁻¹ cutoff, RRHO H, frequency/ZPE scale factors 1, no symmetry correction, and imaginary modes retained. **No additional standard-state conversion** was added. GoodVibes warns that implicit-solvation enthalpic and entropic terms cannot be safely separated; small ΔG differences are not overinterpreted.
- σ-hole values are Multiwfn 2026.7.15 ESP maxima on a 0.001 a.u. electron-density surface, 0.25 Å grid spacing, `igenP=0`, and legacy `iESPcode=1` for ECP-containing iodine wavefunctions. Assignment required I–surface distance <2.6 Å and outward C–I-axis angle <35°. Selected maxima are 2.117–2.141 Å from iodine and within 2.8° of the axes. All six logs print `Surface analysis finished!`, but the processes later failed with **exit 59** in the post-processing menu. The numerical extrema are used with that failure disclosed, not as normally terminated jobs.

## A versus B: axial presentation is the principal contrast

The 6 h yields are **A 87%, B 47%, control 39%**. A and B have the same constitution but different prepared axial identity. Their free-catalyst electronic-energy difference is only **−0.0106 kcal/mol** (A−B), and the single-structure QH free-energy difference is **−0.137 kcal/mol**. Free-catalyst stability therefore cannot explain the large activity contrast.

A places the iodine atoms **5.564 Å** apart, versus **8.315 Å** for opposite-side B. A also has modestly more positive assigned iodine-surface maxima: **41.634 and 41.583 kcal/mol** (mean 41.609), versus **39.481 and 39.438** for B (mean 39.459).

Most importantly, A has a validated optimized **asymmetric** two-I-start Q basin: I···N = **2.771 and 3.976 Å**, I···I = 5.073 Å, no imaginary modes. It is not a symmetric chelate. Its matched electronic association energy is **−9.060 kcal/mol**. This supports same-side preorganization enabling a short primary contact with a secondary iodine nearby; “cooperative” must not be read as proof of two equivalent simultaneous bonds.

The corrected monodentate-start A and B native structures are **not bound I···N complexes**: shortest I···N = 4.123 Å for A and 4.037 Å for B, with imaginary modes −13.17/−7.24 and −5.65 cm⁻¹, respectively. They are excluded from association thermochemistry. An earlier B-labeled restart was actually sourced from A and is invalid. Consequently, **no short-contact B association energy is claimed**. The A/B explanation rests on the validated A basin, axial donor presentation, and modest σ-hole contrast—not an invented B complex.

## C versus D: donor strength plus rigid preorganization versus flexibility

At 6 h, **D 66% versus C 54%**. D is a compact ethyne-linked donor with free I···I = **4.327 Å**. C has a longer, more flexible linker: C0/C1 I···I = **6.011/8.343 Å**, while their electronic energies are nearly identical (C0−C1 = +0.0106 kcal/mol). These are selected conformers, not a measured solution population.

D's iodine-surface maxima are **42.057 and 42.072 kcal/mol** (mean 42.065), substantially above C0's **36.242 and 36.161** (mean 36.202); C1 is weaker still (mean 34.336). D-Q has a slightly shorter primary I···N contact (**2.788 versus 2.811 Å**) and slightly more favorable electronic association (**−8.525 versus −8.410 kcal/mol**) than C-Q. Their QH association free energies are close (**−0.492 versus −0.053 kcal/mol**) and model-limited. The strongest supported C/D distinction is therefore **intrinsic donor electrophilicity and rigid presentation in D versus flexibility and conformer-dependent presentation in C**, rather than an overinterpreted small ΔG difference.

## C versus E: static evidence stops before the time crossing

C and E share iodo-tetrafluorophenyl donor motifs but differ in linker length and flexibility. E0 has stronger mean iodine σ-holes (**39.617 versus C0 36.202 kcal/mol**). Yet C-Q has stronger electronic association (**−8.410 versus E-Q −6.820 kcal/mol**), while E-Q has the shorter primary I···N contact (**2.752 versus 2.811 Å**) and a remote second iodine (**6.605 versus 4.004 Å**). Their QH association free energies are **−0.053 and +1.247 kcal/mol**, respectively, with the small imaginary modes noted above.

Experimentally, C leads E through 6 h (**54 versus 49%**), E leads by 2 points at 8 h (**59 versus 57%**), and C leads by 4 at 12 h (**69 versus 65%**). Static optimized structures, σ-holes, and single-basin association energies do not determine time-dependent active-catalyst concentrations, association or turnover barriers, deactivation, or experimental uncertainty. They therefore **do not resolve the crossing**. No kinetic model or unsupported causal assignment is supplied; the nonconverged E two-I-start optimization is not used as stationary-point evidence.

## Association table

All energies are kcal/mol; distances are Å. ΔE, ΔH, and ΔG are distinct quantities as defined above. B is absent because no validated bound B-Q complex was obtained.

| Complex / matched free components | ΔE electronic | ΔH RRHO | ΔG QH | Short I···N | Other I···N | Imaginary modes (cm⁻¹) |
|---|---:|---:|---:|---:|---:|---|
| A_Q / A + Q | -9.060 | -8.267 | -0.989 | 2.771 | 3.976 | none |
| C_Q / C0 + Q | -8.410 | -8.072 | -0.053 | 2.811 | 4.004 | [-1.12] |
| D_Q / D + Q | -8.525 | -7.746 | -0.492 | 2.788 | 3.825 | none |
| E_Q / E0 + Q | -6.820 | -6.382 | 1.247 | 2.752 | 6.605 | [-4.34] |

## Catalyst versus uncatalyzed control

All five catalysts exceed the control at all seven time points. For A/C/D/E, optimized I···N complexes and favorable electronic association energies support a halogen-bond-assisted initial-association contribution above the substantial background reaction. B's experimental acceleration is retained, but the present calculations do not validate a short-contact B complex and cannot quantify its binding. None of these results proves a complete catalytic cycle, a rate-determining step, an exclusive mechanism, or exact yields.

## Failures, exclusions, and retained evidence

- D analytic frequencies contained nonsensical values including −46,941,990,798.91 and −910,340.18 cm⁻¹; GoodVibes failed. Independent ORCA `NumFreq` replaced that invalid evidence. Native files: [`D_freq.out`](../outputs/thermo_inputs/D_freq.out), [`D_numfreq_freq.out`](../outputs/thermo_inputs/D_numfreq_freq.out), [`D_numfreq.inp`](../outputs/frequency_inputs/D_numfreq.inp).
- Multiwfn jobs for A, B, C0, C1, D, and E0 exited 59 after printing surfaces/extrema. Numerical σ-hole values inherit this limitation. Inputs, outputs, and settings are linked in `results.json` (`esp_*`, `esp_input_*`, `multiwfn_settings`).
- E two-I optimization `job_8645a22a37df4506b5a2afcef376b3a7` ended `partial_success`, `converged=false`, after 13900.07 s; no minimum is claimed ([status](../outputs/execution_jobs/job_8645a22a37df4506b5a2afcef376b3a7/status.json)).
- B-labeled `job_52ba8f5c972c4cf088ae9fa04de370a0` and its frequency job `job_1902eeccc1e1425caa6a1d0cd2b2280d` were A-derived and excluded. The [source audit](../outputs/execution_jobs/job_c043bc923fe04cf3b4f39188e823079b/outputs/native_contacts.json) and [corrected A/B audit](../outputs/execution_jobs/job_30112782f72a474cbcf59ed78959a080/outputs/correct_ab_audit.json) are retained.
- Cancelled `job_f18f619966ec4ad3b624840ea272b953`, `job_25a4385740bf47b4ab533631c94182da`, and nonconverged cancelled `job_81dabae852f1403bbf4381ac776e8d6d` are not evidence.

## Evidence map

The complete machine-readable result is [`results.json`](results.json). Its `artifacts` array gives relative paths and SHA-256 checksums for structures, native ORCA inputs/outputs, Multiwfn commands/outputs, analysis programs, execution diagnostics, and supplied observations. Principal analysis products:

- [Matched thermochemistry comparison](../outputs/execution_jobs/job_966c5bc000504646b0232b607d389967/outputs/thermochemistry_comparison.json)
- [Frequency and geometry manifest](../outputs/execution_jobs/job_d8c10967e7d4420ebffeaf2d4e814c03/outputs/thermo_and_geometry_manifest.json)
- [Geometric σ-hole assignment](../outputs/execution_jobs/job_cdc935e3017348258f28f7eb8f405e19/outputs/sigma_hole_analysis_complete.json)
- [Validated A-Q geometry](../outputs/dft_complex_geometries/A_bidentate.xyz), [C-Q](../outputs/dft_complex_geometries/C_mono.xyz), [D-Q](../outputs/dft_complex_geometries/D_mono.xyz), [E-Q](../outputs/dft_complex_geometries/E_mono.xyz)
- [Atom-map manifest](../outputs/model_manifest.json)
- [Supplied observations](../data/observations.json) and [conditions/identities](../data/system.json)
