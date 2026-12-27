# Local rearrangement selection for 3a

**Proximal [3,3] bridge-opening rearrangement is kinetically favored over the connected distal [5,5] rearrangement in this finite investigation.** At 298.15 K and 1 atm, B3LYP-D3BJ/def2-TZVP gives forward Gibbs demands of **16.30 and 23.59 kcal mol⁻¹**, respectively, measured from the same lowest investigated reactant conformer, R03. The difference is **7.28 kcal mol⁻¹**. TightPNO DLPNO-CCSD(T) single-point corrections preserve the ordering: composite Gibbs demands are **20.13 and 31.52 kcal mol⁻¹**. Both supported pathways are concerted and predominantly closed-shell on the investigated surfaces. The proximal route requires much less conformational preparation.

This is a local comparison of two validated product-forming mechanisms, not a measured branching ratio or a proof of the globally fastest reaction. No measured kinetics or product distribution was supplied. A cycloaddition exploration was withdrawn when its connected reactant proved to be the wrong alkene stereoisomer.

![Calculated forward activation demands](../outputs/execution_jobs/job_856314606fb340f68338544dd7c31b1b/outputs/figures/barriers.png)

The bars are stationary-state differences, not a continuous free-energy path. The correlated values use DFT geometries and DFT thermal corrections.

## Molecular identity and connected products

All calculations retain the complete neutral C11H14 molecule (25 atoms); XYZ row *i* is supplied atom map *i*. The cyclopropane is C1–C2–C3. The two side arms are C1–C8=C10–C14=C16 and C2–C11=C13–C18=C20. The supplied stereoisomer has centres 1S,2R and E geometry at both internal arm double bonds. Conformers differ through single-bond rotations, not alkene isomerization.

| Path | Bond reorganization | Connected product |
|---|---|---|
| Proximal [3,3] | Break C1–C2; form C10–C13; C1–C8 and C2–C11 become double; C8=C10 and C11=C13 become single | P33, seven-membered ring; new centres 10R,13S; terminal vinyl groups retained |
| Distal [5,5] | Break C1–C2; form C16–C20; shift the four arm π bonds to C1=C8, C10=C14, C2=C11 and C13=C18 | P55, eleven-membered tetraene; four ring double bonds Z; no tetrahedral stereocentres |

Clean mapped MOL structures retain every H: [R03](../outputs/execution_jobs/job_4cc9c471406f4ce6859c00249a91f4e2/outputs/mechanism_structures/R03_mapped.mol), [P33](../outputs/execution_jobs/job_4cc9c471406f4ce6859c00249a91f4e2/outputs/mechanism_structures/P33_mapped.mol), [P55](../outputs/execution_jobs/job_ba0ec0eec35545f999e843cf35047d50/outputs/product55/P55_mapped.mol). [Mapped drawings](../outputs/execution_jobs/job_856314606fb340f68338544dd7c31b1b/outputs/figures/mapped_products.svg) omit H only for readability. The final audit independently checks the mapped endpoint stereochemistry and C–H attachments.

## Investigation and methods

The dependency-ordered [research plan](../outputs/research_plan.md) separated conformational screening, saddle refinement, connection/state validation and final analysis. RDKit ETKDGv3/MMFF94 structures and an explicit 36-seed torsional screen generated candidate arrangements (22 distinct force-field arrangements in the expanded screen). Selected structures were optimized with r2SCAN-3c. These structures were reused in independent native ORCA NEB-TS and constrained-guess searches. Force-field energies and unsuccessful searches were not used as final activation barriers.

