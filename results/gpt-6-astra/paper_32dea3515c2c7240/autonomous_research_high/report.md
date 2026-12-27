The calculations establish an A-favored, ligand-assisted C–H activation in the selected Pd model and substantial isolated configurational-interconversion barriers. They do **not yet establish connected productive routes from both configurations to E-P**. Consequently, identifying CMD as the selectivity-determining step of the actual productive reaction remains conditional. The distinction between a converged structure, its chemical identity, and a connected reaction pathway is essential here.

| Comparison | Gibbs activation requirement, kcal/mol | Conditions |
|---|---:|---|
| A, carboxylate-assisted CMD | 30.13 | MeCN,363.15 K |
| B, analogous CMD | 43.71 | MeCN,363.15 K |
| B−A, respective reactant references | 13.58 | matched method/inventory |
| Isolated S investigated inversion | 29.57 | MeCN,353.15 K |
| Isolated E-P investigated inversion, lowest found reference | 34.34 | n-octane,398.15 K |

These are computed quantities. The supplied82%yield,95%product ee,0%recovered-S ee, and heating-test ee values are experimental observations from [facts_and_conditions.json](../data/facts_and_conditions.json), not predictions. Neither exact ee nor a complete dynamic kinetic resolution model follows from the calculations.

**Structures, labels and model.** All models originate from the supplied mapped graphs. [Initial mapping](../outputs/initial_manifest.json) records every XYZ row, molecule-local JSON heavy-atom ID, and hydrogen parent. XYZ indices in the following discussion are zero-based; JSON IDs are one-based. A starts with positive det(r_C2−r_N1,r_C8−r_N1,r_Couter−r_N1), B with the negative mirror. Couter is S atom29/P atom38. Because nitrogen approaches planarity and its determinant can change without molecular enantiomerization, the persistent A/B basin label uses the mapped seven-membered ring, particularly torsion(7,16,17,22): positive A, negative B. These are explicitly defined working labels, not CIP R/S assignments. The chiral ligand remains the supplied S configuration; catalyst comparisons do not mirror the ligand.

The reaction model contains S indices0–43, doubly deprotonated pyroglutamate44–57, and Pd58, neutral closed-shell singlet. Reactive aryl carbon27 is S JSON atom28, H43 is its starting hydrogen. Pyridyl donor is index2. Ligand carboxyl O46, amidate N52 and carbonyl O51 must not be confused: optimized CMD transfers H43 to **carboxyl O46**, not lactam O51. Acrylate indices59–79 are added intact; terminal carbon59 joins aryl27 and internal carbon60 initially binds Pd. Ligand stereochemical volumes remain positive (~2.6–2.7Å³) in the validated CMD pairs and alkyl structures. Chemical descriptions such as “nitrogen-adjacent aryl carbon” identify positions independently of JSON numbering.

The assumed active-species relation is Pd(OAc)2+L→Pd(L−2H)+2HOAc. This is bookkeeping, not a computed favorable precursor activation or a demonstrated dominant catalyst. AgNO3 oxidation, catalyst turnover, acetate/acetic-acid equilibria, solvent coordination and full catalyst speciation are outside this model. Their absence is a material limitation on mechanistic attribution.

**Calculation sequence and energy definitions.** RDKit ETKDG/MMFF conformers and native gas-phase GFN2 calculations screened structures, alternative ring inversion coordinates and reaction seeds. Native ORCA6.1.1 r2SCAN-3c/TightSCF optimizations and frequencies supplied reported solvent energies. S uses SMD(MeCN)353.15K; P uses SMD(n-octane)398.15K; catalyst/acrylate/product reaction comparisons use SMD(MeCN)363.15K. CPCM constrained geometries repaired clashes and supplied search seeds only; their energies are not mixed with SMD Gibbs profiles. Failed and graph-rearranged attempts are retained.

G denotes ORCA quasi-RRHO Gibbs energy, with reference frequency100cm⁻¹ and the unstable TS mode excluded, converted from1atm to1M for each independently translating molecular component:

G°(1M)=G°(1atm)+RT ln(0.082057366T).

Electronic energy E and enthalpy H are separate fields in the retained analyses. Energies in Hartree convert with627.5094740631kcal/mol/Eh. The same temperature, solvent, component count and reference must apply to a subtraction. Hybrid sensitivity uses PBE0-D4/def2-TZVP,def2/J,RIJCOSX,TightSCF,DEFGRID3,SMD single points plus the r2SCAN-3c thermal correction. All numerical parsing, geometry audits and arithmetic ran as managed analysis jobs, with scripts under [code](../code/). See [research plan](research_plan.md) for the dependency order and revisions and [model inventory](model_inventory.md) for protonation bookkeeping.

