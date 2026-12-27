The calculations support **molecule-dependent higher-triplet electronic opportunities for reaching S1**, conditional on population of those triplets and a spin-changing interaction. They do **not** support a common small-gap T1→S1 account at the ground-state geometries, or establish that any candidate is a fast or dominant pathway. Aromatic substitution introduces low local arene excitations and changes their mixing with the phenanthrimidazole framework. A universal assignment of all four S1 states as equally mixed local/charge-transfer states is not supported.

All energies below are vertical excitation energies in eV relative to the closed-shell S0 electronic state **at that molecule’s own common S0 geometry**. The complete neutral molecules were retained. These are isolated-molecule calculations, with no solvent, temperature-dependent population model, zero-point correction, excited-state relaxation, or condensed-phase model. The supplied THF measurement context was not used to calibrate the calculations.

| Molecule | Model | S1 / eV | f(S0→S1) | T1 / eV | S1−T1 / eV |
|---|---|---:|---:|---:|---:|
| Ph-mP | CAM-B3LYP TDA | 4.0918 | 0.8472 | 3.0198 | 1.0720 |
| Ph-mP | PBE0 TDA | 3.6956 | 0.9495 | 2.8425 | 0.8532 |
| Ph-mP | CAM-B3LYP full TDDFT | 3.9945 | 0.8186 | 2.5666 | 1.4279 |
| Na-mP | CAM-B3LYP TDA | 4.0971 | 0.8920 | 2.9435 | 1.1535 |
| Na-mP | PBE0 TDA | 3.6391 | 0.8471 | 2.8089 | 0.8302 |
| Na-mP | CAM-B3LYP full TDDFT | 4.0015 | 0.8625 | 2.4407 | 1.5608 |
| An-mP | CAM-B3LYP TDA | 3.7119 | 0.5341 | 2.1021 | 1.6098 |
| An-mP | PBE0 TDA | 3.2923 | 0.3156 | 2.0090 | 1.2833 |
| An-mP | CAM-B3LYP full TDDFT | 3.4729 | 0.3289 | 1.5189 | 1.9540 |
| Py-mP | CAM-B3LYP TDA | 3.8257 | 1.3985 | 2.3852 | 1.4405 |
| Py-mP | PBE0 TDA | 3.3056 | 0.8367 | 2.2756 | 1.0300 |
| Py-mP | CAM-B3LYP full TDDFT | 3.6827 | 1.0904 | 1.8094 | 1.8733 |

The gap is calculated as ΔE_ST = E_vert(S1) − E_vert(T1); it is not a thermal activation free energy. Every tested model gives a substantial positive gap. Thus the electronic evidence favors examining triplets already above T1 rather than assuming efficient thermal recovery from a relaxed T1 reservoir. No relaxed T1 energy or thermal accessibility was calculated.

![Lowest vertical states](images/lowest_states.png)

Spatial contributions use four chemically corresponding fragments: **A**, appended phenyl/naphthyl/anthryl/pyrenyl group; **B**, phenylene bridge; **C**, phenanthrimidazole framework; **D**, N-bound methylphenyl group. Hydrogens belong to their attached heavy-atom fragment. The exact supplied atom-map membership is preserved in the preparation mapping files. In ascending supplied heavy-atom IDs these are:

| Molecule | A | B | C | D |
|---|---|---|---|---|
| Ph-mP | 31–36 | 1–6 | 7–11, 19–30 | 12–18 |
| Na-mP | 1–10 | 11–16 | 17–21, 29–40 | 22–28 |
| An-mP | 1–14 | 15–20 | 21–25, 33–44 | 26–32 |
| Py-mP | 1–16 | 17–22 | 23–27, 35–46 | 28–34 |

For each response eigenvector, define

\[
D=\frac{S^{1/2}C_o(X+Y)C_v^\mathrm{T}S^{1/2}}
{\|S^{1/2}C_o(X+Y)C_v^\mathrm{T}S^{1/2}\|_F},\qquad
\Omega_{AB}=\sum_{\mu\in A,\nu\in B}|D_{\mu\nu}|^2.
\]

