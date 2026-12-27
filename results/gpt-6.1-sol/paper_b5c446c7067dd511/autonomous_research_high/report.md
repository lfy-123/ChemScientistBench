Triplet excitation can be connected to S1 through **candidate upper-triplet manifolds**, conditional on those states being populated and on a spin-changing interaction. The calculations establish their energies and excitation character; they do not demonstrate population transfer. A near-degenerate T1/S1 pair does not explain these molecules at the chosen S0 geometries: the refined vertical S1−T1 gaps are **1.025 eV (Ph-mP), 1.092 eV (Na-mP), 1.519 eV (An-mP), and 1.372 eV (Py-mP)**. Several higher triplets instead lie close to S1, but their physical identities differ markedly.

Aromatic substitution changes which part of the molecule carries the excitation. Ph-mP and Na-mP have predominantly phenanthrimidazole/bridge S1 excitations in CAM-B3LYP; An-mP has an anthracenyl-dominated S1; Py-mP has a bright S1 distributed over pyrenyl, bridge and phenanthrimidazole regions. The fused aryl groups also introduce low local triplets. This supplies a structural explanation for changing state alignment and excitation character, without establishing a universal charge-transfer ordering or a fastest spin-flip pathway. The An-mP singlet assignment is particularly sensitive to the functional.

All results concern the **complete neutral isolated molecules**: Ph-mP C34H24N2, Na-mP C38H26N2, An-mP C42H28N2 and Py-mP C44H28N2. Each molecule has its own common S0 reference geometry, reused unchanged for all three response models. The energy reference is

\[
E_i^{\mathrm{vert}}=E_i(R_{S0})-E_{S0}(R_{S0}),\qquad
\Delta_{ST}^{\mathrm{vert}}=E_{S1}^{\mathrm{vert}}-E_{T1}^{\mathrm{vert}}.
\]

These are electronic vertical quantities, without a temperature correction. They are not relaxed excitation energies, emission maxima, adiabatic gaps, or measurements in THF. The supplied THF concentration is measurement context only.

The dependency-ordered investigation used RDKit 2025.09.5 ETKDGv3 embedding (32 conformers, seed 20261202), MMFF94s screening and two independent S0 geometry optimizations per molecule with ORCA 6.1.1 **r2SCAN-3c/TightSCF/TightOpt**. Every supplied atom and bond was retained; atom ordering was checked against the mapped identities. The lower electronic-energy optimized seed was chosen. Symmetry/reflection-aware heavy-atom RMSDs between the optimized seeds were 0.014, 0.009, approximately 0.000 and 0.020 Å for Ph, Na, An and Py, respectively. These closely related structures support a reproducible reference but do not establish a global conformer minimum or a Hessian-confirmed minimum.

Initial PySCF 2.13.1 CAM-B3LYP/def2-SVP TDA pilots completed six singlets per molecule. They used density fitting with def2-universal-jkfit, grid level 3, SCF tolerance 1e−9 Eh and response tolerance 1e−7. Their triplet work was unfinished or memory-limited. The native ORCA route then supplied complete response sectors: CAM-B3LYP/def2-SVP screening, **CAM-B3LYP/def2-TZVP refinement**, and PBE0/def2-SVP sensitivity checks. All used charge 0/multiplicity 1 references, TDA singlets and triplets, RIJCOSX with def2/J, DEFGRID3 and TightSCF. Twelve roots in each spin sector supplied the neighboring states needed for the candidate windows. Native energy/residual stopping tolerances were 2.5e−7 in atomic units; the final audit verifies the criterion actually reached, rather than assuming both criteria triggered. The TZVP calculations used 8 cores, maxcore 1000 MB/core, MaxDim 3 and MaxIter 250. Earlier memory-limited runs were replaced by explicitly changed memory/subspace settings with retained SCF orbitals; the scientific model was kept explicit. Exact inputs are authoritative for each attempt.

The table gives all three comparable reference-state calculations. Oscillator strengths are dimensionless S0→singlet electric-dipole **length-gauge absorption** strengths. They establish optical access at the reference geometry, not an emission quantum yield. CAM-B3LYP is used as the primary long-range-corrected response model for comparing local and transfer character; its agreement with a larger basis does not make it a benchmark truth.