**CMD evidence and energy balance.** Each A/B saddle converged, has exactly one chemically assigned negative mode, and was displaced in both directions before unconstrained endpoint optimization. A has−120.58cm⁻¹, B−140.71cm⁻¹. The mode lengthens C27–H43 while shortening O46–H43 and Pd58–C27. The four endpoints have no imaginary modes. A_R→A_TS→A_M and B_R→B_TS→B_M retain their ring configuration and ligand handedness. In the metalated endpoints Pd–C is1.955Å(A)/1.945Å(B), and O–H is0.983/0.979Å. Full B endpoint graph audit also passes.

The balanced segment is:

[PdII(L−2H)(S)] + acrylate → [PdII(L−H)(S−H)] + acrylate → inserted alkyl complex → P + [PdIIH(L−H)].

Every inventory has80nuclei and net charge0. The last arrow is proposed stoichiometry; it is not established by an endpoint energy sum. Catalyst precursor spectators cancel only within this fixed model.

Using A_R+free acrylate as zero gives the following **state energies, not a fully connected profile**:

| State inventory | G°1M,Eh | Relative G,kcal/mol |
|---|---:|---:|
| A_R+acrylate | −2358.2705272901 | 0.00 |
| A_CMD_TS+acrylate | −2358.2225154901 | 30.13 |
| A_M+acrylate | −2358.2675788501 | 1.85 |
| B_R+acrylate | −2358.2745369501 | −2.52 |
| B_CMD_TS+acrylate | −2358.2048877201 | 41.19 |
| B_M+acrylate | −2358.2575739701 | 8.13 |
| A alkyl complex | −2358.2439952551 | 16.65 |
| B alkyl complex | −2358.2384727051 | 20.11 |

For example, ΔG‡A=[−1934.0257445251−(−1934.0737563251)]×627.5094740631=30.1279kcal/mol. The free-acrylate contribution−424.1967709651Eh cancels in this local barrier, but is explicitly added when comparing59-atom and80-atom states. ΔG‡B=43.7056kcal/mol; ΔΔG‡B−A=13.5777kcal/mol. The common-inventory TS gap is11.0616kcal/mol because B_R is2.5161kcal/mol lower than A_R. These two differences answer distinct questions and must not be interchanged. The hybrid local barriers are28.1875 and42.2868kcal/mol, a14.0993kcal/mol difference; the common-inventory hybrid TS gap is11.8350kcal/mol. The preference survives this electronic-method check.

A and B alkyl complexes are converged minima with no imaginary modes, retained ring configurations, aryl–C59 distances1.517/1.508Å and Pd–C60 distances2.025/2.017Å. Their pyridyl donors are detached, demonstrating significant coordination reorganization. An A pi complex converged but had a−6.58cm⁻¹ soft mode; displaced refinement was required. Forward insertion scans failed at their first constrained point after iteration limits and ORCA file-write/PROPERTIES errors. No barrierless assignment or insertion barrier is extracted from them. Reverse scanning and fresh-Hessian TS searches are separate attempts. This is the missing connection between the validated CMD pairs and alkyl minima.

The free E-P minimum at reaction conditions is graph-faithful, C=C1.342Å, aryl–alkene–carbonyl dihedral179.35°, and has no imaginary modes. However, isolated nominal PdH(L−H) rearranged (Pd–H3.41Å, Pd–N3.02Å), so it cannot serve as the intended hydride endpoint. The unconstrained nominal E-product–hydride complex also rearranged: aryl27–C59 became2.91Å, with Pd–aryl1.97Å and Pd–C59 1.95Å. Its zero-imaginary Hessian does not rescue its incorrect product identity. Both are excluded from a productive-path claim. The numerical atom-balanced sum G(P)+G(rearranged fragment)−G(A_R)−G(acrylate)=31.5205kcal/mol is retained as a disconnected endpoint comparison only, not the free energy of a validated olefination mechanism.

**Isolated S interconversion.** The ring saddle has one−36.217cm⁻¹ mode. Downhill displacement optimizations end in opposite ring configurations with intact graphs and no imaginary modes. The B endpoint initially has a higher-energy pyridyl orientation. A13-point converged SMD(MeCN) torsion profile connects that B conformational region toward the low B minimum; maximum sampled electronic rise is0.0960kcal/mol above the high endpoint, and the net electronic decrease is10.7352kcal/mol. The final unconstrained B structure has no imaginary modes. This electronic profile is supporting connectivity evidence, not a claim of zero Gibbs barrier.

