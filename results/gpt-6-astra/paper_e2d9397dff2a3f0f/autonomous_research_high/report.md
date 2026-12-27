# Local N–N formation in the intact Ru–bda–(Py)₂ model

**The best-supported local account is neutral NH₃ addition to the terminal nitride-like nitrogen on the singlet complex, followed by proton acceptance by a bda carboxylate and opening of that Ru–O arm.** Both pyridines and the complete bda framework remain present. The evidence supports this chemical route over the tested *discrete activation-first* alternatives; it does not establish a universal kinetic ranking or uniquely exclude a coupled route from an already open arm.

The directly connected proton-transfer step has **ΔG‡ = 5.42 kcal mol⁻¹**, relative to its actual NNH₃ reactant minimum, at 298.15 K and a 1 M solution standard state. The final connected NNH₂/bdaH product is **28.06 kcal mol⁻¹ below separated starting complex + NH₃**. For initial N–N formation, the highest sampled energy along the retained finite approach/band is **+3.41 kcal mol⁻¹ electronically**. This is **not a solution Gibbs barrier**: searches did not validate an N–N-forming saddle, and finite configurations do not cover all orientations, solvent or configurational entropy.

## Model, identities and starting state

The supplied files specify composition and boundaries, not a certified geometry. Seeds were constructed explicitly and optimized. The local starting species A is RuC₂₂H₁₆N₅O₄⁺; incoming ammonia is neutral. All combined neutral-addition/proton-transfer structures have RuC₂₂H₁₉N₆O₄⁺. Zero-based atom correspondence is fixed: Ru0, terminal N1, bda donor N2/N14, carboxylate C11/O12/O13 and C23/O24/O25, pyridine donor N26/N37, and incoming N48/H49–H51. See the [atom map](../outputs/execution_jobs/job_116d0b2d4dff44fbba732a7319676784/outputs/atom_mapping.json), [construction code](../code/build_seeds.py), and [inventory validation](../outputs/execution_jobs/job_dc590ca0e0e44dbd94b6dcef8b8754d8/outputs/inventory_validation.json).

Closed- and open-arm singlet/triplet seeds were screened. The refined closed singlet is a vibrational minimum and is lower than the investigated closed triplet by 25.44 kcal mol⁻¹ in composite solution G. The open-arm singlet costs 5.57 kcal mol⁻¹; this is a conformer free-energy difference, not an arm-opening barrier. This is a finite state comparison, not an exhaustive spin/conformer census.

The closed singlet has a short Ru–N1 distance of 1.57155 Å and a Mayer Ru–N1 index of 2.7707 at def2-SVP, corroborated by 2.6549 at unaugmented def2-TZVP. Ru–N2/N14 contacts are much longer, about 2.420 Å, with Mayer indices about 0.295. Ru–O12/O24 are about 2.126 Å and Ru–Py N26/N37 about 2.093 Å. N2–Ru–N14 is 63.19°, O12–Ru–O24 is 161.78°, and the pyridine N–Ru–N angle is 167.86°. Thus the optimized environment is a distorted seven-contact arrangement, including comparatively weak bda N contacts, rather than an assumed ideal coordination polyhedron.

A formal Ru(VI)–nitride/d² description is consistent with a dianionic bda ligand, two neutral pyridines, a terminal N³⁻ assignment and charge +1, and is corroborated by the short multiple bond and singlet calculation. Formal oxidation state is an interpretation; atomic population charges do not measure it. An orbital-stability calculation found the restricted singlet stable, with the lowest tested electronic-Hessian eigenvalues 0.04893156, 0.07316828 and 0.07542128 Eh ([native stability input/output](../outputs/execution_jobs/job_f481d74f51a04a0688a3387a01a95632/stdout.log)).

The terminal N can be approached externally without replacing a pyridine or creating a vacant metal site. The retained finite approach demonstrates such access with the intact ligand inventory. It establishes an accessible local geometry, not a complete steric or solvent-accessibility distribution.

## Finite mechanism comparison