| Molecule | Model | S1 / eV | f(S1) | T1 / eV | S1−T1 / eV |
|---|---|---:|---:|---:|---:|
| Ph-mP | CAM-B3LYP/def2-SVP TDA | 4.093 | 0.8428 | 3.021 | 1.072 |
| Ph-mP | CAM-B3LYP/def2-TZVP TDA | 4.015 | 0.8729 | 2.990 | 1.025 |
| Ph-mP | PBE0/def2-SVP TDA | 3.698 | 0.9504 | 2.844 | 0.854 |
| Na-mP | CAM-B3LYP/def2-SVP TDA | 4.093 | 0.9061 | 2.944 | 1.149 |
| Na-mP | CAM-B3LYP/def2-TZVP TDA | 4.016 | 0.9256 | 2.924 | 1.092 |
| Na-mP | PBE0/def2-SVP TDA | 3.636 | 0.8546 | 2.807 | 0.829 |
| An-mP | CAM-B3LYP/def2-SVP TDA | 3.712 | 0.5344 | 2.103 | 1.610 |
| An-mP | CAM-B3LYP/def2-TZVP TDA | 3.611 | 0.4686 | 2.092 | 1.519 |
| An-mP | PBE0/def2-SVP TDA | 3.293 | 0.3153 | 2.009 | 1.283 |
| Py-mP | CAM-B3LYP/def2-SVP TDA | 3.826 | 1.3986 | 2.385 | 1.440 |
| Py-mP | CAM-B3LYP/def2-TZVP TDA | 3.759 | 1.3886 | 2.387 | 1.372 |
| Py-mP | PBE0/def2-SVP TDA | 3.305 | 0.8369 | 2.276 | 1.030 |

Fragment order for both normalized tuples: (PI, bridge, N-tolyl, appended aryl). CT below is the defined interfragment transfer weight, not a universal state-character percentage.