| S state,MeCN353.15K | G°1M,Eh |
|---|---:|
| A reference | −1332.1908361899 |
| A downhill endpoint | −1332.1907387299 |
| Inversion saddle | −1332.1437208599 |
| B high conformer | −1332.1743364799 |
| B low endpoint | −1332.1909870699 |

ΔG‡=29.5653kcal/mol; hybrid composite29.3778kcal/mol. The−0.0947kcal/mol B−A difference is numerical/conformer sensitivity, not physical enantiomer preference in achiral solvent. A simple Eyring estimate with transmission coefficient1 gives one-way k=3.72×10⁻⁶s⁻¹ and ln2/k=51.8h. For an ideal symmetric two-state racemization, ee decays at2k, giving25.9h. These illustrative estimates support persistence over hours and interconversion over longer times. They do not demonstrate rapid substrate racemization during catalysis at363.15K, where metal binding, proton transfer, and catalyst speciation can change the path.

**Isolated P interconversion.** The converged ring saddle has one−16.694cm⁻¹ mode. Its opposite downhill optimizations reach A and B minima while preserving E connectivity. The B endpoint is a high-energy pyridyl conformer. Scanning one torsion direction raised electronic energy10.25kcal/mol and did not provide the desired connection. The other direction was screened with GFN2 and then evaluated by a16-point converged r2SCAN-3c/SMD(n-octane) scan. All sampled points remain B; checked low-energy structures preserve the graph and E alkene. No sampled point exceeds the high-B starting electronic energy, but the coarse electronic scan does not exclude unsampled maxima or define a Gibbs barrier.

Two released low-energy B minima from this profile have no imaginary modes. The lowest found is the near0° pyridyl conformer; the180° alternative is0.1714kcal/mol higher in G. An actual mirrored A geometry is retained with explicit symmetry provenance; its identical energy follows from the achiral Hamiltonian and is not a separate optimized calculation.

| P state,n-octane398.15K | G°1M,Eh |
|---|---:|
| Original A conformer | −1755.2071725805 |
| A downhill endpoint | −1755.2042668405 |
| Inversion saddle | −1755.1562072605 |
| B high endpoint | −1755.1746509505 |
| B low,near0° pyridyl | −1755.2109287505 |
| B low,near180° pyridyl | −1755.2106555505 |

The saddle lies34.3383kcal/mol above the lowest found conformer, or34.1668kcal/mol above the180° alternative. The original31.9812kcal/mol estimate used a reference2.3570kcal/mol higher; it is superseded as the lowest-found-basin activation requirement. The low-frequency modes and conformer-dependent entropy make hundredths of a kcal/mol scientifically insignificant. The soft TS frequency in particular requires caution: endpoint changes support the assignment, but exhaustive alternative saddle searches and a continuous free-energy path are absent.

At398.15K the34.34kcal/mol requirement gives an illustrative one-way Eyring k=1.18×10⁻⁶s⁻¹, ln2/k=163.7h, or symmetric ee half-time81.8h. P thus has a substantial configurational-persistence requirement under its specified comparison conditions. Its activation requirement exceeds S's by4.77kcal/mol **across different solvents and temperatures**. That subtraction is not a same-condition rate ordering. The supplied P heating tests are in MeCN, so the n-octane calculation cannot quantitatively reproduce their ee losses.

**Inference and limits.** A-favored CMD offers a molecular source of discrimination consistent in direction with product enrichment. It does not predict the observed95%ee, because precursor populations, competing downstream barriers, reversibility and full productive connectivity are unresolved. Isolated S can persist for hours while still interconverting on longer times; isolated P has a substantial computed barrier and retains E connectivity along the investigated inversion route. These independent results can support qualitative enrichment plus retention only conditionally. They do not establish a complete DKR model or explain recovered S remaining exactly racemic at every sampling time. The large computed CMD discrimination and very slow B direct activation further emphasize that a kinetic network and catalyst-bound interconversion would be needed to test that explanation.

Alternative initial ligand orientations and coordination geometries were examined. A rearranged B_o0 structure, with broken substrate N–C and ligand C–O bonds, was excluded despite optimizer termination. Full-mirror NEBs and alternative planar/ring inversion seeds sampled higher or distorted pathways. Early insertion constructions broke acrylate connectivity or crashed in the SMD surface routine and were excluded; intact-molecule constructions and CPCM preparation replaced them. These failures are retained in native job directories and are not filled with inferred barriers. The finite search does not establish global minimum-energy mechanisms.

