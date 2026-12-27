**Molecular electronic evidence and rubrene compatibility**

Cy2 has appreciably more selenium participation in its low-lying excited states than Cy1 has iodine participation, and it has the smallest matched S1–T1 separation. Together these provide a molecular rationale consistent with its larger supplied triplet yield. A simple atomic-number explanation is inadequate, and a smallest-S1–T2-gap explanation fails this calculation. The electronic evidence supports a qualitative mechanism hypothesis, not a calculated ISC rate.

All three computed electronic triplet gaps exceed rubrene’s under every tested matched definition. The primary donor-minus-rubrene margins are **+0.067 eV (IR780), +0.065 eV (Cy1), and +0.110 eV (Cy2)**. Cy2 has the largest margin. These are positive within the tested models, but only conditional evidence of physical solution compatibility: the differential donor/acceptor error has not been bounded.

**Identity, geometry and computational sequence**

The complete supplied cations IR780 (C36H44ClN2+, charge +1), Cy1 (C34H38ClI2N2+, +1), Cy2 (C27H29N2O2Se2+, +1), and neutral rubrene (C42H28, charge 0) were used without counterions. XYZ rows follow ascending input atom_id, including every hydrogen. RDKit 2025.09.5 parsed the mapped SMILES with explicit hydrogens; graph connectivity and charge were checked against the atom tables. ETKDGv3 used seed 91427, enforced specified stereochemistry, four attempted conformers per molecule, and 0.5 Å pruning. This retained 4 IR780, 3 Cy1, 3 Cy2, and 1 rubrene geometries. GFN2-xTB 6.7.1 tight optimizations in ALPB chloroform selected conformers 3, 0, 2, and 0, respectively. All screened structures retained the specified E/Z relations. Omission of stereo from the atom tables was not interpreted as permission to change the mapped SMILES.

The selected structures independently seeded S0 (RKS, multiplicity 1) and T1 (UKS, multiplicity 3) PBE0-D3BJ/def2-SVP optimizations in SMD chloroform, followed by analytic Hessians. ORCA 6.1.1 used RIJCOSX, def2/J, TightSCF, DEFGRID3, Opt TightOpt, MaxIter 300 for SCF and 250 for geometry. Primary jobs used 6 cores; later independent single points used 6 or 12 as capacity allowed, never exceeding 48 reserved cores. The def2 iodine potential replaces 28 core electrons and incorporates scalar relativistic effects; primary Se is all-electron nonrelativistic. A matched all-electron scalar-ZORA/ZORA-def2-SVP/SARC-J test on Cy2 and rubrene checks this approximation. SOC itself was not calculated.

The primary optimized structures were reused for five singlet and five triplet response roots, full transition-matrix analysis, alternate-basis/functional single points, and vertical UKS correspondence checks. All numerical parsing, state analysis, geometry checks and figures ran as managed Python jobs in the explicit core runtime. No experimental yields were fitted. Electronic energies have no temperature; unscaled harmonic ZPE is reported separately. Native 298.15 K thermochemistry was not used for the electronic or 0–0 comparisons.

These are verified **local minima**, not a proof of global conformational minima. The small initial search and xTB ranking cannot establish a solution conformer ensemble.

The final geometry audit found no negative internal frequencies, preserved all specified E/Z bonds, and verified every supplied bond length against covalent-radius sums (ratios approximately 0.899–1.034). The eight structures have the expected 3N frequency entries, including six zero rigid-body modes:

| Molecule | State | Atoms | Lowest internal mode (cm⁻¹) | 〈S²〉 |
| --- | --- | --- | --- | --- |
| IR780 | S0 | 83 | 9.72 | restricted singlet |
| Cy1 | S0 | 77 | 10.86 | restricted singlet |
| Cy2 | S0 | 62 | 10.76 | restricted singlet |
| rubrene | S0 | 70 | 20.47 | restricted singlet |
| Cy2 | T1 | 62 | 9.69 | 2.008034 |
| rubrene | T1 | 70 | 20.40 | 2.038326 |
| IR780 | T1 | 83 | 10.86 | 2.012081 |
| Cy1 | T1 | 77 | 9.82 | 2.012060 |