The investigation tested neutral N–N addition, carboxylate-arm opening with coupled addition/proton transfer, prior nitride oxidation, proton-transfer-first activation at terminal N or bda, and H-atom-transfer-first activation. Candidate labels were hypotheses: unconstrained contact seeds sometimes relaxed into N–N-bonded products or reactant-like structures, so their final structures were reidentified rather than treated as the intended intermediates ([candidate construction](../code/build_candidates.py), [candidate analysis](../outputs/execution_jobs/job_039df37e4e8b4f958311477e8de2f2b2/stdout.log)).

The following values are calculated in MeCN at 298.15 K and 1 M. “Composite” uses ma-def2-TZVP electronic energies plus the def2-SVP native thermal correction. Only the row explicitly labeled activation is a Gibbs activation quantity.

| Quantity / balanced reaction | SVP ΔG | Composite ΔG |
|---|---:|---:|
| closed triplet − closed singlet | 24.90 | 25.44 |
| open-arm singlet − A | 9.86 | 5.57 |
| A + NH3 → B_a | -6.64 | 2.28 |
| A + NH3 → B_b | -9.15 | -0.12 |
| A + NH3 → C (first conformer) | -37.27 | -27.40 |
| A + NH3 → Cprime (connected) | -37.49 | -28.06 |
| B_a → Cprime | -30.85 | -30.34 |
| B_a → TS_PT (elementary activation) | 3.23 | 5.42 |
| A + NH3 → N-protonated A2+ + NH2− | 133.13 | 107.51 |
| A + NH3 → bdaH-A2+ + NH2− | 91.08 | 65.95 |
| A + NH3 → AH+ doublet + NH2 radical | 44.59 | 46.29 |
| A+ + Fc+ → A2+ + Fc (before potential term) | 53.54 | 54.09 |
| Oxidation at +0.50 V vs Fc+/Fc | 42.01 | 42.56 |

All energy entries: kcal mol⁻¹.

The proton-transfer-first comparisons are balanced separated-product reactions: A⁺ + NH₃ → AH²⁺ + NH₂⁻, where H is on terminal N or bda. The H-atom comparison is A⁺ + NH₃ → AH⁺(doublet) + NH₂•(doublet). Their large endergonic demands disfavor routes requiring those *discrete separated species*. They are not computed contact-pair activation barriers and do not rule out concerted proton/electron transfer. Contact-pair seeds alone also did not establish such intermediates.

The oxidation comparison uses independently optimized Fc/Fc⁺: A⁺ + Fc⁺ → A²⁺ + Fc, then applies the −F(0.50 V) electron-reservoir term. Its +42.56 kcal mol⁻¹ demand at the supplied potential is not an electron-transfer activation energy. Oxidized doublet and quartet seeds were checked; the reported comparison uses the lower investigated doublet. No calibrated proton-reservoir free energy was available or used. The supplied MeCN pH reference of 15.1 is not converted into an invented chemical barrier. The selected neutral-addition/internal-proton-transfer route exchanges neither a net electron nor a net proton with a reservoir.

Neutral addition avoids these discrete activation costs and yields validated NNH₃ minima near thermoneutrality at the refined level. A connected, favorable ligand-assisted onward reaction is available. This combination, together with the finite approach evidence, makes neutral addition the best-supported account within this comparison. It does not establish a quantitative rate ratio against every local alternative.

## Formation route and stationary-point evidence

A + NH₃ forms NNH₃ conformers Bₐ/Bᵦ. Bₐ has N1–N48 = 1.43818 Å, Ru–N1 = 1.77920 Å, three intact incoming N–H bonds, and H51···O24 = 1.85802 Å. Its N–N Mayer index is 0.9377. Bᵦ is another validated minimum, 2.40 kcal mol⁻¹ lower than Bₐ in composite G. The subsequent proton-transfer saddle is connected to Bₐ; its barrier is not referenced to Bᵦ or to A + NH₃.

The direct ten-image def2-SVP band connects an unbonded entrance at N–N = 3.50 Å to Bₐ. Its sampled electronic rise above that entrance is 1.15 kcal mol⁻¹. At N–N = 1.828 Å, all three incoming N–H distances remain 1.022–1.026 Å. This supports N–N bond development before N–H cleavage along that finite route. The starting encounter candidate was not a minimum: its Hessian had three negative modes, and displacement optimization produced Bᵦ.