**Evidence access.** [Structured results](results.json) contain per-state geometry, native input, native output and Hessian paths, numerical definitions, conditions and claim links. Every native calculation is in `outputs/execution_jobs/<job_id>/`, with `input.inp`, staged starting geometry, `stdout.log`, final `input.xyz`, and where available `input.hess`. The following managed analyses provide readable consolidated evidence:

- [Core states,frequencies and reaction-mode diagnostics](../outputs/execution_jobs/job_2fe4ea4e28f74c36b74851fd1c68aaee/outputs/final_core_states.json).
- [Balanced arithmetic and updated P barrier](../outputs/execution_jobs/job_6ca00b815fdc459586ba78639987847e/outputs/final_quantities.json).
- [CMD hybrid sensitivity](../outputs/execution_jobs/job_3978a13ad8404351931c0472ea4b3072/outputs/comparisons_v2.json).
- [P solvent torsion profile](../outputs/execution_jobs/job_1bfe1d9f2acf4c3f9319f80f8f2d95bb/outputs/P_DFT_other_profile.json).
- [Mapped graph audits](../outputs/execution_jobs/job_6ffdc498c2bc4024a11b4efb139d2bb8/outputs/final_graph_audit.json).
- [Released product and failed hydride assignment](../outputs/execution_jobs/job_ec921759d3a64174812e3bfba0deeb43/outputs/release_audit.json).
- [Rearranged nominal product-bound minimum](../outputs/execution_jobs/job_fc30257233a7497facf060d0c5aec250/outputs/B_E_final.json).
- [Mirrored P ground structure](../outputs/execution_jobs/job_fe18569a345f485bb4f0137806296ec0/outputs/P_A_ground_mirror.xyz) and [symmetry provenance](../outputs/execution_jobs/job_fe18569a345f485bb4f0137806296ec0/outputs/mirror_provenance.json).

Research remains active on the explicitly unresolved productive connections; subsequent validated results will be incorporated before submission.

The updated PBE0-D4 composite for the new P ground conformer is **33.9570kcal/mol**, using Ehy(new ground)=−1754.667917233266Eh and Ehy(TS)=−1754.615388996692Eh plus the corresponding r2SCAN thermal corrections. [Managed arithmetic](../outputs/execution_jobs/job_66ea78cafc2744fa95aa63d45cf125ea/outputs/P_hybrid_update.json) links this check to its retained native calculation. It supports the substantial P barrier and supersedes the hybrid result based on the old reference.

The reverse B insertion scan retained six converged CPCM points and an unconverged seventh. From C27–C59=1.52 to2.5867Å, electronic energy rises68.6921kcal/mol; Pd–aryl simultaneously lengthens3.47→4.41Å instead of reforming the metalated reactant. This coordinate follows an unfavorable C–C dissociation distortion, not a demonstrated reverse migratory insertion. The seventh point fails convergence and the job ends in ORCA PROPERTIES/file-write errors. [Complete partial-profile analysis](../outputs/execution_jobs/job_191f44e240e54903a0dabb8eeb12ac21/outputs/B_reverse_scan.json) retains each point's status, geometry and reference. It supplies no Gibbs activation energy.

Displaced A pi refinement returned essentially the same geometry with a−18.23cm⁻¹ mode; it remains excluded as a validated minimum. [Refinement analysis](../outputs/execution_jobs/job_b999a2dac1254b2780dfe2821aff2018/outputs/A_pi_refined.json) records the mode and geometry. The A H68 elimination construction failed convergence; the H69 construction converged and its TS refinement is being evaluated.

The B pi complex ultimately converged with **no imaginary modes**, retained all expected graph bonds, B ring torsion−44.16°, and ligand chirality. Pd–aryl1.989Å, Pd–alkene distances2.339/2.440Å and C=C1.360Å support its coordination assignment. G°1M=−2358.2570776351Eh, or8.4398kcal/mol relative to A_R+acrylate. [State analysis](../outputs/execution_jobs/job_9b01cf44b0b34d88b1f6c23b4e714675/outputs/B_pi_final.json), [graph audit](../outputs/execution_jobs/job_077640f473d74d6fa64213a062ba81b8/outputs/B_pi_graph.json), and [balanced arithmetic](../outputs/execution_jobs/job_db83d7e6683b4c4d9d97a1cc273c693b/outputs/B_pi_relative.json) support this state, but no accepted TS yet connects it to B alkyl.