**State-resolved vertical diagram**

Each column below has its own S0 electronic energy set to **0 eV at that molecule’s S0 minimum**. Values are PBE0/def2-SVP TDA excitation energies with nonequilibrium LR-CPCM response on the SMD ground state. They are neither relaxed triplet gaps nor experimental absorption maxima. D3BJ is identical for states at a fixed geometry and cancels in these vertical gaps.

| State / separation (eV) | IR780 | Cy1 | Cy2 |
| --- | --- | --- | --- |
| T2 | 2.309 | 2.251 | 2.300 |
| S1 | 2.169 | 2.111 | 2.078 |
| T1 | 1.081 | 1.078 | 1.147 |
| S0 | 0.000 | 0.000 | 0.000 |
| S1 − T1 | 1.088 | 1.033 | 0.931 |
| T2 − S1 | 0.139 | 0.140 | 0.221 |


S1 and T1 are predominantly the same HOMO→LUMO valence excitation in each sensitizer; T2 is predominantly HOMO−1→LUMO, with additional occupied-orbital mixing. The primary canonical weights for S1/T1 are about 95/98% for IR780, 95/97% for Cy1 and 96/98% for Cy2. Leading NTO weights independently reconstructed from the complete printed TDA matrix are:

| Molecule | S1 | T1 | T2 |
| --- | --- | --- | --- |
| IR780 | 0.9639 | 0.9920 | 0.9117 |
| Cy1 | 0.9638 | 0.9920 | 0.9290 |
| Cy2 | 0.9680 | 0.9919 | 0.9035 |

The labels designate the lowest roots in each multiplicity, not a common native integer across programs/options. In the combined TDA outputs the first triplet is printed as state 6; full TDDFT restarts triplet numbering at 1. Orbital compositions support the correspondence across TDA and full response. The valence/conjugated-framework interpretation is based on these orbital compositions and atom-resolved populations; no pure nπ*/ππ* selection rule or SOC magnitude is inferred from an element label alone.

Full TDDFT and scalar relativity provide explicit diagram sensitivity, at the same geometries:

| Molecule | Response model | S1 (eV) | T1 (eV) | T2 (eV) | T2 − S1 (eV) |
| --- | --- | --- | --- | --- | --- |
| IR780 | rpa | 1.964 | 0.940 | 2.174 | 0.210 |
| Cy1 | rpa | 1.924 | 0.938 | 2.121 | 0.197 |
| Cy2 | rpa | 1.926 | 1.045 | 2.195 | 0.269 |
| Cy2 | zora_tda | 2.079 | 1.148 | 2.298 | 0.220 |

TDA and full TDDFT both give Cy2 the smallest S1−T1 gap but the **largest** T2−S1 gap. Therefore a closer T2 alone cannot explain its higher triplet yield. T2 remains a potentially relevant nearby triplet manifold, but access from a relaxed S1, vibronic coupling and the ISC pathway are uncomputed. The ZORA check shifts Cy2’s three vertical gaps by less than 0.002 eV here, which tests scalar energy sensitivity only.

**Spatial electronic evidence and explanatory reach**

The table gives the fraction of the normalized hole or electron distribution located on the named element, summed across its atoms. Lowdin symmetric AO orthogonalization was applied to the full TDA hole XXᵀ and electron XᵀX densities, retaining interference terms. Printed amplitudes recover >0.9999 of the norm; CᵀSC differs from the identity by less than 2×10⁻¹³. Percentages are not spin–orbit coupling strengths.