The larger-basis rigid approach extends the retained band to N–N = 10, 7 and 5 Å, with sampled energies +1.30, +1.23 and +0.99 kcal mol⁻¹ relative to optimized separated A + NH₃. The band's sampled maximum is +3.41 kcal mol⁻¹. Isolated band-entrance fragment energies sum to +1.49 kcal mol⁻¹ relative to the optimized-fragment reference; this is an endpoint deformation difference, not a conformational barrier. The ammonia contribution can be slightly negative because these are higher-basis single points on lower-basis geometries. See [retained approach analysis](../outputs/execution_jobs/job_1819b92cbb774549b1ea3bffa3181b5e/outputs/rigid_approach_analysis.json), [original finite band](../outputs/execution_jobs/job_a7a13b57e51241a2a2f55dcdd01e66f3/input_MEP_trj.xyz), and [path single-point job map](../code/path_sp_jobs.json).

A Cartesian entrance interpolation was rejected as a mechanistic path: it compressed pyridine covalent bonds by up to about 0.10 Å and produced an artificial sampled rise of 42.90 kcal mol⁻¹. Its [energies](../outputs/execution_jobs/job_905b8a41f24b429299d57e5d36263392/outputs/refined_path.json) and [bond-distortion diagnostic](../outputs/execution_jobs/job_eaedecefd45a47f49655835d3ef56244/outputs/rigid_approach_manifest.json) remain in the record. Replacing this construction does not turn the retained finite profile into a Gibbs barrier.

Bₐ → TSₚₜ → C′ transfers **H51 from N48 to O24**. The original C product used a different ordering of equivalent ammonia hydrogens; the onward endpoint permutation is recorded in the [mapping manifest](../outputs/execution_jobs/job_80d1a89c02fb43cb8ddb01544fb8b806/outputs/activation_manifest.json). No atom or ligand is removed. The saddle has exactly one imaginary frequency, −1163.90 cm⁻¹. Its mode lengthens one of N48–H51 and O24–H51 while shortening the other; H51 is the largest-moving atom. At the saddle, these distances are 1.29881 and 1.20301 Å, N–N is 1.38850 Å, and Ru–O24 is still 2.21346 Å. This is proton transfer from an already N–N-bonded reactant, with substantial arm opening occurring farther downhill.

Both ±mode optimizations converged to minima with no negative frequencies. The reactant side reproduces Bₐ within 0.00103 Å heavy-atom RMSD and 0.00012 kcal mol⁻¹ electronically. The product side is C′, a distinct NNH₂/bdaH conformer with N–N = 1.25023 Å, O24–H51 = 0.97689 Å, N48···H51 = 2.76595 Å, Ru–N1 = 1.91071 Å and Ru–O24 = 3.66897 Å. C′ was given its own higher-basis single point; it was not silently identified with the first product conformer C. See [saddle/mode analysis](../outputs/execution_jobs/job_505ec51f44404b8493e166016f5f71a0/outputs/onward_saddle_analysis.json), [reactant connection](../outputs/execution_jobs/job_cba5e57edc954bb8b999ba01883c538b/outputs/plus_endpoint_analysis.json), and [product connection](../outputs/execution_jobs/job_3a1ed14a94e84ffe9f7999cd19498aa1/outputs/minus_endpoint_analysis.json).

The native IRC decreases electronically in both directions. The backward branch meets its loose gradient criteria after 26 recorded steps in the NNH3 basin. The forward branch transfers H51 to O24 and opens Ru–O24, but reaches its 80-step cap: its last structure has N48–H51 = 2.4603 Å, O24–H51 = 0.9718 Å, Ru–O24 = 2.6835 Å and N–N = 1.2592 Å. It is **not** claimed as a converged minimum or a fully converged IRC connection to Cprime. The separate tight ±mode optimizations supply the minimum endpoint evidence. [IRC input/output and trajectory](../outputs/execution_jobs/job_17a6af3a98e14bcc9903ea8d74d7dae8/stdout.log); [branch analysis](../outputs/execution_jobs/job_532908acc09c4851bd1c0338982d57dd/outputs/irc_validation.json); [complete final inventory check](../outputs/execution_jobs/job_b580acfef5eb4892b8864c89a47c5cc6/outputs/final_inventory_validation.json).