| Molecule | Refined state | E / eV | f | Hole contributions | Electron contributions | CT |
|---|---|---:|---:|---|---|---:|
| Ph-mP | S1 | 4.015 | 0.8729 | (0.81, 0.14, 0.01, 0.04) | (0.69, 0.23, 0.02, 0.07) | 0.314 |
| Ph-mP | S2 | 4.173 | 0.3086 | (0.86, 0.11, 0.01, 0.03) | (0.78, 0.12, 0.06, 0.04) | 0.237 |
| Ph-mP | T1 | 2.990 | — | (0.72, 0.23, 0.00, 0.05) | (0.65, 0.27, 0.02, 0.06) | 0.272 |
| Ph-mP | T5 | 3.894 | — | (0.75, 0.05, 0.01, 0.20) | (0.73, 0.07, 0.01, 0.19) | 0.111 |
| Ph-mP | T6 | 3.963 | — | (0.07, 0.01, 0.91, 0.00) | (0.05, 0.01, 0.94, 0.00) | 0.111 |
| Ph-mP | T7 | 4.130 | — | (0.40, 0.17, 0.00, 0.43) | (0.40, 0.17, 0.01, 0.43) | 0.095 |
| Ph-mP | T8 | 4.181 | — | (0.98, 0.00, 0.01, 0.00) | (0.94, 0.04, 0.02, 0.00) | 0.066 |
| Na-mP | S1 | 4.016 | 0.9256 | (0.76, 0.15, 0.01, 0.09) | (0.64, 0.23, 0.02, 0.11) | 0.325 |
| Na-mP | S2 | 4.168 | 0.2720 | (0.83, 0.10, 0.01, 0.06) | (0.77, 0.10, 0.06, 0.07) | 0.222 |
| Na-mP | T1 | 2.924 | — | (0.15, 0.13, 0.00, 0.72) | (0.13, 0.14, 0.00, 0.73) | 0.168 |
| Na-mP | T5 | 3.769 | — | (0.82, 0.13, 0.01, 0.04) | (0.82, 0.13, 0.01, 0.04) | 0.086 |
| Na-mP | T6 | 3.955 | — | (0.12, 0.02, 0.85, 0.01) | (0.11, 0.02, 0.87, 0.01) | 0.113 |
| Na-mP | T7 | 3.977 | — | (0.70, 0.14, 0.07, 0.09) | (0.70, 0.15, 0.08, 0.08) | 0.096 |
| Na-mP | T8 | 4.074 | — | (0.02, 0.04, 0.00, 0.94) | (0.02, 0.03, 0.00, 0.95) | 0.068 |
| Na-mP | T9 | 4.182 | — | (0.98, 0.00, 0.01, 0.00) | (0.94, 0.03, 0.02, 0.00) | 0.064 |
| An-mP | S1 | 3.611 | 0.4686 | (0.04, 0.07, 0.00, 0.89) | (0.03, 0.06, 0.00, 0.91) | 0.119 |
| An-mP | S2 | 4.031 | 0.0002 | (0.00, 0.02, 0.00, 0.98) | (0.00, 0.03, 0.00, 0.97) | 0.045 |
| An-mP | S3 | 4.075 | 0.2878 | (0.87, 0.07, 0.01, 0.05) | (0.83, 0.10, 0.01, 0.06) | 0.166 |
| An-mP | T1 | 2.092 | — | (0.00, 0.03, 0.00, 0.97) | (0.00, 0.03, 0.00, 0.97) | 0.060 |
| An-mP | T3 | 3.422 | — | (0.73, 0.24, 0.01, 0.03) | (0.68, 0.28, 0.01, 0.03) | 0.187 |
| An-mP | T4 | 3.518 | — | (0.00, 0.01, 0.00, 0.99) | (0.00, 0.01, 0.00, 0.99) | 0.023 |
| An-mP | T5 | 3.615 | — | (0.96, 0.04, 0.00, 0.00) | (0.98, 0.00, 0.01, 0.00) | 0.054 |
| An-mP | T6 | 3.655 | — | (0.00, 0.02, 0.00, 0.98) | (0.00, 0.02, 0.00, 0.98) | 0.036 |
| An-mP | T7 | 3.781 | — | (0.84, 0.14, 0.01, 0.02) | (0.84, 0.13, 0.01, 0.02) | 0.088 |
| An-mP | T8 | 3.817 | — | (0.00, 0.02, 0.00, 0.98) | (0.00, 0.02, 0.00, 0.98) | 0.042 |
| Py-mP | S1 | 3.759 | 1.3886 | (0.25, 0.16, 0.00, 0.58) | (0.17, 0.21, 0.01, 0.61) | 0.351 |
| Py-mP | S2 | 3.919 | 0.0124 | (0.01, 0.03, 0.00, 0.96) | (0.01, 0.03, 0.00, 0.96) | 0.071 |
| Py-mP | S3 | 4.098 | 0.0605 | (0.83, 0.05, 0.00, 0.12) | (0.83, 0.04, 0.01, 0.12) | 0.098 |
| Py-mP | T1 | 2.387 | — | (0.01, 0.04, 0.00, 0.95) | (0.01, 0.05, 0.00, 0.95) | 0.085 |
| Py-mP | T4 | 3.590 | — | (0.13, 0.04, 0.00, 0.83) | (0.13, 0.03, 0.00, 0.85) | 0.068 |
| Py-mP | T5 | 3.612 | — | (0.90, 0.04, 0.00, 0.06) | (0.93, 0.00, 0.01, 0.05) | 0.056 |
| Py-mP | T6 | 3.728 | — | (0.25, 0.05, 0.00, 0.70) | (0.25, 0.05, 0.00, 0.70) | 0.063 |
| Py-mP | T7 | 3.740 | — | (0.06, 0.03, 0.00, 0.91) | (0.06, 0.03, 0.00, 0.91) | 0.057 |
| Py-mP | T8 | 3.777 | — | (0.49, 0.08, 0.00, 0.43) | (0.49, 0.09, 0.01, 0.41) | 0.071 |
| Py-mP | T9 | 3.932 | — | (0.53, 0.06, 0.03, 0.38) | (0.52, 0.08, 0.04, 0.36) | 0.100 |
| Py-mP | T10 | 3.956 | — | (0.08, 0.02, 0.88, 0.02) | (0.07, 0.01, 0.90, 0.02) | 0.113 |

The spatial table above is the refined CAM-B3LYP/def2-TZVP evidence. Each tuple is normalized separately; displayed rounding can slightly change its sum. “PI” is the phenanthrimidazole framework, “bridge” the intervening phenylene, “N-tolyl” the methylphenyl substituent on imidazole nitrogen, and “aryl” the appended phenyl/naphthyl/anthracenyl/pyrenyl group. Attached hydrogen atoms belong to their graph fragment. The three cuts defining these four connected components are:

| Molecule | PI–bridge atom maps | PI–N-tolyl atom maps | Bridge–aryl atom maps |
|---|---|---|---|
| Ph-mP | 4–7 | 11–12 | 1–31 |
| Na-mP | 14–17 | 21–22 | 1–11 |
| An-mP | 18–21 | 25–26 | 13–15 |
| Py-mP | 20–23 | 27–28 | 1–17 |

The representation uses the **full native TDA amplitudes**, not products of selected orbital populations. With native AO overlap S, occupied/virtual MO coefficients Co/Cv and normalized response matrix X,

\[
\widetilde T=S^{1/2}C_oXC_v^TS^{1/2},\quad \|\widetilde T\|_F=1,
\quad \Omega_{AB}=\sum_{\mu\in A,\nu\in B}|\widetilde T_{\mu\nu}|^2.
\]

Hole weights are row sums of Ω, electron weights are column sums, and the reported interfragment transfer weight is **CT = 1−Tr Ω**. Thus ΣAB ΩAB = 1. This is an explicitly defined Lowdin AO partition; CT is not a calibrated universal percentage of “CT character.” In particular, similar hole/electron marginal tuples can accompany different orbital excitations. All 4×4 pair matrices, atom contributions, leading NTOs and complete transition arrays remain available. NTO weights are squared singular values of X; no single NTO replaces the complete vector.

For Ph S1, Ω(PI,PI)=0.613 and Ω(PI,bridge)=0.151; for Na S1 they are 0.568 and 0.143. These states retain substantial local PI excitation with transfer and delocalization across the bridge. In An S1, Ω(aryl,aryl)=0.849, supporting a largely appended-aryl-local excitation in this model. Py S1 combines Ω(aryl,aryl)=0.478, Ω(PI,PI)=0.115 and appreciable bridge–aryl blocks, supporting a distributed local/transfer mixture. These are different molecular excitation patterns even before selecting an upper triplet.

![Vertical state alignment](../outputs/execution_jobs/job_0c34b57c98ff43faac6c06e357fbd889/outputs/figures/vertical_state_alignment.png)

In **Ph-mP**, T1 and S1 both involve PI/bridge excitation, but they are separated by 1.025 eV. Around S1=4.015 eV, T5=3.894, T6=3.963, T7=4.130 and T8=4.181 eV establish the local neighborhood. The nearest triplet, T6 (−0.052 eV relative to S1), is predominantly N-tolyl-local: Ω(N-tolyl,N-tolyl)=0.871. Its squared spin-free transition-kernel overlap with S1 is only 0.0014. T5 is mainly PI-local with appended phenyl participation; T7 distributes local excitation over PI, bridge and aryl; T8 is strongly PI-local, Ω(PI,PI)=0.928, with a larger S1 kernel overlap of 0.115. Thus proximity of T6 alone would select a different chromophore from the dominant S1 excitation. The supported account is a set of distinct upper-triplet crossing candidates, including core-related states, rather than a unique T6→S1 mechanism.

In **Na-mP**, the bright S1 stays primarily on PI/bridge while T1 becomes predominantly naphthyl-local (hole/electron aryl weights 0.72/0.73). T5=3.769 eV is a mostly PI-local lower neighbor. T6=3.955 and T7=3.977 eV lie below S1=4.016 eV by 0.061 and 0.039 eV, while T8=4.074 and T9=4.182 eV lie above it by 0.058 and 0.166 eV. T6 is N-tolyl-local, T7 mostly PI-local, T8 naphthyl-local, and T9 strongly PI-local. Their largest same-fragment blocks are respectively 0.806, 0.669, 0.912 and 0.931. T9 has S1 kernel overlap² 0.104, whereas the naphthyl-local T8 has 0.00091. The appended aryl group therefore adds a distinct local triplet near a largely core-based singlet. Both this interchromophore alternative and the nearby core-related alternatives must be retained; nearest energy does not determine the connection.