Here S is the AO overlap matrix, C_o/C_v are occupied/virtual MO coefficients, and Y=0 in TDA. Rows designate holes and columns electrons. The sixteen Ω entries sum to one; row and column sums give normalized hole and electron contributions. The triplet quantity is a spin-adapted **spatial amplitude**, not an electric-dipole transition density for a spin-forbidden optical transition. “Interfragment” below means Σ_A≠B Ω_AB, a partition-dependent measure, not an integer transferred charge. A-rest transfer includes only Ω_Aj+Ω_jA with j=B,C,D. NTOs and normalized singular-value weights are also retained in every state JSON. No arbitrary percentage threshold defines a pathway.

State correspondence at the identical geometry and basis uses the squared Frobenius overlap |Tr(D_iᵀD_j)|², together with fragment matrices and energy neighborhoods. This is a character diagnostic, **not SOC or an electronic coupling**. Full-response spatial amplitudes need not form an orthogonal set, so overlaps with several states are not additive probabilities.

The following CAM-B3LYP TDA contributions give a common comparison. “Local A/B/C/D” lists Ω_AA/Ω_BB/Ω_CC/Ω_DD. Values are fractions rounded independently. Complete matrices, hole/electron marginals, energies, oscillator strengths, and all computed neighbors are in the linked state files and [complete comparison table](../outputs/execution_jobs/job_94aa796f2e614c9484c0ca58478dda21/outputs/comparison/states.csv).

| Molecule/state | E / eV | Local A/B/C/D | Interfragment |
|---|---:|---|---:|
| Ph S1 | 4.0918 | .012 / .057 / .639 / .001 | .291 |
| Ph T1 | 3.0198 | .019 / .137 / .608 / .000 | .235 |
| Ph T7 | 4.1574 | .406 / .140 / .379 / .002 | .073 |
| Ph T8 | 4.2333 | .000 / .001 / .935 / .004 | .061 |
| Ph T9 | 4.4161 | .008 / .662 / .008 / .006 | .315 |
| Na S1 | 4.0971 | .044 / .055 / .600 / .001 | .300 |
| Na T1 | 2.9435 | .725 / .055 / .084 / .000 | .136 |
| Na T7 | 4.0299 | .056 / .090 / .770 / .017 | .067 |
| Na T8 | 4.1319 | .925 / .007 / .013 / .000 | .055 |
| Na T9 | 4.2348 | .000 / .001 / .937 / .005 | .058 |
| Na T10 | 4.3291 | .744 / .030 / .120 / .000 | .106 |
| An S1 | 3.7119 | .847 / .015 / .023 / .000 | .115 |
| An T1 | 2.1021 | .957 / .001 / .000 / .000 | .042 |
| An T4 | 3.5389 | .985 / .000 / .000 / .000 | .015 |
| An T5 | 3.7053 | .001 / .005 / .949 / .000 | .044 |
| An T6 | 3.7094 | .973 / .001 / .001 / .000 | .025 |
| An T7 | 3.8379 | .007 / .133 / .776 / .002 | .082 |
| An T8 | 3.8983 | .967 / .001 / .000 / .000 | .032 |
| Py S1 | 3.8257 | .490 / .054 / .116 / .001 | .339 |
| Py T1 | 2.3852 | .923 / .007 / .001 / .000 | .069 |
| Py T5 | 3.7017 | .019 / .005 / .930 / .000 | .045 |
| Py T6 | 3.7739 | .912 / .006 / .049 / .000 | .032 |
| Py T7 | 3.7919 | .687 / .025 / .221 / .001 | .067 |
| Py T8 | 3.8275 | .419 / .072 / .442 / .001 | .066 |
| Py T9 | 3.9763 | .040 / .003 / .089 / .775 | .093 |
| Py T10 | 3.9924 | .313 / .015 / .477 / .119 | .077 |

