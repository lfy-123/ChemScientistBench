# Computational investigation of Ir-catalyzed diaza[6]helicene formation

This report answers the mechanistic question within a full-molecule, neutral-singlet Ir model. The calculations support a connected hydroxo-assisted C–H activation, alkyne insertion and C–N closure sequence that creates the specified six-membered ring. They do not reproduce the isolated M product quantitatively: the chiral ligand favors the sampled M-leading insertion geometry, but sampled equilibrated closure favors P, while attempts to establish a downhill M conformer/commitment path are unresolved. The observed 82% yield, 91% ee and M assignment remain experimental facts, not fitted or calculated outputs.

The calculated bond-forming sequence is hydroxo-assisted aryl C–H metalation, diphenylacetylene insertion into Ir–C, and C–N reductive elimination. Each elementary transformation has a first-order saddle, a reaction-mode frequency, bidirectional native IRC and framework/connectivity evidence. The product of closure is a **metal-associated annulated skeleton**; dissociation to neutral C35H22N2 is a separate favorable thermodynamic step. Balanced energy joins do not establish barriers for aquo/alkyne exchange, conformer exchange, or product release. They are not one uninterrupted path.

## Conditions, molecular boundary and electronic states

The supplied experiment uses substrate 0.10 mmol, diphenylacetylene 0.20 mmol, [CpIrCl2]2 (5 mol% dimer), ligand (20 mol%), AgOTf (2.5 equivalents), H2O (10 equivalents), CH2Cl2 (1.0 mL), Ar, 50 °C, 36 h. The supplied 82% isolated yield, 91% ee and M X-ray assignment are observations, not rates or calculations. No turnover-law fitting is performed.

S denotes the supplied N1–H substrate, A diphenylacetylene, L the full specified axial nitrile–phosphine oxide enantiomer, and Cp the full **1-tert-butyl-2,3,4,5-tetramethylcyclopentadienyl** ligand. All geometries were constructed independently. No Cp* substitution or organic-ligand truncation is used. Atom labels are retained solely for mapping. Six fused-ring centroid screw volumes distinguish M and P; the ligand's prescribed positive oriented-volume sign is audited independently. For unclosed inserted species, “M-leading” denotes continuity into a validated M annulated endpoint, not an independently assigned configurationally stable product.

The principal reactive boundary is neutral singlet CpIrIII(S−2H)L: Cp−, a C,N-dianionic substrate and neutral nitrile-bound L balance IrIII. Low-spin d6 IrIII and closed-shell d8 IrI motivate multiplicity one. This is a selected electronic-state/speciation hypothesis, not a spin-state or full speciation survey. AgOTf/H2O motivates halide removal and aquo/hydroxo hypotheses, but Ag, triflate and explicit bulk solvent are outside the molecular boundary. Aquo/alkyne and nitrile coordination can create crowded, formally overcoordinated states; their energetic uncertainty is material.

The illustrative entry inventory is

`S + CpIrIII(OH)2L → CpIrIII(S−2H)L + 2 H2O`.

It balances substrate N–H and aryl C–H removal but is **not** a computed complete precursor-activation mechanism. The actual tested C–H transformation is

`CpIrIII(OH)(S−H)L → CpIrIII(H2O)(S−2H)L`.

The thermodynamic join to insertion is

`CpIrIII(H2O)(S−2H)L + A → CpIrIII(S−2H)(A)L + H2O`.

Insertion conserves all atoms and the charge. It forms S:11–A:8, after which closure forms S:3–A:7:

`inserted CpIrIII(S+A−2H)L → CpIrI(L)(P)`;

`CpIrI(L)(P) → CpIrI(L) + P`.

The neutral product is C35H22N2. The selected boundary ends at a reduced IrI fragment. No catalyst regeneration or unbalanced hidden H2 is included. Replacement of L by the aquo control is balanced as `complex-L + H2O ⇌ complex-H2O + L`; reservoirs cancel in each local activation difference.

## Methods, numerical references and validation

The dependency-ordered plan and revisions are retained in `research/plan.md`. Scientific computations and parsing used managed Chemistry MCP jobs. Authored analysis used exactly one selected runtime, **core**, with declared NumPy/RDKit dependencies and JobContext named inputs/outputs. Scientific interpreters were not launched through the shell. Full native inputs, logs, Hessians, geometries and IRC trajectories are retained under `research/`; execution receipts and source paths resolve through the provenance index.