In **An-mP**, CAM-B3LYP places S1=3.611 eV and T1=2.092 eV primarily on anthracene. T1 has Ω(aryl,aryl)=0.938 and S1 kernel overlap² 0.817, yet the energy separation is 1.519 eV. The closest upper triplet is **T5=3.615 eV**, only +0.004 eV from S1, but it is PI-local: hole/electron PI weights 0.96/0.98 and Ω(PI,PI)=0.943. Its S1 overlap² is 0.00044. The neighborhood independently distinguishes T3=3.422 eV (PI/bridge), T4=3.518 eV (anthracene-local), T6=3.655 eV (anthracene-local), T7=3.781 eV (PI-dominated), and T8=3.817 eV (anthracene-local). T4 and T6 have almost zero S1 kernel overlap despite occupying the same aryl fragment: they are different orbital excitations. This supports a conditional account involving core-local and aryl-local upper excitations near an aryl-based S1. It does not demonstrate that the near-resonant core T5 couples to S1. Moreover, both the exact resonance and the local S1 description require the functional qualification below.

In **Py-mP**, T1 is pyrenyl-local, Ω(aryl,aryl)=0.906, while the bright S1=3.759 eV is distributed and has CT=0.351. T4=3.590 eV is aryl-dominated and T5=3.612 eV is PI-local. The closest manifold consists of T6=3.728, T7=3.740 and T8=3.777 eV: offsets −0.031, −0.018 and +0.018 eV. T6 and T7 are mostly aryl-local with different PI participation; T8 has substantial PI and aryl support. Their transfer weights remain small (0.063, 0.057 and 0.071), unlike S1. T8's leading NTO weight is only 0.344, so a one-orbital picture would discard much of this state. T9=3.932 and T10=3.956 eV provide higher neighbors with mixed core/aryl and N-tolyl-local character, respectively. Small S1 kernel overlaps throughout this neighborhood show that spatially similar marginals are not identical excitations. The result supports a manifold account with local triplets and a mixed singlet, not a uniquely assigned nearest-root pathway.

For each molecule the formal candidate is **a populated upper Tn → spin-changing connection → S1**. The calculation gives a reason to investigate these particular states: their alignment and independently established orbital/fragment identities. It gives no matrix element for the middle step. Spin-free TDA does not itself mix the spin manifolds. Larger kernel overlap is a character diagnostic, not a predicted spin-flip probability; a small overlap is not proof of vanishing SOC. No nπ*/ππ* assignment or El-Sayed enhancement is inferred from fragment populations alone. If the system has already reached T1, the large vertical separations do not establish facile thermal access to these upper states. Initial upper-triplet population and competition with internal conversion would have to be assessed separately. Consequently neither ordinary T1-based RISC nor a hot-exciton mechanism is kinetically established here.

State correspondence was tested using phase-invariant overlaps of full normalized transition kernels. Same-basis comparisons use |Tr(TaᵀTb)|². Across bases, the analysis reconstructs the native Gaussian bases and calculates cross-AO integrals, using K=Sa^(−1/2)SabSb^(−1/2) and |Tr(TaᵀKTbKᵀ)|². Within-basis AO overlaps were first reproduced with the correct spherical-harmonic ordering and phases. Hungarian assignments, unconstrained best matches and runner-up overlaps are retained, so a forced assignment can be recognized as ambiguous.

| Molecule | S1 SVP→TZVP overlap² | T1 SVP→TZVP overlap² | Relevant upper-state evidence |
|---|---:|---:|---|
| Ph-mP | 0.9924 | 0.9935 | T5–T8 retain their characters; overlaps² 0.967–0.992 |
| Na-mP | 0.9926 | 0.9935 | T6–T9 retain their characters; overlaps² 0.967–0.992 |
| An-mP | 0.9912 | 0.9956 | T3–T8 retain their characters; overlaps² 0.984–0.994 |
| Py-mP | 0.9932 | 0.9964 | T6/T7 overlaps² only 0.650/0.645; T8 0.980; SVP T9/T10 exchange ordering in TZVP |

The Py result warrants tracking the T6/T7 neighborhood as a mixed subspace instead of asserting individual invariant identities. At higher energies some assignments are weak or truncated by the response window; they are not used as pathway evidence. S1/T1 basis stability therefore coexists with ambiguity among nearby higher states.