Five reactant arrangements and the decisive saddles/products were refined with **ORCA 6.1.1, B3LYP-D3BJ/def2-TZVP, RIJCOSX/def2/J, DEFGRID3, TightSCF and TightOpt**. Analytic Hessians establish stationary character. Both directions of the hybrid IRC were followed, then the terminal geometries were relaxed tightly. Electronic tests used unrestricted stability analysis, triplet-seeded BrokenSym(1,1) singlet attempts, and Mayer bond orders. Independent **RHF TightPNO DLPNO-CCSD(T)/def2-TZVP**, def2-TZVP/C, RIJCOSX/def2/J, VeryTightSCF, frozen chemical core (22 electrons), single points tested the energy ordering and supplied T1 diagnostics. This is not a complete-basis or canonical-CC benchmark.

All reported Gibbs quantities use **298.15 K, isolated ideal-gas molecule, 1 atm**, unscaled frequencies, ORCA quasi-RRHO entropy with reference frequency **100 cm⁻¹** and cutoff **1 cm⁻¹**. Imaginary reaction modes are not treated as stable vibrations. There is no solvent correction or conformer-ensemble entropy. Electronic energies are not free energies. The additional torsional scans use the same electronic model with ordinary constrained Opt convergence and have no thermal corrections.

All numerical parsing, structural checks, arithmetic and plots ran as managed analysis jobs in the explicitly selected `core` runtime. Native decks and logs remain in their original job directories. The structured report includes their exact paths, execution IDs and SHA256 manifest. [Barrier arithmetic code](../code/compare_evidence.py), [state/mode analysis](../code/mechanism_diagnostics.py), [scan analysis](../code/analyze_scans.py), and [final assembly/audit](../code/assemble_report.py) are reproducible from declared inputs.

## Reactant arrangements and common-reference activation demands

| Conformer | ΔE, kcal mol⁻¹ | ΔG, kcal mol⁻¹ | Four defining torsions, degrees |
|---|---:|---:|---|
| R03 | 0.00 | 0.00 | 149.6, -149.7, 179.9, -179.9 |
| R00 | 0.54 | 0.69 | 144.4, -15.3, 179.8, -179.7 |
| R02 | 1.89 | 2.12 | 3.8, -3.3, 179.4, -179.4 |
| RG10 | 5.15 | 5.36 | -2.6, -11.9, 178.6, -34.2 |
| RG18 | 8.37 | 8.56 | 5.9, -5.8, 33.3, -33.3 |


Torsions are C3–C1–C8–C10, C3–C2–C11–C13, C8–C10–C14–C16 and C11–C13–C18–C20. R03 is lowest in both E and G among the five hybrid minima. R02 presents the proximal vinyl ends while its dienes remain approximately s-trans. RG10 folds one diene; RG18 folds both to approximately ±33°. R02 and RG18 are the reactant minima reached by the respective path endpoints. All five minima have zero imaginary vibrational frequencies.

| Quantity, kcal mol⁻¹ | Proximal TS33 | Distal TS55 |
|---|---:|---:|
| DFT ΔE‡ from R03 | 14.50 | 21.27 |
| DFT ΔG‡ from R03 | **16.30** | **23.59** |
| DFT conformer preparation ΔG | 2.12 | 8.56 |
| DFT ΔG‡ above reactive conformer | 14.18 | 15.03 |
| DLPNO electronic ΔE‡ from R03 | 18.33 | 29.21 |
| DLPNO + DFT thermal composite ΔG‡ | 20.13 | 31.52 |

The common-reference construction is ΔG‡ = G(TS) − G(R03) = [G(reactive conformer) − G(R03)] + [G(TS) − G(reactive conformer)]. Thus comparing 14.18 with 15.03 alone would omit the main conformational penalty. This bookkeeping is not a unique strain/electronic energy decomposition. The composite is E_CC(TS) − E_CC(R03) + {(G_DFT−E_DFT)_TS − (G_DFT−E_DFT)_R03}. No CC conformer preparation energies were calculated separately.

Four relaxed nine-point torsional scans retained the supplied stereoisomer and complete atom inventory; all 36 constrained optimizations converged. Their **sampled electronic maxima**, relative to R03, are:

| Scan | Sampled range, degrees | Maximum ΔE, kcal mol⁻¹ |
|---|---|---:|
| arm1 | 4.0 to 150.0 | 3.86 |
| arm2 | -15.0 to -150.0 | 2.75 |
| diene1 | 33.0 to 180.0 | 11.76 |
| diene2 | -34.0 to -180.0 | 8.57 |

These checks support conformational accessibility at the electronic level, but their discrete maxima are not exact transition states, rigorous upper bounds, or Gibbs barriers. [Full scan data](../outputs/execution_jobs/job_906d3e57eb31440da444dc1693c903f8/outputs/scan_summary.json). The scan data list every sampled structure; the final audit confirms the identity checks.

## Stationary structures, connections and electronic mechanism

TS33 has one imaginary frequency, **−255.74 cm⁻¹**; TS55 has one, **−277.89 cm⁻¹**. Mode displacement analysis gives opposite signs for bridge cleavage and product-bond formation: normalized C1–C2/C10–C13 derivatives −0.202/+0.806 for TS33 and C1–C2/C16–C20 derivatives −0.119/+0.841 for TS55 (overall eigenvector sign is arbitrary). Both are chemically relevant rearrangement modes.

The hybrid IRCs contain 44 and 63 saved frames and report convergence in both directions. Their stopping geometries are **not fully optimized minima**, particularly on the shallow reactant sides; explicit subsequent relaxation is essential. The proximal forward endpoint relaxes to R02 (E = −427.405409405786 Eh) and the backward endpoint to P33 (−427.420200085317 Eh). The distal forward endpoint relaxes to RG18 (−427.395072635095 Eh); its backward endpoint gives the fully optimized/frequency-checked P55. Independent minimum/frequency calculations reproduce these structures. The small endpoint energy differences from the tabulated stationary calculations are numerical optimization differences; the table consistently uses the frequency-bearing structures.

Native paths and endpoint records: [IRC33 input](../outputs/execution_jobs/job_6477c0e4740e4abf9afaeeff58def0a7/input.inp), [IRC33 trajectory](../outputs/execution_jobs/job_6477c0e4740e4abf9afaeeff58def0a7/input_IRC_Full_trj.xyz), [IRC55 input](../outputs/execution_jobs/job_abe65c6033a64eb88f32efd38581962a/input.inp), [IRC55 trajectory](../outputs/execution_jobs/job_abe65c6033a64eb88f32efd38581962a/input_IRC_Full_trj.xyz), [endpoint validation](../outputs/execution_jobs/job_5786b16fca864c508f579ce76077ecae/outputs/endpoint_validation.json). The structured records link each native log and relaxed structure.

![Bond changes along the native IRC segments](../outputs/execution_jobs/job_856314606fb340f68338544dd7c31b1b/outputs/figures/irc_distances.png)

The paths show coupled bridge opening and new-bond formation through one saddle, with no intervening minimum established. This supports **concerted, asynchronous** descriptions: a six-electron proximal [3,3] reorganization and a ten-electron distal [5,5] reorganization. It does not establish that every possible stepwise route is absent. Bond orders quantify asynchronous progress rather than requiring all bonds to change equally at the saddle.

The closed-shell interpretation is supported by calculated state evidence, not the requested spin label. UKS solutions at R03, TS33 and TS55 have ⟨S²⟩ ≈ 0 and positive lowest stability eigenvalues **0.06499, 0.04757 and 0.02564 Eh**. Tests on both sides of each IRC remain stable (lowest eigenvalues **0.01866–0.08954 Eh**) with ⟨S²⟩ ≈ 0. Deliberate BrokenSym(1,1) attempts collapse to the singlet closed-shell solution at all three structures. Their logs also contain the preparatory high-spin state; its ⟨S²⟩ near 2 is not the final singlet diagnostic. DLPNO T1 diagnostics are **0.01086, 0.01072 and 0.01080**, respectively, consistent with predominantly single-reference character. Together these tests support predominantly closed-shell paths, while not constituting a full multireference or spin-surface survey. [Electronic and mode diagnostics](../outputs/execution_jobs/job_4cc9c471406f4ce6859c00249a91f4e2/outputs/mechanism_diagnostics.json).