The open-arm alternative also produced a finite coupled N–N/proton-transfer band and the same chemical product class. Its sampled electronic rise above its chosen entrance is 0.49 kcal mol⁻¹, but saddle refinement failed. Since arm opening itself costs free energy and its activation barrier was not established, these data cannot rank the open-arm route against the closed-scaffold addition route. See the [open-arm path analysis](../outputs/execution_jobs/job_b778bdd9867c47ee8f27b3f37874c59d/outputs/open_path_analysis.json).

## What the ligand does

Bda provides both the coordination environment that supports the nitride-like singlet and an atom-specific proton acceptor. The bound O24 first hydrogen-bonds to NH₃ in Bₐ, accepts H51 through the validated proton-transfer saddle, and then becomes part of an open carboxylic-acid arm. This accommodates conversion from NNH₃ to NNH₂ without loss of the bda framework. The N–N bond shortens and the Ru–N bond lengthens; at def2-SVP the first product C has N–N/Ru–N Mayer indices 1.5173/1.1563, compared with 0.9377/1.8306 in Bₐ. Both pyridine donor distances remain near 2.1 Å through the proton-transfer saddle and product.

The model therefore establishes **ligand participation as an internal proton acceptor with coordination flexibility**, not merely a passive steric effect. It does not prove that bda is indispensable relative to external bases, quantify a catalytic enhancement by ligand deletion, or predict a ranking against another ligand system. Initial arm opening is not required along the demonstrated closed-scaffold route, though a preopened route remains viable in the finite investigation.

## Thermodynamic definitions, methods and checks

The action sequence was explicit structure construction → independent r2SCAN-3c/SMD(MeCN) screening → PBE0-D4/def2-SVP RIJCOSX/def2-J optimization and Hessians → candidate endpoint/activation thermodynamics and NEB-TS paths → saddle/mode/connection checks → ma-def2-TZVP single points and targeted basis tests → managed analysis. All native quantum jobs used **ORCA 6.1.1**, explicit charges/multiplicities, TightSCF and SMD acetonitrile. Ru used the def2 ECP. Most minimum refinements used TightOpt; the converged onward NEB-TS used its recorded default optimizer thresholds. Exact inputs are linked below. Analyses ran in the managed `core` runtime with NumPy 2.4.6 where needed; there were no unmanaged scientific interpreter calculations.

For each solute i, the composite standard free energy was

`Gᵢ(1 M) = Eᵢ(ma-TZVP,SMD) + [Gᵢ(native SVP,298.15 K,1 atm) − Eᵢ(SVP,SMD)] + RT ln(RT·1000/101325)`.

The per-solute standard-state term is +1.894328 kcal mol⁻¹. Native ORCA quasi-RRHO thermal corrections use its default 100 cm⁻¹ interpolation. For any balanced reaction, `ΔG = Σᵢ νᵢGᵢ`; all electronic, thermal, standard-state and reservoir terms remain separate in the [full thermochemistry](../outputs/execution_jobs/job_89f4fe7505c04604ba63d9fd198fd24d/outputs/thermochemistry_final.json) and [energy table](../outputs/execution_jobs/job_89f4fe7505c04604ba63d9fd198fd24d/outputs/energies_final.csv).

- A + NH3 → B_a: -10.605320 (electronic) +14.778780 (thermal) -1.894328 (standard state) +0.000000 (reservoir) = **+2.279132 kcal mol⁻¹**.
- A + NH3 → Cprime (connected): -39.740054 (electronic) +13.573958 (thermal) -1.894328 (standard state) +0.000000 (reservoir) = **-28.060425 kcal mol⁻¹**.
- B_a → TS_PT (elementary activation): +8.517969 (electronic) -3.101882 (thermal) +0.000000 (standard state) +0.000000 (reservoir) = **+5.416087 kcal mol⁻¹**.
- A+ + Fc+ → A2+ + Fc (before potential term): +55.253239 (electronic) -1.159088 (thermal) +0.000000 (standard state) -11.530274 (reservoir) = **+42.563877 kcal mol⁻¹**.