Functional sensitivity is larger than the basis effects. PBE0 lowers S1 and increases its transfer weight to **0.557, 0.676, 0.707 and 0.762** for Ph, Na, An and Py. For example, An PBE0 S1 has hole tuple (0.543, 0.170, 0.005, 0.282) and electron tuple (0.034, 0.065, 0.003, 0.898): it transfers excitation toward anthracene instead of being predominantly anthracene-local. CAM-SVP An S1 overlaps almost equally with PBE0 S1 and S2 (squared overlaps 0.483 and 0.476). There is no defensible one-to-one physical correspondence based simply on “S1” here. The closest PBE0 triplet to its S1 is T3 at 3.282 eV, a mixed core/bridge state, rather than the CAM near-resonant PI-local T5. CAM T5's best assigned PBE0 counterpart is T4 (overlap² 0.569), at 3.414 eV, above PBE0 S1=3.293 eV. The +0.004 eV coincidence is therefore not a robust quantitative prediction.

The other functional comparisons also change upper-state placement: Ph CAM T7/T8 correspond approximately to PBE0 T9/T7, Na CAM T6/T7 to PBE0 T7/T6, and several Py states mix or reorder. Ph, Na and Py S1 best-match squared overlaps across functionals are 0.838, 0.702 and 0.647, respectively; their runner-up values are 0.091, 0.151 and 0.181. These are useful connections with varying confidence, not proof of unchanged wavefunctions. Full functional matrices and spatial data for the neighboring states are retained. The PBE0 calculations support the broad low-T1/high-S1 distinction and substitution-induced redistribution while limiting a universal S1 character label or a unique upper-triplet assignment.

The structural relationship has three supported parts. First, replacing the appended phenyl/naphthyl group with anthracenyl or pyrenyl lowers both S1 and T1 in every compared model, while increasing the lowest-state separation. Second, the lowest triplet changes from core/bridge involvement in Ph to appreciable naphthyl and then strongly appended-aryl-local excitation in An/Py. Third, the singlet response need not follow the triplet uniformly: Ph/Na retain substantial core excitation, CAM An becomes aryl-local, and CAM Py distributes excitation across several fragments. This explains why the character of a triplet near S1 can be a core-local excitation, an appended-aryl excitation or a state on the common N-tolyl substituent. Repeating a Tn label would miss that change.

The optimized aryl–bridge ring-plane angles are 38.4°, 54.4°, 70.7° and 53.0° for Ph, Na, An and Py, whereas PI–bridge angles stay near 29° and N-tolyl–PI angles near 72°. Thus these structures vary in both fused aromatic topology and coupling geometry. The larger twist and strong aryl localization in CAM An are consistent with weaker interfragment mixing there, but four substituted structures do not isolate torsion as a causal variable. Ring count alone does not explain why anthracene gives lower T1 than pyrene. The almost equal Ph/Na S1 energies also reverse their tiny ordering between SVP and TZVP, while PBE0 separates them more. No fine Ph/Na order, monotonic CT fraction, “best resonance,” RISC-rate ranking or device-performance ranking is supported.

The numerical evidence was checked against the native responses. All 12 final response calculations have converged SCF solutions, native response convergence by the declared energy or residual criterion, normal termination, matching charge/spin and identical geometry hashes across models for each molecule. Full `.cis` byte counts, vector norms, state energies and printed amplitudes were checked before constructing spatial kernels. The largest MO metric error was 1.33e−11, the largest discrepancy from native singlet NTO weights was 5.00e−9, and printed-amplitude differences were below 5.01e−9. Independent PySCF singlet results agree with the ORCA SVP singlets within 0.000341 eV after fragment-character matching. That check validates implementation consistency; it does not validate the density functional against experiment.

Failed work is retained separately. An initial Na pilot failed its fragment-partition assertion; a corrected partition was used subsequently. Three long PySCF jobs were deliberately cancelled, and the An pilot hit its memory limit; only their completed singlet blocks are used. Six native response attempts exceeded their memory reservations before successful runs with revised settings. One MO-export attempt failed during sandbox startup. An initial cross-basis comparison failed an AO-overlap assertion (maximum discrepancy 0.687); correcting the f-harmonic phase convention and reproducing native AO overlaps resolved it. No correspondence from that failed attempt is used. A reporting audit also initially required residual convergence in every sector, incorrectly overlooking ORCA's alternative energy-convergence criterion. That audit failed; the corrected audit checks the actual native criterion and preserves the failed attempt. No quantum calculation was resubmitted to repair that reporting assertion.