| Molecule / element | S1 hole / electron (%) | T1 hole / electron (%) | T2 hole / electron (%) |
| --- | --- | --- | --- |
| IR780 / Cl | 0.07 / 1.60 | 0.04 / 1.76 | 4.17 / 1.61 |
| Cy1 / I | 5.82 / 0.94 | 1.35 / 0.55 | 8.31 / 0.65 |
| Cy2 / Se | 16.87 / 10.68 | 12.57 / 10.34 | 17.81 / 10.45 |


IR780 and Cy1 have very similar frontier-state energies and small heavy-element participation in T1, whereas Cy2’s selenium is appreciably involved in both occupied and accepting components of S1, T1 and T2. Cy1’s iodine contribution is **not zero**, especially in the T2 hole; it is simply much smaller on the accepting side than selenium’s. Cy1 also contains chlorine: its S1/T1/T2 chlorine hole fractions are 0.067/0.037/3.668%, and electron fractions 1.609/1.776/1.654%. Complete C/H/N/O/Cl/I/Se and per-atom values are retained in the state-analysis files.

The separately relaxed UKS triplets give corroborating spin evidence: total Lowdin spin on Cl in IR780 is 0.00620, on I in Cy1 0.01846, and on Se in Cy2 0.25590 (total spin population ≈2 for each molecule). This is consistent with stronger selenium involvement, not an absolute ISC calculation. The following checks connect the response-state assignment to the UKS triplet being relaxed:

| Molecule | Vertical ΔSCF T1 (eV) | UKS triplet relaxation (eV) | Spin cosine: vertical / relaxed | Cosine: TDA density / vertical spin |
| --- | --- | --- | --- | --- |
| IR780 | 1.064 | 0.026 | 0.9996 | 0.9772 |
| Cy1 | 1.060 | 0.024 | 0.9996 | 0.9773 |
| Cy2 | 1.138 | 0.058 | 0.9990 | 0.9887 |

These spatial similarities support following the same low-lying triplet character through relaxation. They are population-vector comparisons, not wavefunction overlaps or rigorous proofs of a unique electronic solution. Vertical ΔSCF uses equilibrium state-specific solvent and orbital relaxation, unlike nonequilibrium linear response, so the small differences must not be mislabeled as a geometry relaxation energy.

The supplied yields (7%, 9%, 23%) establish the observation to explain, not computed targets. A plausible molecular interpretation is that Cy2’s framework places selenium in the relevant electronic distributions, giving heavy-atom-mediated spin mixing a better opportunity, together with a smaller S1−T1 separation. IR780/Cy1 have similar energetics and much less corresponding heavy-element participation, consistent with their smaller and closer yields. This does **not** establish an ISC rate, explain the exact 7→9% increment, or distinguish all competing nonradiative channels. Selenium has lower atomic number than iodine, so atomic identity alone cannot justify the ordering. Because the frameworks, substituents and conjugation differ, none of these comparisons isolates an otherwise identical I→Se substitution.

**Separately relaxed electronic triplet gaps**

ΔE_ad^el = [E(T1,R_T1) − E(S0,R_S0)] × 27.211386245988 eV/Eh. Both endpoints use identical charge, electronic model and equilibrium SMD chloroform treatment; no counterion is present. Absolute primary endpoint energies are:

| Molecule | E(S0) (Eh) | E(T1) (Eh) | ΔE_ad electronic (eV) | ΔZPE (eV) | Harmonic 0–0 (eV) |
| --- | --- | --- | --- | --- | --- |
| IR780 | -1964.903378003370 | -1964.865231234747 | 1.038026 | -0.054300 | 0.983727 |
| Cy1 | -2480.646951011804 | -2480.608875994950 | 1.036074 | -0.051729 | 0.984345 |
| Cy2 | -6105.709550988789 | -6105.669831607395 | 1.080819 | -0.038894 | 1.041925 |
| rubrene | -1614.464565460447 | -1614.428885539485 | 0.970900 | -0.059923 | 0.910977 |