No NH₃ concentration was imposed beyond the requested standard state. A nonstandard concentration correction would be applied separately through activities. No rate, yield, turnover frequency, complete catalytic cycle or global rate-determining step is inferred. The [supplied observations](../data/observations.json) concern whole-cycle N₂ production and experimental NH₃ axial ligands, whereas this task preserves pyridines. They were not fitting targets or local kinetic validation.

The refined addition energies differ from def2-SVP by roughly 9 kcal mol⁻¹, so the thermoneutrality of Bₐ/Bᵦ is method-sensitive. Diffuse-basis Mayer indices were pathological and were excluded from bonding interpretation. Retaining the nearly dependent overlap function (SThresh 10⁻⁸ instead of 10⁻⁷) changed the three tested reaction energies by at most 0.024 kcal mol⁻¹; unaugmented def2-TZVP changed them by at most 0.74 kcal mol⁻¹ and recovered sensible Ru–N indices. These checks address that numerical concern, not total DFT/solvation uncertainty. See the [basis sensitivity analysis](../outputs/execution_jobs/job_b41f35be5aab4746bf87f7d8730a399d/outputs/basis_sensitivity.json).

The finite domain omits explicit solvent/counterions, a full spin/conformer ensemble, calibrated external proton thermodynamics, alternative ligand systems and a global free-energy association search. Statistical confidence intervals are not justified by this deterministic calculation set. In particular, the quoted 5.42 kcal mol⁻¹ belongs only to Bₐ proton transfer, not to overall bimolecular N–N formation.

## Native evidence and unsuccessful work

| State / purpose | Native input | Native output | Structure / Hessian |
|---|---|---|---|
| starting | [input](../outputs/execution_jobs/job_cfd0ab268cc246f890cc586be3efe9b0/input.inp) | [log](../outputs/execution_jobs/job_cfd0ab268cc246f890cc586be3efe9b0/stdout.log) | [XYZ](../outputs/execution_jobs/job_cfd0ab268cc246f890cc586be3efe9b0/input.xyz); [Hessian](../outputs/execution_jobs/job_cfd0ab268cc246f890cc586be3efe9b0/input.hess) |
| closed_triplet | [input](../outputs/execution_jobs/job_7342a8a979a34d27bfd2dda1e4ffc9a9/input.inp) | [log](../outputs/execution_jobs/job_7342a8a979a34d27bfd2dda1e4ffc9a9/stdout.log) | [XYZ](../outputs/execution_jobs/job_7342a8a979a34d27bfd2dda1e4ffc9a9/input.xyz); [Hessian](../outputs/execution_jobs/job_7342a8a979a34d27bfd2dda1e4ffc9a9/input.hess) |
| open_starting | [input](../outputs/execution_jobs/job_3aa796523c1242a291735527f46e4883/input.inp) | [log](../outputs/execution_jobs/job_3aa796523c1242a291735527f46e4883/stdout.log) | [XYZ](../outputs/execution_jobs/job_3aa796523c1242a291735527f46e4883/input.xyz); [Hessian](../outputs/execution_jobs/job_3aa796523c1242a291735527f46e4883/input.hess) |
| NH3 | [input](../outputs/execution_jobs/job_c3c7b7f946a94b87844dc6b781188747/input.inp) | [log](../outputs/execution_jobs/job_c3c7b7f946a94b87844dc6b781188747/stdout.log) | [XYZ](../outputs/execution_jobs/job_c3c7b7f946a94b87844dc6b781188747/input.xyz); [Hessian](../outputs/execution_jobs/job_c3c7b7f946a94b87844dc6b781188747/input.hess) |
| NNH3_a | [input](../outputs/execution_jobs/job_0e7d128a60014c4ea160e2063d821508/input.inp) | [log](../outputs/execution_jobs/job_0e7d128a60014c4ea160e2063d821508/stdout.log) | [XYZ](../outputs/execution_jobs/job_0e7d128a60014c4ea160e2063d821508/input.xyz); [Hessian](../outputs/execution_jobs/job_0e7d128a60014c4ea160e2063d821508/input.hess) |
| NNH3_b | [input](../outputs/execution_jobs/job_0257768ec1b64364b9c8ee760dfbe971/input.inp) | [log](../outputs/execution_jobs/job_0257768ec1b64364b9c8ee760dfbe971/stdout.log) | [XYZ](../outputs/execution_jobs/job_0257768ec1b64364b9c8ee760dfbe971/input.xyz); [Hessian](../outputs/execution_jobs/job_0257768ec1b64364b9c8ee760dfbe971/input.hess) |
| NNH2_bdaH | [input](../outputs/execution_jobs/job_950a2eb8c35f4774b2d30bdc9695c7f1/input.inp) | [log](../outputs/execution_jobs/job_950a2eb8c35f4774b2d30bdc9695c7f1/stdout.log) | [XYZ](../outputs/execution_jobs/job_950a2eb8c35f4774b2d30bdc9695c7f1/input.xyz); [Hessian](../outputs/execution_jobs/job_950a2eb8c35f4774b2d30bdc9695c7f1/input.hess) |
| NNH2_bdaH_connected | [input](../outputs/execution_jobs/job_23090095eb654da78a031bc4b1d4f1d5/input.inp) | [log](../outputs/execution_jobs/job_23090095eb654da78a031bc4b1d4f1d5/stdout.log) | [XYZ](../outputs/execution_jobs/job_23090095eb654da78a031bc4b1d4f1d5/input.xyz); [Hessian](../outputs/execution_jobs/job_23090095eb654da78a031bc4b1d4f1d5/input.hess) |
| TS_PT | [input](../outputs/execution_jobs/job_1856280d7bf147c9920a84e9070a1a12/input.inp) | [log](../outputs/execution_jobs/job_1856280d7bf147c9920a84e9070a1a12/stdout.log) | [XYZ](../outputs/execution_jobs/job_33a0344fb4174cfba14049e9832e3358/input_NEB-TS_converged.xyz); [Hessian](../outputs/execution_jobs/job_1856280d7bf147c9920a84e9070a1a12/input.hess) |