**Ph-mP.** S1 is bright and predominantly framework-local, with appreciable interfragment redistribution. T1 occupies much of the same framework/bridge region but lies far below S1. A more relevant higher-triplet candidate is the framework-local T8, 0.1415 eV above S1. Its lower neighbor T7 is distributed over local A/B/C excitations and its upper neighbor T9 is bridge-local; these neighbors identify a distinct framework state rather than an energy-selected label. T8 retains its character in full TDDFT (overlap 0.995), remaining T8 at 4.1659 eV, 0.1713 eV above S1, with Ω_CC=.942. Its PBE0 counterpart is principally T7 (overlap .784), at 3.9465 eV. This supports a conditional higher-framework-triplet→mixed-framework-singlet account. The closer TDA T6 at 3.9835 eV is instead mainly D-local (.852), with S1 spatial overlap .0031; its proximity is not comparable evidence for that account. S2 provides a neighboring framework singlet: 4.2808 eV, f=.3344 in TDA and 4.2003 eV, f=.1505 in full TDDFT. Neither its existence nor T8 alignment establishes spin conversion or competition with triplet internal conversion.

**Na-mP.** Naphthyl substitution introduces a low arene-local T1 while S1 remains largely associated with the common framework in CAM-B3LYP. The framework-local T9, 0.1378 eV above S1, is the closest analogue of the Ph framework channel. Its character maps to full-TDDFT **T10**, not T9 (overlap .995), at 4.1672 eV, 0.1657 eV above S1, Ω_CC=.945. TDA T7 provides another framework-dominated neighbor below S1, whereas T8 and T10 are predominantly naphthyl-local. In full TDDFT two arene-local neighbors occur at 4.0478 and 4.0882 eV below the framework T10. Thus the nearly resonant arene state and the framework channel are physically distinct. PBE0 spreads the TDA T9 character mainly into T8 and neighboring states; PBE0 T8 is 3.9501 eV, 0.3110 eV above its S1. S2 remains a nearby mostly framework singlet (TDA 4.2750 eV, f=.3160; full response 4.1969 eV, f=.1462). A higher-triplet route involving framework excitation is electronically possible, while the low naphthyl triplet creates a distinct lower-energy destination. Population transfer between them and any preference are uncomputed.

**An-mP.** CAM-B3LYP S1 and T1 are predominantly anthryl-local; this differs from the Ph/Na framework account. TDA T6 is anthryl-local and only 0.0025 eV below S1, with anthryl-local T4 below and T8 above, interleaved with framework-local T5/T7. T6 maps to full-response **T7** (overlap .987), at 3.6462 eV, now **0.1732 eV above** S1; the millielectronvolt coincidence therefore does not survive the response test. The nearest full-response T5, at 3.4448 eV, is D-local (.934), not this anthryl excitation. The anthryl-local higher-triplet family supplies candidate local-triplet→local-singlet connections, but its amplitude overlap with S1 is almost zero: common fragment location does not mean an identical configuration or demonstrate SOC. A universal strong charge-transfer-mediated S1 account is particularly insecure here. PBE0 mixes the CAM anthryl S1 character across S1 and S2 (overlaps .484 and .476), with substantial interfragment weights .706 and .430. PBE0 also places a mixed framework/transfer T3 at 3.2822 eV near S1=3.2923 eV. This is a model-dependent alternative, not the same state as CAM T6. The neighboring CAM singlets explicitly distinguish a second anthryl-local excitation (S2=4.0936 eV, f<.0001) from framework-local S3 (4.1555 eV, f=.2724).

**Py-mP.** T1 is pyrenyl-local, while S1 mixes pyrenyl-local excitation, framework participation, and interfragment redistribution, with strong absorption. The TDA T6–T8 neighborhood spans a pyrenyl-local state and states with local excitation on both A and C, within −0.0518 to +0.0018 eV of S1. Framework-local T5 and D-rich T9 bracket this neighborhood. In full TDDFT the physical character is redistributed: TDA T6 chiefly maps to T5 (overlap .730), and TDA T7/T8 map substantially into full-response T8/T9. Those latter states bracket S1 at 3.6518 and 3.7180 eV, offsets −0.0309 and +0.0354 eV. Their interfragment fractions (.050 each) are smaller than S1’s .270; a mixture of *local excitations on two fragments* must not be mislabeled as a charge-transfer excitation. This gives an electronically plausible higher-triplet neighborhood connecting to mixed S1, conditional on spin mixing. S1–candidate amplitude overlaps remain small, and the individual triplet identities mix under PBE0, so no unique gateway or fastest route is assigned. The next singlet is predominantly pyrenyl-local and weak: TDA S2=3.9734 eV, f=.0169; full response S2=3.9125 eV, f=.0045.