The electronic numbers are the requested primary results. The harmonic 0–0 values are supplementary convention checks, not replacements. No thermal Gibbs-energy correction has been added. Raw absolute ZPE values and all frequencies are retained in the endpoint summary and native outputs.

**Matched donor–rubrene comparison and sensitivity**

For D = IR780, Cy1 or Cy2, the transfer bookkeeping is D(T1) + rubrene(S0) → D(S0) + rubrene(T1). Define M_D = ΔE_ad(D) − ΔE_ad(rubrene); the electronic reaction energy is **−M_D**. A positive M_D is energetically downhill for relaxed triplet transfer in this molecular model.

| Model / convention | Rubrene gap (eV) | IR780 gap / margin (eV) | Cy1 gap / margin (eV) | Cy2 gap / margin (eV) |
| --- | --- | --- | --- | --- |
| pbe0svp | 0.970900 | 1.038026 / +0.067126 | 1.036074 / +0.065174 | 1.080819 / +0.109919 |
| pbe0tz | 0.976275 | 1.040682 / +0.064407 | 1.040114 / +0.063839 | 1.091386 / +0.115111 |
| b3lyptz | 1.016289 | 1.048210 / +0.031921 | 1.045118 / +0.028829 | 1.089058 / +0.072769 |
| pbe0zora | 0.971793 | not calculated | not calculated | 1.082794 / +0.111001 |
| Primary harmonic 0–0 | 0.910977 | 0.983727 / +0.072750 | 0.984345 / +0.073368 | 1.041925 / +0.130948 |


The TZVP and B3LYP rows evaluate both independently relaxed primary geometries and therefore measure model sensitivity; they are not claimed to be separately reoptimized alternate-method adiabatic gaps. The ZORA row is matched for Cy2 and rubrene. Explicit primary arithmetic is 1.038026−0.970900 = +0.067126 eV, 1.036074−0.970900 = +0.065174 eV, and 1.080819−0.970900 = +0.109919 eV.

The electronic sensitivity intervals are **+0.032 to +0.067 eV for IR780**, **+0.029 to +0.065 eV for Cy1**, and **+0.073 to +0.115 eV for Cy2**. These intervals have positive lower endpoints, but they are not total error bars. Changing from primary PBE0/SVP to B3LYP/TZVP raises the donor gaps by about 0.010, 0.009 and 0.008 eV while raising rubrene by about 0.045 eV: the acceptor shift is plainly different, shrinking every margin. Thus cancellation is not assumed.

For **IR780**, only about 0.032 eV of adverse differential error would reverse the smallest tested margin. Its compatibility is conditional, not physically resolved. **Cy1** is even more marginal at about 0.029 eV and is also conditional. **Cy2** retains the largest buffer, at least about 0.073 eV among these tests; this is stronger and numerically resolved within the tested family, but still conditional as a statement about actual solution energetics because no independent bound excludes a larger differential functional, geometry or solvation error. The tiny IR780/Cy1 ordering is not meaningful beyond the model; even their primary 0–0 ordering reverses while both signs remain positive. Cy2’s larger margin persists across these conventions.

The comparison establishes molecular energetic plausibility for sensitizing rubrene, not that transfer occurs, its rate, encounter geometry, Dexter coupling, or its yield. The experimental 10 μM dye/1.5 mM rubrene, argon-saturated chloroform conditions are context, not explicit mixture simulations. Emission near 557 nm under 830 nm excitation does not independently establish this pathway. Cy3, films, a full upconversion mechanism and efficiency predictions are outside these results.

**Evidence locations and reproducibility**

The machine-readable report lists every quantity with its method, charge/state/reference definition, native execution identifiers and artifact SHA256. Important managed analyses are [geometry builder](../code/build_conformers.py), [screen/stereo selection](../code/select_screen.py), [full transition-density analysis](../code/analyze_states.py), [endpoint arithmetic](../code/analyze_endpoints.py), [vertical reference analysis](../code/summarize_vertical.py) and [final identity/state/minimum audit](../code/evidence_digest.py).