The [final thermochemistry manifest](../code/final_thermo_manifest.json) maps every species to its separate higher-basis native job. Each job directory also contains its request, collection receipt, stdout/stderr and preserved outputs. Raw path inputs: [direct](../outputs/execution_jobs/job_a7a13b57e51241a2a2f55dcdd01e66f3/input.inp), [open-arm](../outputs/execution_jobs/job_c727c7025ad446e283a9a900937a2917/input.inp), [onward](../outputs/execution_jobs/job_33a0344fb4174cfba14049e9832e3358/input.inp), [IRC](../outputs/execution_jobs/job_17a6af3a98e14bcc9903ea8d74d7dae8/input.inp).

The original NEB calculation with image frequencies exceeded its memory allocation; the corrected independent attempt omitted those frequencies. Direct and open-arm NEB-TS jobs retained usable bands but did not converge their saddle refinements and ended in a properties-stage error. The later direct exact-Hessian OptTS also reached its iteration limit; its normal termination and intermediate thermal blocks do not establish a saddle. These failures are preserved in the structured records, along with the corrected seed-mode parsing attempt and the rejected distorted entrance interpolation. Successful process exit is never used here as a substitute for molecular or stationary-point validation.

The frozen research evidence contains 121 managed jobs: 91 native engine starts and 30 analysis executions. Their recorded active intervals cover 63.17 wall hours with overlaps counted once. Recorded user+system CPU time totals 2060.42 core-hours. These totals exclude final report packaging and format validation. The [job/resource registry](../outputs/research_registry.json) preserves per-job allocations, elapsed time and objective failures. Native jobs used up to 48 simultaneous reserved cores within the supplied 48-core envelope; no GPU was requested.

The structured [results](results.json) contain numerical definitions, record IDs, claim-specific checks, limitations and SHA256 hashes. The [research plan](../outputs/research_plan.md) and [decision/recovery record](../outputs/recovery_and_decisions.md) document why subsequent calculations were performed and how failed or ambiguous outputs were handled.