GFN2-xTB/ALPB(CH2Cl2) supplies the principal stationary geometries and electronic energies. pysisyphus 1.0 RS-P-RFO saddle searches and EulerPC IRCs use explicit charge 0 and multiplicity 1, electronic temperature 323.15 K, xTB accuracy 0.05, and the SCC/optimization thresholds in each retained native input. ORCA 6.1.1 XTB2 numerical frequencies provide RRHO thermochemistry at **323.15 K, 1 atm**. Saddle claims require a reaction-aligned imaginary normal mode, native bidirectional IRCs, the expected reactive-distance change and an intact spectator covalent framework. Independently refined minima are checked for negative modes. Metal connectivity is judged by distances and the actual path, not a covalent-radius cutoff alone.

r2SCAN-3c/TightSCF/CPCM(CH2Cl2) single points on xTB structures test electronic-method sensitivity. The composite definition is `Ghybrid = EDFT + (GxTB,RRHO − ExTB)`. These are **not DFT stationary barriers**. r2SCAN-3c uses its native composite basis/ECP, dispersion and gCP treatment; no hand-selected mixed basis is substituted. Seven full-molecule DFT saddle refinements were cancelled before convergence and are used only as negative diagnostics.

`ΔG‡local = [G(TS) − G(its own IRC-reactant minimum)] × 627.5094740631 kcal mol−1 Eh−1`.

A common-composition discrimination is instead `ΔΔG(M−P) = G(TS_M) − G(TS_P)`. Positive values favor P only under the appropriate equilibrating-precursor assumptions. Subtracting two local barriers with different reactants is not this quantity.

The 50 and 100 cm−1 sensitivity alternatives floor only low-frequency vibrational entropy. They are not full quasi-RRHO treatments or statistical error bars. The per-species 1 atm→1 M correction at 323.15 K is `RT ln(RT c°/p°) = +2.1048757276 kcal/mol`; it cancels for unimolecular local barriers and the balanced two-species exchange. Concentrations/speciation are not converted into an experimental overall rate. A managed coordinate-mapped audit of directional IRC trajectories compared energies against the combined trajectory and independently computed TS energy. The 11 central C–H, insertion and closure paths all descend from their TS in both directions within 1e-6 Eh tolerance; framework and endpoint audits remain separate requirements.

## Native evidence and local activation difficulty

All energies in this table are kcal/mol, relative to each transformation's own verified reactant. The central values are xTB RRHO; the last column gives the 50/100 cm−1 entropy alternatives.

| Transformation | Local ΔG‡ | Entropy alternatives |
|---|---:|---:|
| Hydroxo-assisted aryl C–H activation | 19.8370 | 19.2997 / 18.2969 |
| Nitrile-bound M-leading insertion | 11.9716 | 11.5668 / 11.3123 |
| Nitrile-bound P-leading insertion | 18.4455 | 18.2859 / 18.1566 |
| Aquo insertion control | 8.7560 | 8.9683 / 8.7407 |
| Direct M C–N closure | 9.3082 | 10.2096 / 10.2556 |
| Direct P C–N closure | 11.6601 | 11.2324 / 11.2740 |
| Alternative nitrile M180 closure | 16.9024 | 16.3023 / 16.0616 |
| Alternative nitrile P180 closure | 17.5999 | 18.4117 / 18.6481 |
| Original validated P closure | 18.5973 | 20.1817 / 20.5631 |
| Aquo closure control | 5.2988 | 4.6921 / 4.9213 |
| O-associated M closure | 16.4029 | 16.7253 / 16.6933 |

Hydroxo C–H activation has one −543.31 cm−1 H-transfer mode. A small-displacement native IRC contains 701 framework-valid frames and reaches native rms-gradient convergence in both directions. It changes C–H/O–H/Ir–C from 1.096/2.678/2.936 Å through 1.245/1.383/2.189 Å to 2.808/0.965/2.074 Å. Independent endpoint minima have no negative modes. This distinguishes the intended hydroxo pathway from a rejected earlier saddle that transferred H to Cp. The bound reaction free energy is −1.3551 kcal/mol. Sources: `OH_transfer_exact_thermochemistry.json`, `OH_small_IRC_audit.json` in `research/recovery_v2/`; the correct CH atom map is `research/connecting_paths/manifest.json`.