| Molecule | S0 native input/output/structure | T1 native input/output/structure |
| --- | --- | --- |
| IR780 | [input](../outputs/execution_jobs/job_5f7701d2bd50429ba6544c4e32c88915/calc.inp); [output](../outputs/execution_jobs/job_5f7701d2bd50429ba6544c4e32c88915/stdout.log); [geometry](../outputs/execution_jobs/job_5f7701d2bd50429ba6544c4e32c88915/calc.xyz); [Hessian](../outputs/execution_jobs/job_5f7701d2bd50429ba6544c4e32c88915/calc.hess) | [input](../outputs/execution_jobs/job_4299b19d910940bfaaeede52957fe680/calc.inp); [output](../outputs/execution_jobs/job_4299b19d910940bfaaeede52957fe680/stdout.log); [geometry](../outputs/execution_jobs/job_4299b19d910940bfaaeede52957fe680/calc.xyz); [Hessian](../outputs/execution_jobs/job_4299b19d910940bfaaeede52957fe680/calc.hess) |
| Cy1 | [input](../outputs/execution_jobs/job_49879accedbe4adebde592aae62b309e/calc.inp); [output](../outputs/execution_jobs/job_49879accedbe4adebde592aae62b309e/stdout.log); [geometry](../outputs/execution_jobs/job_49879accedbe4adebde592aae62b309e/calc.xyz); [Hessian](../outputs/execution_jobs/job_49879accedbe4adebde592aae62b309e/calc.hess) | [input](../outputs/execution_jobs/job_b8ac3a1fef434a30ab522577517b734d/calc.inp); [output](../outputs/execution_jobs/job_b8ac3a1fef434a30ab522577517b734d/stdout.log); [geometry](../outputs/execution_jobs/job_b8ac3a1fef434a30ab522577517b734d/calc.xyz); [Hessian](../outputs/execution_jobs/job_b8ac3a1fef434a30ab522577517b734d/calc.hess) |
| Cy2 | [input](../outputs/execution_jobs/job_de7e44a3cfb441e7ab2be3070dcd77d8/calc.inp); [output](../outputs/execution_jobs/job_de7e44a3cfb441e7ab2be3070dcd77d8/stdout.log); [geometry](../outputs/execution_jobs/job_de7e44a3cfb441e7ab2be3070dcd77d8/calc.xyz); [Hessian](../outputs/execution_jobs/job_de7e44a3cfb441e7ab2be3070dcd77d8/calc.hess) | [input](../outputs/execution_jobs/job_1d641c2be7784f9ebcb89b1a6e063db2/calc.inp); [output](../outputs/execution_jobs/job_1d641c2be7784f9ebcb89b1a6e063db2/stdout.log); [geometry](../outputs/execution_jobs/job_1d641c2be7784f9ebcb89b1a6e063db2/calc.xyz); [Hessian](../outputs/execution_jobs/job_1d641c2be7784f9ebcb89b1a6e063db2/calc.hess) |
| rubrene | [input](../outputs/execution_jobs/job_7f9ac0ea2b8543f9b93a88760d07a69f/calc.inp); [output](../outputs/execution_jobs/job_7f9ac0ea2b8543f9b93a88760d07a69f/stdout.log); [geometry](../outputs/execution_jobs/job_7f9ac0ea2b8543f9b93a88760d07a69f/calc.xyz); [Hessian](../outputs/execution_jobs/job_7f9ac0ea2b8543f9b93a88760d07a69f/calc.hess) | [input](../outputs/execution_jobs/job_cffff16a8e914aeea545451f41b5075f/calc.inp); [output](../outputs/execution_jobs/job_cffff16a8e914aeea545451f41b5075f/stdout.log); [geometry](../outputs/execution_jobs/job_cffff16a8e914aeea545451f41b5075f/calc.xyz); [Hessian](../outputs/execution_jobs/job_cffff16a8e914aeea545451f41b5075f/calc.hess) |


