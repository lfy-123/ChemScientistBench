# Local hydride transfer to D4/D5 oxocarbenium ions: supported findings and unresolved questions

## Executive answer

This study separated **hydride-transfer formation** from **independent neutral-product thermodynamics**. It did not establish validated activation free energies for all six cation/borohydride/face channels, so it does **not** provide a quantitative kinetic explanation of the measured D4/A, D4/B, or D5/A stereoisomer ratios or of their changes.

The supported results are:

1. Computed borane–water electronic binding is much stronger for A than for B or C: −11.46, −6.40, and −6.31 kcal mol−1, respectively. Thus A − B = −5.06 kcal mol−1, whereas B − C = −0.09 kcal mol−1. This metric alone cannot explain the different K4 outcomes for B and C and is not a measure of hydride-donor formation, hydride-transfer activation, conversion, or furan suppression.
2. Frequency-based selected-representative product calculations at 353.15 K give D4 trans − cis = **+2.19 kcal mol−1** (cis lower) and D5 trans − cis = **−2.86 kcal mol−1** (trans lower). These are not complete conformer-ensemble free energies and are not product-ratio predictions.
3. The D5 representative product preference has the opposite sign to the strongly cis-enriched experimental endpoint. Product stability therefore cannot be invoked as the origin of that enrichment. The missing accepted D5/A/cis transition state prevents a kinetic alternative from being quantified.
4. A D5/A/trans GFN2-xTB saddle has one relevant imaginary mode and an IRC connecting trans-product-like and reactant-like structures. D4/A/trans and D4/B/cis paths also have direct connectivity evidence. The D4/A/cis and D4/B/trans records remain provisional under the stated TS/minimum acceptance criteria.
5. Provisional conformer-local D4 barriers give the **wrong sign** relative to the experimental cis enrichment. They should be treated as diagnostics of unresolved saddle/reference/model problems, not as evidence against the observations or as a robustness result.

The experimental observations below are contextual endpoints only; none was used as a fitting target.

| System | Observation |
|---|---|
| D4/A | 94% isolated yield, 10:1 cis:trans |
| D4/B | 31% isolated yield, 20:1 cis:trans |
| D5/A | 84% isolated yield, cis:trans >20:1 (lower bound) |
| K4/A | endpoint 1H NMR: 66% cyclic ether, 6:1 cis:trans, 31% furan |
| K4/B | endpoint 1H NMR: 48% cyclic ether, 11:1 cis:trans, 2% furan |
| K4/C | endpoint 1H NMR: 30% cyclic ether, 11:1 cis:trans, <1% furan |

## 1. Molecular definitions, states, and stoichiometry

A = B(C6F5)3; B = B(C6F5)2(2,6-Cl2-C6H3); C = B(2,3,5,6-F4-C6H)2(2,6-Cl2-C6H3), with H para to boron on each tetrafluoroaryl ring. D4 and D5 oxocarbenium ions are C16H15O+ and C17H17O+, respectively (+1 singlets). A/B borohydrides are −1 singlets. Each associated cation–borohydride model is a neutral closed-shell singlet. The supplied cation stereocentre is an arbitrary enantiomer; no experimental enantiopurity is assumed.

The balanced local event for each face is

`oxocarbenium_Dn+ + borohydride_X− → ether_Dn(cis or trans) + borane_X`.

Atom labels used in geometry audits are zero-based: D4/A C2 = 1, B = 32, transferred H100 = 66; D4/B C2 = 1, B = 32, H100 = 63; D5/A C2 = 1, B = 35, H100 = 69. Neutral D4 ether is C16H16O with 120 electrons; its product slice must include H100. D4 and D5 absolute product energies were never subtracted because their compositions differ by CH2.

Definitions used throughout:

- `ΔΔG‡ = G‡(trans) − G‡(cis)`; positive values favor cis formation.
- `ΔΔG°product = G(trans ether) − G(cis ether)`.
- `ΔΔΔG‡(A→B) = ΔΔG‡(B) − ΔΔG‡(A)`.
- `ΔG°rxn = G(ether) + G(returned borane) − G(oxocarbenium) − G(borohydride)`.

A complete frequency-verified separated-fragment reference set was not obtained; therefore no final balanced `ΔG°rxn` series is reported. Product-only differences are valid because they compare the same neutral formula.

## 2. Methods and acceptance criteria