## Why the bridge-connected organization matters

| Structural measure | R03 | R02 | RG18 | TS33 | TS55 |
|---|---:|---:|---:|---:|---:|
| C1–C2, Å | 1.541 | 1.561 | 1.560 | 2.266 | 2.272 |
| C1–C3–C2, degrees | 61.59 | 62.83 | 62.78 | 97.66 | 97.88 |
| C10···C13, Å | 5.308 | 3.443 | 3.456 | 2.198 | 2.814 |
| C16···C20, Å | 9.046 | 5.235 | 4.717 | 3.141 | 2.417 |

The other two bridge bonds remain approximately **1.505–1.507 Å** at both saddles. The bridge therefore keeps both arms tethered while C1–C2 opens and the C1–C3–C2 angle widens by about 36°. This geometrical opening permits the proximal π systems to reorganize without requiring both entire dienes to fold. The distal transition structure requires folded diene torsions near **+27.95°/−27.92°**, compared with **−158.68°/+158.73°** at TS33. That additional organization is reflected in the 8.56 versus 2.12 kcal mol⁻¹ reactant preparation costs.

| Mayer bond order | R03 | TS33 | TS55 |
|---|---:|---:|---:|
| C1–C2 | 0.816 | 0.155 | 0.128 |
| C1–C3 / C2–C3 | 0.903 / 0.903 | 0.943 / 0.943 | 0.936 / 0.936 |
| C1–C8 / C2–C11 | 1.025 / 1.025 | 1.733 / 1.733 | 1.708 / 1.708 |
| C8–C10 / C11–C13 | 1.808 / 1.808 | 1.140 / 1.140 | 1.165 / 1.165 |
| C10–C14 / C13–C18 | 1.073 / 1.073 | 1.088 / 1.088 | 1.442 / 1.442 |
| C14–C16 / C18–C20 | 1.814 / 1.814 | 1.796 / 1.796 | 1.462 / 1.463 |
| C10–C13 | <0.1 printed threshold | 0.485 | 0.196 |
| C16–C20 | <0.1 printed threshold | <0.1 printed threshold | 0.336 |

These orders come from the stable UKS runs, not the mixed high-/low-spin blocks in BrokenSym logs. TS33 chiefly reorganizes the proximal six-electron circuit while retaining terminal vinyl π bonding. TS55 distributes the changes along both complete arms and forms a weaker, longer terminal contact at its saddle. The bridge bond is already strongly weakened at either saddle, but a predominantly closed-shell solution remains stable: bridge stretching alone does not establish a diradical intermediate. This is quantitative local structural/electronic evidence, not an isolated strain-energy calculation or an aromaticity measurement.

## Endpoint thermochemistry and arithmetic

| Structure | E, Eh | G, Eh | ΔE from R03, kcal mol⁻¹ | ΔG from R03, kcal mol⁻¹ |
|---|---:|---:|---:|---:|
| R03 | -427.408420819078 | -427.23200298 | 0.00000 | 0.00000 |
| R00 | -427.407564196084 | -427.23090105 | 0.53754 | 0.69147 |
| R02 | -427.405408258878 | -427.22862038 | 1.89041 | 2.12261 |
| RG10 | -427.400216718473 | -427.22346334 | 5.14815 | 5.35871 |
| RG18 | -427.395074433716 | -427.21836472 | 8.37498 | 8.55814 |
| TS33 | -427.385312921192 | -427.20602209 | 14.50042 | 16.30325 |
| TS55 | -427.374526283056 | -427.19441607 | 21.26914 | 23.58614 |
| P33 | -427.420203141984 | -427.23953087 | -7.39352 | -4.72382 |
| P55 | -427.428544062854 | -427.24553446 | -12.62753 | -8.49113 |