These accounts describe possible **hot-triplet** connections, meaning triplets populated above T1 before complete triplet relaxation. They do not imply that T1 spontaneously climbs to those states. Spin-free calculations cannot establish a spin-changing transition; spatial overlap is neither its matrix element nor a rate. Even a local/charge-transfer character contrast is only a reason to investigate coupling, not proof of it. No claim is made that the higher-triplet channels defeat internal conversion to T1, and no singlet-internal-conversion trajectory is inferred from the vertical ladder.

**The structural relationship is broader than a list of state labels.** The normalized appended-arene LUMO populations, obtained from the saved MO coefficients rather than inferred from excitation labels, are .185, .479, .947, .838 for Ph, Na, An, Py with CAM-B3LYP; PBE0 gives .195, .497, .947, .824. The HOMO is largely framework-local in Ph/Na but has appreciable arene participation in An/Py. Larger appended π systems therefore introduce arene frontier orbitals and low local excited configurations that compete and mix with the common framework. This accounts for the relocation of T1 and the changes in S1. It is not an assignment of S1 to a single HOMO→LUMO promotion.

The appended-arene/bridge plane angles are 38.3°, 55.3°, 71.1°, and 53.9° respectively; the bridge/framework angles remain 31.5–33.7°. Anthryl substitution combines low arene excitations with the largest twist, consistent with its strongly local CAM S1, whereas pyrenyl substitution permits greater mixed participation. These are correlations within four optimized structures, not an isolated torsion scan proving causality. The evidence supports **orbital participation, energy detuning, and geometry-dependent mixing** as the structural explanation. Ring count alone does not determine the amount of charge transfer. For example, the CAM TDA S1 interfragment fractions are .291, .300, .115, .339, while PBE0 gives .561, .678, .706, .762. Exact percentages, the close Ph/Na ordering, and fine An/Py energy or pathway rankings are not robust. The separation of the larger-arene S1 energies from Ph/Na, low arene-local triplets, and model-sensitive mixing are the defensible general relationships.

![Normalized S1 spatial contributions](images/S1_spatial_contributions.png)

The dependency-ordered workflow was graph validation and conformer screening, S0 geometry refinement, state/spatial screening, functional and response validation, then state matching and reporting. RDKit 2025.09.5 ETKDGv3 requested 24 conformers per molecule with seed 20261202 and 0.3 Å RMS pruning, followed by MMFF94s minimization (2000 iterations). It retained 6/10/5/11 conformers for Ph/Na/An/Py and selected the lowest converged MMFF candidate. ORCA 6.1.1 independently optimized each neutral singlet using **r2SCAN-3c, TightSCF, TightOpt**, 12 cores, 3000 MB per process, maximum 300 SCF and 200 geometry iterations. All optimizations converged and preserved the supplied connectivity; final RMS gradients were below 8.3×10⁻⁶ Eh/bohr. These are locally optimized reference structures, not proven global minima or frequency-certified minima.

PySCF 2.13.1 supplied restricted neutral-singlet references and spin-adapted singlet/triplet response, **def2-SVP**, density fitting with **def2-universal-jkfit**, numerical grid level 3, SCF energy tolerance 10⁻⁹ Eh, and no frozen-orbital approximation. CAM-B3LYP and PBE0 TDA used six singlets and ten triplets, with 10⁻⁶ response residual tolerance. The retained full CAM-B3LYP TDDFT validation uses the two lowest singlets and twelve triplets, 10⁻⁵ tolerance and independently evaluated response residuals below that tolerance. Initial broader full-response attempts were not substituted for these converged results. All final energies and oscillator strengths agree with the native printed responses to their printed precision; normalization, geometry hashes, charge/spin, and state convergence were checked by [compare.py](../code/compare.py). Length-gauge oscillator strengths are dimensionless. No temperature enters these vertical calculations.