Product conformers were sampled with CREST/GFN2-xTB. DFT product structures were optimized with ORCA 6.1.1 using r2SCAN-3c and SMD diethyl ether. Neutral products had charge 0 and multiplicity 1. Graph checks and CIP signed-volume tests reassigned relative configuration independently of the original conformer labels. Duplicate minima were clustered so that repeated CREST structures were not counted as independent thermodynamic contributions.

Formation pathways used neutral associated pairs at GFN2-xTB with ALPB `ether`, explicit charge 0 and multiplicity 1. Pysisyphus saddle searches/optimizations and IRC calculations were followed by native xTB Hessians and GoodVibes quasi-RRHO thermochemistry at 353.15 K (solution standard state 1 mol L−1, Grimme low-frequency treatment, 100 cm−1 cutoff). A TS was accepted only with optimization convergence, one relevant imaginary mode, and path/connectivity evidence. A converged optimization, scan maximum, small imaginary mode, or IRC endpoint alone was not sufficient. IRC forward/backward names were not assumed to identify product/reactant; geometries were inspected directly.

CPME is not supported by the installed xTB ALPB choices. `ether` is therefore a disclosed proxy for CPME in the formation model. SMD diethyl ether is likewise an approximation to the experimental medium. D4/D5 thermochemistry was evaluated at 353.15 K (80 °C). K4-context thermochemistry would require 323.15 K (50 °C), but no K4 formation/free-energy mechanism was completed.

## 3. Independent neutral-product thermodynamics

CREST supplied 5 D4-cis, 22 D4-trans, 17 D5-cis, and 18 D5-trans candidates. Sixty-two product DFT optimizations were submitted. Graph/CIP analysis found no CIP-label mismatches. D4 cis c01/c02 represent the same lowest cluster; c00 and true c03 are separate representatives. D5 cis c05/c00 are the same lowest cluster and must not be double counted. D5 trans c00 and true c01 are separate.

Selected quasi-RRHO Gibbs energies at 353.15 K are:

| Product representative | G (Eh) | Frequency qualification |
|---|---:|---|
| D4 cis c01 reoptimized | −694.184955650120 | no imaginary modes |
| D4 cis c00 | −694.183366512302 | no imaginary modes |
| D4 cis true c03 | −694.184684993617 | no imaginary modes |
| D4 trans c01 cleanup | −694.181461200148 | one small −8.57 cm−1 mode |
| D5 cis c05 | −733.459486555528 | no imaginary modes |
| D5 cis c00 | −733.459546083250 | no imaginary modes |
| D5 trans c00 | −733.464110733045 | no imaginary modes |
| D5 trans true c01 | −733.462547319155 | one small −20.71 cm−1 mode |

Using the reoptimized D4 c01 representatives:

`ΔΔG°product(D4) = 627.5095 × [−694.181461200148 − (−694.184955650120)] = +2.19 kcal mol−1`.

Using the lowest selected D5 trans c00 and the c00/c05 cis cluster:

`ΔΔG°product(D5) = 627.5095 × [−733.464110733045 − (−733.459546083250)] = −2.86 kcal mol−1`.

These numbers use selected representatives, not full duplicate-aware frequency-based ensembles. The small residual imaginary modes in two trans representatives, low-frequency/entropy sensitivity, incomplete frequency coverage of all clusters, and implicit-solvation warnings limit precision. Earlier one-conformer estimates were approximately +1.12 and −2.97 kcal mol−1 for D4 and D5, respectively, showing model/conformer sensitivity. True D4 cis c03 has no imaginary modes; its raw ORCA Hessian and lowest real modes (20.47 and 23.78 cm−1) are preserved at the path indexed in `results.json`.

**Interpretation:** D4 cis enrichment is qualitatively consistent with a more stable cis representative, but that does not establish thermodynamic control. D5 representative trans stability directly rules out a simple explanation in which the observed cis enrichment merely reflects the more stable isolated neutral product. No product-stability ratio is equated with the measured formation ratio.

## 4. Formation pathways

### 4.1 Geometric connectivity

The D5/A/trans saddle has C2–H100 = 1.33166 Å, B–H100 = 1.47016 Å, and B–H–C = 162.09°. Its forward endpoint has C2–H100 = 1.10219 Å and B–H100 = 3.83547 Å (trans product-like); its backward endpoint has C2–H100 = 2.70730 Å and B–H100 = 1.19053 Å (reactant-like). This is the clearest validated xTB hydride-transfer path in the saved evidence.