M-leading insertion has one −317.43 cm−1 C–C mode and an IRC connecting C–C 2.849→1.511 Å while C–N stays open. P insertion has one −284.83 cm−1 insertion mode and native endpoint evidence. The refined M insertion product is a framework-valid minimum without imaginary modes: insertion ΔG = −9.7202 and reverse insertion ΔG‡ = 21.6918 kcal/mol. It supersedes the earlier soft −9.91 cm−1 product estimate. P insertion is endergonic by +10.2729, with reverse barrier 8.1726 kcal/mol. These branches need their subsequent conformer paths before they can define competing fluxes. Sources: `insertion0_thermochemistry.json`, `refined_insertion_product_thermochemistry.json`, `extra_local_comparisons.json`.

Direct M closure has one −189.95 cm−1 C–N mode and 44 intact IRC frames connecting inserted and annulated M structures. Both repaired, independently refined endpoints are minima. Its bound reaction is −30.6524 kcal/mol. Direct P closure has one −190.35 cm−1 C–N mode; all 66 IRC frames retain P, the positive ligand axial sign and the spectator framework while C–N changes 2.552→1.494 Å. Its endpoint minima are clean and its bound reaction is −23.3755 kcal/mol. These native paths support the new six-membered ring, not merely a product guessed from its supplied identity. Sources: `direct_M_exact_thermochemistry.json`, `direct_M_repaired_audit.json`, `direct_P_exact_thermochemistry.json`, `direct_P_all_IRC_audit.json` where retained under `research/recovery_v2/`.

The alternative M180/P180 closure paths independently form C–N (2.495→1.419 and 2.512→1.421 Å) with one −374.50/−472.58 cm−1 closure mode. M180's product retains soft −18.17/−3.34 cm−1 modes, so its reaction free energy is provisional; its verified reactant and saddle support the local forward barrier. That soft product is not used for the final direct-M release boundary.

The largest **raw xTB forward local barrier** tested here is hydroxo C–H activation, 19.84 kcal/mol. It precedes insertion discrimination. This is a statement about the selected tested pathways, not an experimental turnover-limiting assignment. Entropy floors can make the original P closure larger. More seriously, the C–H hybrid DFT-SP/xTB-thermal estimate is only 2.2730 kcal/mol (DFT electronic difference 6.0631), so the ranking is not robust across electronic methods.

## Controlled ligand effect

The matched control replaces L with water and preserves Cp, reactive partners, solvent, charge, multiplicity, temperature and thermochemical convention. The aquo insertion has one −226.73 cm−1 C–C mode, native C–C 2.733→1.510 Å connectivity and clean endpoint minima. Aquo closure likewise has native saddle/IRC evidence. An achiral water model has mirror-related helicity channels; the single optimized control route does not by itself calculate an experimental racemate.

| Comparable local activation quantity | xTB RRHO | DFT SP + xTB thermal |
|---|---:|---:|
| L, M-leading insertion | 11.9716 | 20.9285 |
| Aquo insertion | 8.7560 | 22.0246 |
| L − aquo insertion | +3.2156 | −1.0961 |
| L, direct M closure | 9.3082 | 29.8516 |
| L − aquo direct M closure | +4.0094 | +24.6437 |
| L, P180 closure | 17.5999 | 32.2471 |
| Aquo closure | 5.2988 | 5.2079 |
| L − aquo closure | +12.3011 | +27.0392 |

The insertion ligand effect changes sign with method; no robust insertion acceleration/inhibition claim follows. Both tested closure comparisons penalize the full ligand. The direct-M comparison uses its own verified IRC reactant and gives L-minus-aquo +4.0094 kcal/mol (+5.5174/+5.3343 with entropy floors); the corresponding hybrid difference is +24.6437 (+26.1518/+25.9686). A universal “the chiral ligand lowers the barrier” explanation is unsupported. These are **local** effects in selected species; uncomputed populations and precursor activation prevent conversion to an overall experimental ligand effect. Sources: `DFT_local_comparisons.json`, `direct_M_aquo_comparison.json` and the matched native thermochemistry.

## Helicity discrimination and commitment