Several full-response attempts failed at tighter residual thresholds or exceeded their managed memory reservations. One initial-guess call had an API error. Saved vectors were used only as guesses for subsequent managed calculations, followed by renewed convergence and explicit residual checks. Later memory-bounded jobs reduced thread counts and increased reservations; no failed result supplies a final quantitative claim. The ignored `max_space` attribute in the initial PySCF scripts did not control eigenspace size; retained recovery scripts instead explicitly limited solver memory. Module-probe timeouts, a rejected incomplete input declaration, and one wait-service stale-timing error occurred before calculation or during supervision and did not establish scientific failure or success. Native logs, failed attempts, staged programs and collections remain available and are separately recorded in `results.json`.

The final evidence is reproducible from [the analysis manifest](../code/final_manifest.json), [state comparison and matches](../outputs/execution_jobs/job_94aa796f2e614c9484c0ca58478dda21/outputs/comparison.json), [readable complete tables](../outputs/execution_jobs/job_94aa796f2e614c9484c0ca58478dda21/outputs/comparison/comparison.txt), and [frontier populations](../outputs/execution_jobs/job_f7e4f5e6d8ac4901b67c5f56ddd235f8/outputs/frontier.json). Each electronic job retains `outputs/electronic/pyscf.log`, `response.npz` (S, C, MO energies/occupations, X/Y, normalized D), `ground.chk`, the input geometry, and its exact staged program. Primary state files are:

| Molecule | CAM-B3LYP TDA | PBE0 TDA | Full CAM-B3LYP TDDFT |
|---|---|---|---|
| Ph-mP | [states](../outputs/execution_jobs/job_ebb0b78c99d14f05bb96204635eeea29/outputs/states.json) | [states](../outputs/execution_jobs/job_52f4419f52154354afbbb09f5693da82/outputs/states.json) | [states](../outputs/execution_jobs/job_148050a1215649e0998cbccf3088f586/outputs/states.json) |
| Na-mP | [states](../outputs/execution_jobs/job_b03a8bf1b5084d51a8738fe274b5e75c/outputs/states.json) | [states](../outputs/execution_jobs/job_c7131abe35424900a12feefb4181ef1f/outputs/states.json) | [states](../outputs/execution_jobs/job_4ba61e93bd7f474cad11ef4cbf367beb/outputs/states.json) |
| An-mP | [states](../outputs/execution_jobs/job_71409e61576e4dc8b50906f48658dc00/outputs/states.json) | [states](../outputs/execution_jobs/job_24e4d19f463348f78a701af1d3dea1c2/outputs/states.json) | [states](../outputs/execution_jobs/job_cab9595fc32645fe9f76b6d16acc2222/outputs/states.json) |
| Py-mP | [states](../outputs/execution_jobs/job_0f083cac3f3148c081fcec9b14afd792/outputs/states.json) | [states](../outputs/execution_jobs/job_07858f6412ff45cab99313ff99ca69c1/outputs/states.json) | [states](../outputs/execution_jobs/job_7b4f9abe811e48c39344408ae3fe0037/outputs/states.json) |

Remaining uncertainty concerns basis-set/diffuse-function completeness, functional dependence, singly excited adiabatic response approximations, and conformational sampling. No higher-level correlated or multireference validation was performed. The full-response shifts, especially for T1, are reported rather than hidden as a numerical uncertainty bar. Couplings, crossing geometries, vibronic effects, excited-state relaxation and populations would be required to turn these electronic opportunities into kinetic predictions; they are outside this task. The isolated vertical evidence does not predict solution spectra, device efficiencies, quantum yields, or measured RISC/ISC rates.