D4/A/trans and D4/B/cis also have IRC endpoint structures that directly identify hydride transfer and the expected relative configuration. D4/A/cis has connectivity evidence but its endpoint optimizations did not fully converge and the candidate has a small reaction-related mode. D4/B/trans remains a two-imaginary-mode candidate despite exact-Hessian refinement; its IRC supports connectivity of that path but does not remove the saddle-acceptance failure. D5/A/cis has no accepted TS.

### 4.2 Provisional conformer-local thermochemistry

All values below are associated-pair GFN2-xTB/ALPB-ether quasi-RRHO quantities at 353.15 K. A local barrier is `G(TS candidate) − G(IRC reactant-like endpoint)` for that particular associated-pair conformer. It is not a conformer-aligned Curtin–Hammett activation free energy.

| Channel | G(TS) (Eh) | G(local reactant) (Eh) | Local barrier (kcal mol−1) | Status |
|---|---:|---:|---:|---|
| D4/A/cis | −156.861237729324 | −156.868724576347 | +4.70 | provisional: small mode and incompletely converged endpoint optimization |
| D4/A/trans | −156.865476519532 | −156.871769706138 | +3.95 | one relevant imaginary mode; IRC-connected |
| D4/B/cis | −143.854365694192 | −143.861829844729 | +4.68 | one relevant imaginary mode; IRC-connected |
| D4/B/trans | −143.835289972782 | −143.840037485026 | +2.98 | not an accepted TS: two significant imaginary modes |
| D5/A/trans | −160.003208116142 | −160.012304077618 | +5.71 | one relevant imaginary mode; validated IRC connectivity |
| D5/A/cis | — | — | — | no accepted TS/reference pair |

The corresponding provisional local differences are `ΔΔG‡(A) ≈ −0.75`, `ΔΔG‡(B) ≈ −1.70`, and `ΔΔΔG‡(A→B) ≈ −0.96 kcal mol−1`. These values would favor trans formation, opposite to both experimental D4 cis enrichments. They are **diagnostic only**, because the D4/A/cis and D4/B/trans candidates do not meet the same acceptance standard and the local IRC reactant endpoints are not demonstrated to be common, conformer-aligned reference states. Consequently neither a catalyst-dependent change in discrimination nor its robustness is established.

The selected D4 product cis preference (+2.19 kcal mol−1) must remain separate from these provisional local barriers. Likewise, the validated D5 trans local path and trans product preference cannot explain the observed D5 cis enrichment without the missing cis channel and appropriate reference alignment.

## 5. Direct answers to the four questions

### Q1. What do A/B/C establish about the K4 screen?

A binds water much more exothermically than B and C in the computed electronic model, while B and C are effectively indistinguishable at this metric and precision. The different K4 cyclic-ether endpoints for B and C therefore cannot be assigned to their computed water affinity. B and C share the ortho-dichloroaryl group, but its causal role in furan suppression is only a structural hypothesis. Hydride-donor formation, hydride transfer, furan formation, and conversion were not computed for K4, so a molecular explanation of all K4 endpoints remains unresolved.

### Q2. Why is D4 cis enriched with A and B?

Independent selected-representative thermodynamics favors cis D4 by approximately +2.19 kcal mol−1 in trans − cis. This is compatible with cis being the lower isolated product, but it does not determine the formation ratio. IRC-connected D4/A/trans and D4/B/cis paths exist; the other D4 path evidence is not fully TS-compliant. Provisional local barriers have the wrong sign for the experimental cis enrichment and cannot provide a validated formation explanation.

### Q3. How does D4 discrimination change from A to B, and is that robust?

Experimentally the supplied cis:trans ratios change from 10:1 to 20:1 while isolated yield falls from 94% to 31%. Computationally, no validated `ΔΔΔG‡(A→B)` or robustness conclusion is available. The provisional −0.96 kcal mol−1 change is based on non-equivalent TS acceptance and unaligned local references and should not be interpreted as the catalyst effect.

### Q4. What is the D4/D5 ring-size effect with A fixed?

The selected product free-energy difference changes sign: D4 cis is lower by 2.19 kcal mol−1, whereas D5 trans is lower by 2.86 kcal mol−1. This establishes a qualitative ring-size effect on neutral-product stability in the chosen representatives. D5/A/trans has a validated xTB path and a +5.71 kcal mol−1 conformer-local barrier. Without D5/A/cis and aligned D4/D5 reference states, no formation-based D4/D5 selectivity contrast or physical-origin decomposition into strain, conformational entropy, or TS interactions is supported. In particular, the D5 trans-product preference cannot explain the observed cis enrichment.

## 6. Failed and incomplete work