For the sampled common-composition insertion saddles, `G(TS_M)−G(TS_P) = −1.7282 kcal/mol` (−1.2005/−1.3062 with entropy floors). The r2SCAN-3c electronic difference is −9.3711 and the hybrid difference −9.5539 kcal/mol. Both methods favor the M-leading insertion orientation, although their magnitudes differ substantially. These are calculated competing formation free energies, not differences between local barriers.

A frozen-fragment decomposition explains the molecular discrimination. The full ligand and remainder retain each saddle's geometry; the remainder includes Ir, Cp, substrate and alkyne. Both fragments are neutral singlets. At xTB, M−P is −1.5454 electronically: frozen ligand +0.8995, frozen remainder +3.4877 and interaction −5.9326 kcal/mol. At r2SCAN-3c, the corresponding values are −9.3711, +1.2882, +1.3863 and −12.0456. Thus more favorable **net ligand–remainder interaction** offsets the unfavorable frozen conformer contributions in M in both models. These are relative frozen-conformer contributions, not absolute strain energies or an isolated hydrogen-bond energy.

At the M/P insertion saddles Ir–N(nitrile) is 1.916/2.022 Å; the shortest Cp–organic heavy contact is 3.205/3.049 Å, consistent with more crowding in this P geometry. The nearest P=O…organic-H contact is 3.333/2.494 Å, shorter in P. This shows why one short contact cannot alone explain net M stabilization. The specified ligand's axial sign is retained throughout the validated native paths. Sources: `insertion_fragment_decomposition.json`, `insertion_fragment_DFT_decomposition.json`, `contacts_and_insertion3_audit.json`.

Closure alone gives the opposite common-reference preference. M180−P180 is +0.4079 kcal/mol at xTB (+0.2879/+0.1096) and +5.3109 hybrid. The direct M−P closure saddle difference is +20.2965 xTB and +40.9708 hybrid. Local M and P closure barriers cannot replace these common-reference differences. The tested O-associated M closure does not rescue this hypothesis: it lies +21.9018 xTB/+24.6573 hybrid above nitrile P180, and +41.0213 hybrid above direct P. This rejects an equilibrated **sampled closure-only** account of observed M, while leaving unsearched species/conformers possible.

At xTB, M insertion is followed by a lower direct-closure saddle and has a substantial reverse-insertion barrier. The DFT sensitivity reverses the relative placement: direct M closure TS lies +25.1202 kcal/mol above the M insertion TS, versus −10.4718 at xTB. Thus kinetic commitment is itself method-sensitive. Explicit conformer and inversion paths, not the endpoint ee, must decide whether early insertion discrimination survives.

The observed 91% ee would correspond to `RT ln[(1+0.91)/(1−0.91)] = 1.96185 kcal/mol` only for an appropriate two-channel model. That number is not used as a computed barrier, a calibration target or a replacement for network kinetics. The calculations support a molecular candidate for early M discrimination; they do not yet quantitatively reproduce isolated-product ee.

The standalone same-M conformer saddle search exhausted 200 cycles and its diagnostic frequency calculation has **no imaginary mode**, ruling it out as a saddle. The standalone same-P search also exhausted 200 cycles and has two soft negative modes, −8.79/−4.23 cm−1; it is not a validated first-order saddle. A tangent-selected M conformer candidate has one −34.39 cm−1 mode, but its original bidirectional IRC trajectory rises by approximately 15 kcal/mol above the candidate TS. Its 15 framework-valid frames remaining M therefore do **not** establish a reaction path. A smaller 1e-7 Eh displacement EulerPC attempt stops at one frame per direction under native energy convergence and also fails to establish a connection. The corrected ORCA 6.1.1 XTB2 IRC reused that TS and its numerical Hessian, with `DE_Init_Displ=0.0001 Eh`, tighter gradient thresholds and 300 maximum steps. Both directions reached the iteration limit; the managed job observations additionally report unconverged SCF and no final frequency block. Its normally terminated process is not a validated IRC and does not restore the M conformer connection. The tighter inversion search exhausted its cycle limit, placed its highest image at an endpoint, and has incomplete image energies. These outcomes and exact native logs/trajectories are retained under `research/recovery_v2/orca_conformer_irc/` and in `exhausted_conformer_refinements.json`, `M_conformer_candidate_frequency.json`, `P_conformer_candidate_frequency.json`, `M_conformer_tangent_frequency.json`, `M_conformer_tangent_IRC_audit.json`, `native_irc_energy_audit.json` and `tight_inversion_NEB_audit.json`. No commitment probability or predicted ee is assigned from these searches.