| Evidence | Reproducible artifact |
| --- | --- |
| Final endpoint energies, frequencies, spin populations | [endpoint summary](../outputs/execution_jobs/job_67b5dd2e56a046f0917d46ba3c5bc5ad/outputs/endpoint_summary.json) |
| Vertical diagrams and model sensitivity | [vertical summary](../outputs/execution_jobs/job_6c7d6c838cff4dec8fb44e80856b880c/outputs/vertical_summary.json) |
| Validation and spatial comparison | [evidence digest](../outputs/execution_jobs/job_8bc0601cdaca4f679abdaf97f6cd6ffe/outputs/evidence_digest.json) |
| Native-job inventory including failed attempts | [provenance inventory](../outputs/report_provenance.json) |


| Molecule | Vertical native calculation | Atom-resolved states | S1 hole map / electron map |
| --- | --- | --- | --- |
| IR780 | [native TDA output](../outputs/execution_jobs/job_1a92796c93df4d669ce2dc9957411e9d/stdout.log) | [full populations and NTO weights](../outputs/execution_jobs/job_8103fbd4c1cb4a0e944c642231e9e73a/outputs/IR780_states.json) | [hole](../outputs/execution_jobs/job_f140b6afe82c455d82ccc2a0e4d45657/outputs/participation/IR780_S1_hole.svg) / [electron](../outputs/execution_jobs/job_f140b6afe82c455d82ccc2a0e4d45657/outputs/participation/IR780_S1_electron.svg) |
| Cy1 | [native TDA output](../outputs/execution_jobs/job_10984d4c74774535bfdbb14813fda6fc/stdout.log) | [full populations and NTO weights](../outputs/execution_jobs/job_cd11fed75a24454a83726d3b338b1ab9/outputs/Cy1_states.json) | [hole](../outputs/execution_jobs/job_91910b6ddf8c463ca9a6ee824f505093/outputs/participation/Cy1_S1_hole.svg) / [electron](../outputs/execution_jobs/job_91910b6ddf8c463ca9a6ee824f505093/outputs/participation/Cy1_S1_electron.svg) |
| Cy2 | [native TDA output](../outputs/execution_jobs/job_69c04504fac64f53b292edb5eeec1f81/stdout.log) | [full populations and NTO weights](../outputs/execution_jobs/job_a2883f0aaa8f406f9c9059e597a0c0e0/outputs/Cy2_states.json) | [hole](../outputs/execution_jobs/job_d99b4663b804484eb26f79566f3be39e/outputs/participation/Cy2_S1_hole.svg) / [electron](../outputs/execution_jobs/job_d99b4663b804484eb26f79566f3be39e/outputs/participation/Cy2_S1_electron.svg) |

The maps display atom populations on the molecular graph, not real-space orbital isosurfaces. Equivalent T1 and T2 maps are in the same directories. The source GBW, overlap JSON, TDA coefficients and input decks remain in their native execution directories.

Three native runs had MPI finalization errors despite process exit code zero: Cy1’s initial triplet optimization, rubrene’s B3LYP/TZVP S0 single point, and Cy2’s B3LYP/TZVP T1 single point. None was accepted as a final endpoint. Clean restarts are explicitly recorded. A Cy2 NTO-index trial did not generate triplet NTO files; full transition coefficients and matched orbital exports were then used to reconstruct all three states consistently, with the S1 leading weight agreeing with native NTO output. The first vertical-summary analysis misidentified the TD footer as the ground reference; the final version explicitly uses SCF total plus dispersion. Excitation gaps were unchanged, and the superseded summary is not used.

All required molecular quantities and comparisons are now available. Remaining limitations are physical-model limitations rather than missing requested calculations: finite conformer sampling, approximate electronic correlation, scalar rather than spin–orbit treatment, continuum solvent, no absolute kinetic evidence, and no calibrated total differential-error bound. Passing the output schema validates reporting format only.