- D4/A/cis candidate `job_62c6f43ca44d4febb6b07e54e6a9dcad` had one −25.02 cm−1 mode and IRC connectivity, but endpoint optimizations reported `Number of cycles exceeded`; it was not promoted to a fully validated kinetic reference.
- D4/B/trans candidate `job_51e56b8a40484018bacdf935780f9ee5` had −125.99 and −5.31 cm−1 modes. Exact-Hessian refinement `job_0f0dd150b70d4d2eaf50bb7f8b88cd3f` returned the same structure/modes. IRC `job_42603e3a3fa2427c9577f53705edda59` did not cure the two-mode failure.
- D5/A/trans small-trust run `job_e7b734831c0544eebe3f4fb2abaa5075` was reactant-like, not a TS.
- D5/A/cis recovery `job_b15389d27a9e469e82621b38c98c81d5` failed after 279.136962 s with an xTB calculation/postprocessing failure. Nonsmeared scan `job_fd21a5204601430eb00261b108bb4e10` failed after 201.528876 s at step 11; steps 0–10 were still rising and established no internal maximum. Original ORCA job `job_e154c605628c42bfaba110805e7a8f1c` failed after 10597.156025 s with return code 241 and `memory_limit_exceeded`.
- Long ORCA OptTS jobs `job_c628ead1b2a04271958ef9faa030c600`, `job_05972c7f4f5b49d2b633b9463ff2ab99`, and `job_1f9d6639393e4a58be796aa9a4600e2d` ended cancelled with return code 241 after approximately 25611 s each (4 CPU, 8192 MB), without converged optimization/final validated frequencies. D5/A/cis memory retry `job_7f5bc17b092148fba12588fdef3091f8` ended cancelled after 10765.999669 s (4 CPU, 65536 MB), return code −9, without a final converged result.
- Recovery diagnostics `job_927b92e960ca40a2bc083c81288d3af5`, `job_9c9416f575d042d2a3551028dc63de0f`, and `job_3660f56b0455497392b120021e1fe104` are cancelled `locate_transition_state` records with `result_missing`; they are not validated evidence and were not resubmitted to repair indexes.
- An accidental placeholder batch `job_c28a13265abc4fe3b836893b39b9d156` was rejected as `invalid_request`; no calculation ran. Earlier product-label/coordinate mismatches were corrected by recovering true c03 and D5 trans c01 from original records. A neutral-product electron-count error was corrected by retaining H100. CPME/ALPB incompatibility was handled by explicitly using the ether proxy.

The referenced native job directories retain attempted inputs, logs, status, and diagnostics. Failed calculations were not treated as scientific evidence.

## 7. Actual managed-resource use

At final recovery there were 523 recorded jobs, all terminal, with zero active and zero requiring reconciliation. The following are sampled records, not a total campaign CPU-time sum:

- A/B/C borane–water ORCA optimizations: 1934.350055, 1561.597255, and 2656.868131 s; each 4 CPU and 8192 MB.
- D5/A/trans scan-peak TS: 98.240531 s, 2 CPU, 4096 MB; IRC: 268.857843 s, 2 CPU, 4096 MB.
- Representative native xTB thermochemistry jobs: approximately 28–35 s each, 2 CPU, 4096 MB.
- GoodVibes derivations: approximately 3–4 s each, 1 CPU, 2048 MB.
- True D4 cis c03 ORCA Hessian: 1414.801422 s, 2 CPU, 8192 MB.
- Long ORCA cancellations and D5/A/cis failures: detailed in Section 6.

## 8. Reproducibility and scope

Software: ORCA 6.1.1 (r2SCAN-3c/SMD product calculations and attempted DFT refinements), xTB/GFN2-xTB with CREST (sampling, ALPB-ether formation paths and Hessians), pysisyphus (saddle optimization/IRC), GoodVibes (quasi-RRHO), and managed Python analyses using NumPy and RDKit for graph/CIP/cluster audits.

Every artifact referenced by this report is indexed in `report/results.json`; original native outputs remain at their managed paths. GoodVibes warns that implicit solvation makes enthalpy/entropy separation uncertain. The central limitations are incomplete TS coverage, unequal TS acceptance quality, non-aligned conformer-local references, incomplete full-ensemble frequencies, small residual imaginary modes, solvent approximation, and the absence of K4 hydride-donor/hydride-transfer/furan pathways. Accordingly, this submission reports supported local and product thermochemistry but does not claim a validated quantitative mechanism for the experimental selectivities.