## Balanced energetic network and released product

The balanced exchange has inventory C81H67IrN3O2P on both sides, total charge zero, singlet components and two species per side. Its reaction free energy is

`ΔGexchange = G(insertion associate)+G(H2O)−G(CH aquo product)−G(A) = +6.1875 kcal/mol`.

The entropy alternatives are +6.0554/+6.7860; a substitution activation barrier is unavailable. This thermodynamic join is not an uninterrupted IRC.

For the connected M branch, the following energies share `CH reactant + A` as zero and retain H2O explicitly after exchange. Values are kcal/mol at 323.15 K, 1 M:

| State plus required reservoir | Relative G |
|---|---:|
| CH reactant + A | 0 |
| CH TS + A | +19.8370 |
| CH aquo product + A | −1.3551 |
| M insertion associate + H2O | +4.8324 |
| M insertion TS + H2O | +16.8040 |
| Refined M inserted minimum + H2O | −4.8879 |
| Direct-M closure reactant + H2O | −2.9761 |
| Direct-M closure TS + H2O | +6.3321 |
| Bound M annulated skeleton + H2O | −33.6285 |
| CpIrI(L) + neutral P + H2O | −53.0429 |

The two inserted minima have the same M-leading fold and differ by 1.9118 kcal/mol in RRHO G. Their intact ten-image conformer NEB has a 2.3561 kcal/mol forward **electronic** height; a stationary saddle is required before this becomes an activation free energy. Water/alkyne substitution and product dissociation likewise have no computed barriers. Consequently this table is a balanced thermodynamic network, not an overall activation or turnover profile.

For the actual direct-M bound conformer, release arithmetic is

`ΔGrelease(1 atm) = [−133.24573967 − 91.67646794 − (−224.88791452)] Eh × 627.5094740631 = −21.51924 kcal/mol`;

`ΔGrelease(1 M) = −21.51924 + 2.10488 = −19.41436 kcal/mol`.

The isolated fragment/product conformers provide thermodynamic support for release. They do not supply a release TS. Sources: `connected_M_profile.json`, `balanced_network_refined.json`, native reservoir optimizations/frequencies and neutral-product/fragment records.

## Exclusions, uncertainty and retained research

Historical bN “M closure” was rejected because its purported forward endpoint left C–N open. A C–H saddle transferring H to Cp was also rejected. Other discarded preparations broke phenyl bonds, formed unwanted ligand–alkyne bonds or had unconverged/multiple-negative-mode endpoints. An optimizer process exiting zero is not chemical validation. Constrained scan maxima, failed NEBs and exhausted saddle searches are retained as negative search results, never activation barriers. The generic audit's `NEB_converged` field is inapplicable to an IRC; native IRC convergence and actual connections are used.

Dominant uncertainties are reactive speciation and coordination, semiempirical Ir energetics, finite conformer sampling, incomplete explicit solvent/ion/proton networks and commitment between insertion and closure. Electronic-method differences exceed the entropy sensitivity and prevent small numerical differences being treated as precise physical predictions. No complete precursor activation, catalyst regeneration, generality, photophysics or experimental turnover law is claimed.

The reconciled pre-resumption snapshot contains 519 completed jobs (473 success, 28 failed, six partial_success and 12 cancelled). Subsequent work added coordinate-resolved IRC auditing, cancelled-DFT log parsing, provenance reconciliation and one corrected ORCA conformer IRC. The ORCA run terminated normally after reaching its maximum IRC iterations in both directions, with unconverged SCF and no final frequency block; it is therefore a negative conformer-connection test. Each job's execution state is distinct from chemical validity. Seven original full-molecule r2SCAN-3c geometry refinements are cancelled; the managed log audit finds no converged optimization or final frequency block, so their intermediate energies are not barriers. Requested per-job resources stayed within the 48 CPU/204800 MiB/0 GPU envelope. The ORCA IRC used 4 CPU/8000 MiB for 6233 s and the managed audits used 1 CPU/2000 MiB each. For the broader 519-job history, full descendant CPU accounting is unavailable; actual total CPU-hours are therefore not inferred.