For each isomerization **3a(R03) → P**, stoichiometry is one neutral C11H14 molecule on each side. ΔE_rxn = [E(P) − E(R03)] × 627.5094740631 kcal mol⁻¹ Eh⁻¹, and ΔG_rxn uses the same subtraction of G. For P33, (−427.420203141984 + 427.408420819078) × 627.5094740631 = **−7.39352 kcal mol⁻¹**; ΔG = **−4.72382 kcal mol⁻¹**. For P55, (−427.428544062854 + 427.408420819078) × 627.5094740631 = **−12.62753 kcal mol⁻¹**; ΔG = **−8.49113 kcal mol⁻¹**. P55 is more stable in this calculation but is formed over the higher forward saddle. Product stability is not the selection criterion. No height above an unrelated optimized product is labeled a reverse barrier.

## Failed and withdrawn explorations

The initial proximal NEB search converged numerically to an unintended H–H elimination geometry (H6···H7 about 0.825 Å); its high native energy is not a [3,3] activation barrier. A different proximal constrained guess and the RG21 distal guess also migrated H or changed topology and were rejected. The queued follow-up to the bad proximal guess was cancelled before execution; its inaccessible result index was not reconstructed or resubmitted. The NEB55tc search failed at its iteration cap. NEB55cc and NEBDA had native TS nonconvergence/property errors despite recorded process success. A distal endpoint property calculation also failed; its replacement used a different, completed hybrid-IRC endpoint. A diagnostics parser failed on a Hessian comment and was corrected in a new analysis job.

The targeted cycloaddition saddle was not accepted as a competitor from supplied E,E 3a. Its screening IRC produced new C8–C20 and C10–C11 bonds and connected to an **E,Z reactant** (C11=C13 is Z), while retaining the bridge stereocentres. The hybrid continuation was cancelled after this identity check. Its saddle height, stability calculation and correlated energy are excluded from the kinetic comparison. [Definitive stereochemical check](../outputs/execution_jobs/job_3c1f627090dc47cc89cea75791fd4cfb/outputs/da_stereo.json). This withdrawal neither excludes all intramolecular cycloadditions nor supplies a barrier for alkene isomerization.

## Scope, uncertainty and evidence completeness

The required local comparison is supported by two connected product-forming saddles, five candidate reactant minima, product stereochemistry, vibrational and path evidence, explicit state diagnostics, and a correlated energy-ordering check. The conformer search and mechanism search are finite. R03 is the lowest **found**, not a proven global minimum. The sampled torsional scans are supplementary and do not provide exact conformational free-energy barriers or a complete kinetic network. The common-reference comparison assumes accessible reactant conformations and does not predict an experimental rate or product fraction.

Absolute barriers are method-dependent: the DLPNO correction raises both and increases their difference. Agreement in ordering is meaningful, but the difference between methods is not a calibrated confidence interval. Low-frequency quasi-RRHO entropy, finite basis/PNO approximations, missing solvent and incomplete conformational sampling remain limitations. No independent hindered-rotor treatment, multireference calculation, isolated strain-energy decomposition or complete alternative stepwise network was performed. The evidence supports the stated local preference without those broader claims.

The final managed audit checked native energies/Gibbs values, convergence, frequency counts, charge/multiplicity, connected endpoint stereochemistry and unchanged C–H attachments against the source records. It also checked the 36 torsional samples. Accessible recorded resource totals before final report assembly: 71 native engine starts and 19 analysis executions; summed job durations 80.85 h (overlap counted per job). These accounting totals are not elapsed research time. The unavailable cancelled-job index contributes no scientific evidence.

The machine-readable [results](results.json) provide the scientific records, numerical result definitions, claim-to-evidence links, decisions, validity checks and artifact hashes. Native paths and mapped structures are retained in place; failed calculations remain distinct from supported evidence.