The remaining scientific uncertainty is model uncertainty, not missing required state sectors. Adiabatic TDA omits double excitations; the TZVP calculation has no added diffuse functions; CAM-B3LYP was not tuned; the reference is not a thermal conformer ensemble. Excited-state relaxation, solvent and solid-state effects, SOC, vibronic access, initial populations, trajectories and all rate calculations are outside this investigation. The evidence therefore establishes **which electronic states can be proposed for further triplet-to-S1 investigation and how substitution changes that proposal**, while leaving actual spin conversion and kinetic dominance unassigned.

The primary evidence entry points are below. Native `.cis`, `.gbw`, MO exports, inputs, collection hashes and individual submission keys are linked through [the evidence manifest](../code/evidence_manifest.json) and [structured results](results.json). Native response numbering is stored alongside each reported physical S/T label; root numbers alone are not used for cross-model identity.

| Molecule | Refined native response | Refined full spatial analysis | Basis correspondence |
|---|---|---|---|
| Ph-mP | [native log](../outputs/execution_jobs/job_099ddc36bd79490eaabab29ac755a9ce/stdout.log) | [states and Ω](../outputs/execution_jobs/job_04030c22bc084a4fa6c123d15a1cb46e/outputs/Ph_tzvp_tda_spatial.json) | [kernel comparison](../outputs/execution_jobs/job_d8129739a53a43f5be94f88b66acde72/outputs/Ph_basis_comparison.json) |
| Na-mP | [native log](../outputs/execution_jobs/job_719d44994f9a4d18ac4080d5cb6d0e99/stdout.log) | [states and Ω](../outputs/execution_jobs/job_ae8be682ab414653a80aa8c1dcf6ecff/outputs/Na_tzvp_tda_spatial.json) | [kernel comparison](../outputs/execution_jobs/job_eb1f09c825ac406ab05df8c54ec1e77b/outputs/Na_basis_comparison.json) |
| An-mP | [native log](../outputs/execution_jobs/job_b87e106a01bb4d3cb0feb54fff2f64c3/stdout.log) | [states and Ω](../outputs/execution_jobs/job_da05aa262be94331868ed645bcc3b8e9/outputs/An_tzvp_tda_spatial.json) | [kernel comparison](../outputs/execution_jobs/job_d1f55f6c5e3e49549bb7682860267d0d/outputs/An_basis_comparison.json) |
| Py-mP | [native log](../outputs/execution_jobs/job_a4a31700be47471db14405b7b7c4ee9d/stdout.log) | [states and Ω](../outputs/execution_jobs/job_a75a8c005e404a1ea596b2fd2795578b/outputs/Py_tzvp_tda_spatial.json) | [kernel comparison](../outputs/execution_jobs/job_11793c42cb424b308ecfea07da3878b0/outputs/Py_basis_comparison.json) |

[Consolidated evidence](../outputs/execution_jobs/job_0c34b57c98ff43faac6c06e357fbd889/outputs/evidence_synthesis.json) contains functional/basis correspondence and independent backend checks. [All compared states](../outputs/execution_jobs/job_0c34b57c98ff43faac6c06e357fbd889/outputs/all_compared_states.csv) contains energies, oscillator strengths and normalized contributions for every calculated response root. [Additional quantitative tables](../outputs/execution_jobs/job_8cf9b172212243ca85b116b0b07e9457/outputs/support_tables.md) give NTO weights, kernel similarities, pair contributions and geometry comparisons. The [final managed consistency audit](../outputs/execution_jobs/job_8cf9b172212243ca85b116b0b07e9457/outputs/report_audit.json) checks response convergence, normalization, native method inputs, geometry hashes, schema and record references. Reproducible analyses are [spatial extraction](../code/analyze_orca_tda.py), [basis matching](../code/compare_basis.py), [functional matching](../code/compare_methods.py), [synthesis](../code/synthesize_evidence.py) and [quantitative report construction](../code/build_report.py), with staged inputs and runtime declarations in their managed job requests. Failed and superseded outputs retain their original paths; the submitted results are the successful final record set.
