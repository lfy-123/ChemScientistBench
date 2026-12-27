# Rh-catalyzed cycloisomerization and [2+2] network

A computed, atom-mapped network connects the supplied allenene S to both P1 and **cis-P2**. Both branches begin with oxidative coupling of the alkene and the tether-side allene bond, forming **S1–S7** and a Rh–C2/Rh–C6 rhodacycle. P1 then forms through β-H elimination, a hydride/coordination rearrangement, and C–H reductive elimination. P2 forms through **S2–S6** reductive closure on the dicarbonyl surface. The optimized P2 endpoint retains both junction hydrogens and has the supplied cis identity, with accurate CIP R,R; its complete mirror is equivalent.

For the demonstrated r2SCAN-3c cycles, the **known-state ordered-cycle Gibbs energy spans are 34.00 kcal mol⁻¹ for P1 and 19.61 kcal mol⁻¹ for P2**, a **P1−P2 difference of +14.38 kcal mol⁻¹**. P1 is limited by hydride/coordination rearrangement relative to the substrate-loaded dicarbonyl rhodacycle B2; P2 is limited by reductive ring closure from B2. Hybrid B3LYP-D3BJ single points plus r2SCAN thermal corrections give **26.26 and 18.43 kcal mol⁻¹**, a difference of **+7.84**. In that sensitivity test P2's determining pair shifts to initial coupling from A2. The magnitude and P2 bottleneck are method sensitive, while the sampled cycles favor P2 kinetically. These are conditional spans over located saddles, not quantitative turnover rates or yields: exchange transition states, conformer populations and solution speciation are not exhaustive.

For transparency, the simple **maximum saddle heights relative to the same B2 energy zero** are also retained: r2SCAN **34.00/28.76** for P1/P2 (difference **5.24**) and hybrid **26.65/26.65** (difference **0.00**). Those diagram-coordinate differences are not forward activation energies from B2 to a saddle traversed before B2. The ordered-cycle calculation below applies the reaction-energy correction to such pairs.

## Models, numbering and energy references

The model is exactly the supplied `C=CCOCC=C=C(C)C`, C9H14O. Substrate atom IDs S1–S10 are XYZ rows 1–10. The numbering used here is explicit: alkene terminal/internal/allylic carbons are S1/S2/S3, and tether-end/central/substituted allene carbons are S6/S7/S8. These operational chemical labels are separate from JSON product numbering. Product atom IDs 1–10 map to S IDs **[9,8,10,7,1,2,3,4,5,6]**; P2 junction IDs 6 and 10 are therefore S2 and S6. H14 is the explicit hydrogen originally on S3; the persistent hydrogen/metal mapping is retained in [atom_mapping.md](../outputs/atom_mapping.md). Rh, Cl and the first CO occupy rows 25, 26, 27–28; a second CO occupies rows 29–30. ORCA indices are one less than the XYZ rows. The product cis configuration is an input identity, not a predicted preference over trans.

Native ORCA 6.1.1 calculations used **r2SCAN-3c**, TightSCF/TightOpt, neutral singlets and full Hessians, with CPCM ε=2.2099 and refractive index 1.4224 for 1,4-dioxane. The composite method includes its native dispersion/gCP corrections and Rh effective-core treatment. Initial conformers/path guesses were screened with RDKit, ASE and GFN2-xTB/TBLite; screening energies are not used as DFT barriers. Monocarbonyl and dicarbonyl minima, several coordination conformers, the bridged precursor, product complexes, and alternative chemical saddles were independently modeled. The supplied precursor was optimized as a neutral singlet **Rh2Cl2(CO)4 dimer with two bridging chlorides and four terminal C-bound CO ligands**. An early precursor with an imaginary mode was replaced by a refined minimum. No explicit solvent molecules or ionization equilibria are included. The singlet surface and sampled conformers define the supported scope; this is not an exhaustive spin-crossing or solution-speciation calculation.

Headline energies are Gibbs energies **G at 298.15 K**, using ORCA's quasi-RRHO treatment with 100 cm⁻¹ low-frequency reference. Native 1 atm ideal-gas translational terms are converted to 1 M with **+1.89433 kcal mol⁻¹ per molecule**. Solvation acts through CPCM electronic energies. Free CO has chemical potential

`μCO = G°CO(1 M) + RT ln(0.0085)`, with the activity correction **−2.82478 kcal mol⁻¹**.

Every catalytic state has one RhCl unit, one organic unit, and **two total CO molecules**. For n bound CO, define `I(X)=G(X)+(2−n)μCO`. The common zero is `½G([RhCl(CO)2]2)+G(S)`. The coefficient ½ is an atom-balanced reference conversion, not a claim about fractional molecules or precursor-dissociation kinetics. **E** denotes the electronic energy without thermal corrections, balancing missing CO using its electronic energy. **Hybrid G estimates** use B3LYP-D3BJ/def2-TZVP, def2/J RIJCOSX CPCM single points plus the same r2SCAN thermal, standard-state and CO corrections; they are not independently optimized hybrid transition states.

All subtractions are executed in the managed [complete network analysis](../outputs/execution_jobs/job_50b3329f734a4444abb79ea361e30ecf/outputs/complete_network.json), with source inputs declared in its [manifest](../outputs/complete_network_manifest.json). Neither the half-precursor reference nor B2 is asserted to be the actual predominant solution species. B2 is the lowest sampled substrate-loaded resting candidate on this inventory; the P1-bound product minimum is lower, and product/substrate activities can change resting populations.

## Connected chemistry and activation requirements

**Initial coupling.** A2 is the lowest sampled dicarbonyl substrate chelate. Its reactive conformer, obtained on the reactant side of the coupling saddle, lies 6.31 kcal mol⁻¹ higher. S1–S7 formation reduces S1=S2 and S6=S7 and creates Rh–S2 and Rh–S6 interactions, retaining S7=S8 and both terminal CO ligands. The saddle has one −303.24 cm⁻¹ chemical mode. Opposite mode displacements optimize to intact substrate and rhodacycle minima with no imaginary modes. The barrier is **9.17 kcal mol⁻¹ from the directly connected reactive chelate**, or **15.48 from lowest A2**. The monocarbonyl analogue is also connected by optimized displaced endpoints and has a −284.56 cm⁻¹ S1–S7 mode; its lowest-chelate barrier is **20.52**. Conformer penalties are included energetically, but an exhaustive conformational interconversion network is not claimed.

**P1.** CO loss provides access to the monocarbonyl rhodacycle, with `B2 → B1 + CO` costing **8.71 kcal mol⁻¹** at the stated CO activity. β-H elimination breaks S3–H14, forms S2=S3 and Rh–H14, and retains the new S1–S7 bond. The −364.58 cm⁻¹ saddle is supported by a converged two-direction IRC and optimized endpoint minima. Its barrier is **14.01 from the directly connected rhodacycle conformer**, **19.42 from lowest B1**, or **28.13 from B2** after adding the CO/conformer inventory penalty. The optimized hydride has S3–H14=2.201 Å and Rh–H14=1.573 Å; the reactant endpoint has S3–H14=1.100 Å and Rh–H14=2.868 Å. These are final optimized coordinates, not staged starting geometries.

The first hydride must rearrange its organic/metal coordination geometry to reach the lower hydride conformer. The previously tempting “HRE1” saddle is **this rearrangement**, with one −253.99 cm⁻¹ mode and hydride minima on both sides. It does not itself form C–H. Its local forward barrier is **7.51**, but its inventory height is **25.29 above B1** or **34.00 above B2**. Including it is essential: quoting only β-H elimination would understate the highest demonstrated P1 saddle. Optimized mode endpoints establish the hydride-to-hydride connection, and the lower conformer is also recovered as the reactant endpoint of the true H-transfer saddle.

The true C–H-forming saddle was found from a smooth relaxed DFT S6–H14 scan and refined without the constraint. It has one **−783.90 cm⁻¹** mode dominated by S6–H14 formation, with coupled Rh–H/organic motion. At the saddle S6–H14=1.724 Å and Rh–H14=1.571 Å. Its opposite displaced structures optimize to a hydride (Rh–H14=1.547 Å; S6–H14=2.825 Å) and a P1 complex (S6–H14=1.094 Å; Rh–H14=3.322 Å), both minima. The local barrier is **9.45** (hybrid estimate **8.57**), and the product-complex reaction free energy is **−18.90**. A finite 30-step IRC moves in the same directions but reaches MaxIter on both legs; it is supplementary directional evidence, not a converged endpoint calculation. The product graph was independently checked for expected bonds, missing hydrogens and unexpected heavy-atom contacts. Net P1 formation adds S1–S7, converts S1=S2 and S6=S7 to single bonds, creates S2=S3, and transfers H14 from S3 to S6. No atom or hydrogen is discarded.

**P2.** B2 undergoes S2–S6 closure with a **19.61 kcal mol⁻¹** barrier from lowest B2 (**19.55 from the directly connected endpoint conformer**). The saddle has one −269.12 cm⁻¹ S2–S6 mode, with S2–S6=2.091 Å and two terminal CO ligands. Optimized opposite displacements give a rhodacycle (S2–S6=2.661 Å) and a closed P2 complex (1.597 Å), both minima. The product retains H13 at S2 and H18 at S6 and passes the supplied cis stereochemical identity check. The closure-complex reaction is uphill **7.55**, but release/exchange and free-product formation make the overall reaction favorable. The native P2 IRC failed at startup; the mode/endpoints and independent graph/stereochemistry checks provide the connection evidence instead.

The one-CO closure candidate is high: **47.38 above B1**, or **36.48 above the two-CO closure saddle** on a common inventory. Its IRC closes the ring on one side and opens it on the other, as expected for a closure path. However, optimization of its product-side endpoint loses the required S6 junction hydrogen. Its apparent target-graph R,R assignment is therefore insufficient; this endpoint is excluded as evidence of supplied P2 formation. The two-CO route passes the full heavy-bond/hydrogen/stereochemical check.

**Catalytic closure and reaction thermodynamics.** Formal product/substrate exchange gives `P1·RhCl(CO) + S + CO → A2 + P1` at **−12.49 kcal mol⁻¹**, and `P2·RhCl(CO)2 + S → A2 + P2` at **−21.62**. These close the atom/ligand inventories thermodynamically, without claiming a located exchange transition state. The catalyst cancels in the net reactions: `ΔG(S→P1)=G(P1)−G(S)=−28.49`, and `ΔG(S→P2)=G(P2)−G(S)=−27.29 kcal mol⁻¹`. The corresponding electronic energies are **−33.19** and **−32.18**. P1 is thermodynamically slightly lower; this does not predict its yield.

## Competition, alternatives and physical conversions

The downstream comparison from B2 is `ΔG‡βH = 19.42460 + 8.70673 = 28.13133`, versus `ΔG‡P2 closure = 19.61352`; the β-H saddle is **8.52 kcal mol⁻¹ higher**. The full located P1 route additionally reaches the hydride rearrangement saddle at 34.00. For P2, common initial coupling has height **13.34 relative to ½precursor+S** and B2 has height **−15.42**, giving a plotted B2-reference height **28.76**. Because coupling precedes B2 in the forward cycle, this number is not a forward elementary activation from B2. The ordered-cycle span evaluates every TS/minimum pair with `δGij = I(TSi)−I(Ij)` when TS follows that minimum, and adds `ΔGr(S→P)` when TS precedes it. Thus the P2 coupling/B2 pair contributes **28.76051−27.29267=1.46784**, while initial coupling from A2 contributes **15.48103** and closure from B2 contributes **19.61352**. The maximum is **19.61**. P1's determining hydride-rearrangement saddle follows B2, so its span is **33.99843**. The comparable ordered-cycle difference is **33.99843−19.61352=14.38490**. This analysis uses 1 M substrate/product standard activities, the stated CO activity and the formal exchange reactions above. Unknown exchange or conformational barriers can raise these conditional spans, and lower unlocated paths could reduce them.

Two substantive alternative initial connectivities were computed: reverse **S2–S6** oxidative coupling and distal **S1–S8** coupling. Both have a single chemical imaginary mode (−264.83 and −268.43 cm⁻¹) and are checked with optimized opposite displacements. Their saddle requirements measured from lowest monocarbonyl A1 are **32.45** and **33.79**, respectively, versus **20.52** for S1–S7. Differences are **+11.94** and **+13.27**. After reference conversion to common A2, the requirements are **37.52**, **38.86**, and **25.59**, while the dicarbonyl S1–S7 route requires **15.48**. Thus the preferred two-CO initial saddle is lower by **22.04** and **23.38** than those sampled alternatives.

CO retention has a substantive role: comparing 20.52 (one-CO local) with 15.48 (two-CO local) omits the cost of making one-CO A1. `I(A1)−I(A2)=+5.07`, so the balanced one-CO requirement is **25.59** from A2, **10.10 above** the two-CO saddle. Hybrid estimates retain the two-CO saddle advantage (**5.80**) although A-state CO loss changes from +5.07 to −1.64. For B, the CO-loss free energy changes from **8.71 to 4.14**. These ligand-sensitive values require caution, especially near degeneracy.

Initial allylic S3–H activation was also searched. Directed TS searches relaxed to nonreactive/torsional structures. A twelve-point constrained S3–H14 extension gave a monotonic energy rise and moved H away from Rh rather than forming Rh–H. This is negative evidence for that sampled geometry and scan direction, **not** a validated C–H oxidative-addition barrier and not a general exclusion of all C–H mechanisms. No invented C–H activation energy is used to rank it. Dicarbonyl β-H/H-transfer guesses were explored; some optimized to hydride minima and the remaining low-frequency candidate lacked reaction/endpoints evidence. They are not promoted to productive barriers. The demonstrated P1 route uses one CO downstream.

The hybrid results retain lower downstream access to P2 closure (14.19 from B2) than to the β-H saddle (21.03). Hydride rearrangement has a span of **26.26** from B2, whereas P2's largest forward-cycle pair is now initial coupling from A2 at **18.43**, above closure at 14.19. Thus the hybrid ordered-cycle difference is **26.26421−18.42559=7.83863**. The saddle heights on an arbitrary B2 zero are nearly equal for coupling (26.65) and rearrangement (26.26), but their positions within the cycle differ. Both methods support a more demanding sampled P1 cycle; neither supports a precise product ratio. The shared oxidative-coupling/rhodacycle network, connected H-migration path to P1 and cis-preserving dicarbonyl closure to P2 are the chemical conclusions. Complete conformer populations, exchange rates, spin crossing and quantitative yields remain unresolved.

## Computed energy tables

The following tables are generated directly from the managed analysis. Ordered-cycle spans are reported separately from maximum plotted saddle heights in the section below. “Relative to B2” is an explicit substrate-loaded reference, not a statement that every entry is a forward elementary step from B2. `HRE1_TS` is hydride rearrangement; `P1_HRE_TS` is C–H formation. Tables retain candidates such as `P2_TS` for comparison without claiming product identity.

| State | bound CO | ΔG vs ½precursor + S | ΔG vs B2 | imaginary cm⁻¹ |
|---|---:|---:|---:|---|
| A1_2 | 1 | 2.93 | 18.35 | none |
| A2_1 | 2 | -2.14 | 13.28 | none |
| B1_0 | 1 | -6.71 | 8.71 | none |
| B2_0 | 2 | -15.42 | 0.00 | none |
| coupling1_TS | 1 | 23.45 | 38.87 | -284.56 |
| coupling2_TS | 2 | 13.34 | 28.76 | -303.24 |
| betaH1_TS | 1 | 12.71 | 28.13 | -364.58 |
| P2_TS_CO2_1 | 2 | 4.19 | 19.61 | -269.12 |
| P2_TS | 1 | 40.67 | 56.09 | -295.34 |
| reverse_TS | 1 | 35.38 | 50.80 | -264.83 |
| distal_TS | 1 | 36.72 | 52.14 | -268.43 |
| HRE1_TS | 1 | 18.58 | 34.00 | -253.99 |
| P1_HRE_TS | 1 | 10.21 | 25.63 | -783.9 |
| P1_HRE_minus | 1 | -18.14 | -2.72 | none |
| P1_HRE_plus | 1 | 0.76 | 16.18 | none |
| betaCH_end | 1 | 11.06 | 26.48 | none |
| hydride_CO2_0 | 2 | -2.04 | 13.38 | none |
| P1_CO2_1 | 2 | 11.55 | 26.96 | none |
| betaH_IRC_F | 1 | 11.07 | 26.49 | none |
| betaH_IRC_B | 1 | -1.30 | 14.12 | none |
| HRE1_minus | 1 | 0.77 | 16.19 | none |
| HRE1_plus | 1 | 11.07 | 26.49 | none |
| P2CO2_minus | 2 | -7.81 | 7.61 | none |
| P2CO2_plus | 2 | -15.36 | 0.06 | none |
| coupling2_minus | 2 | 4.17 | 19.59 | none |
| coupling2_plus | 2 | -15.39 | 0.03 | none |

All energies in the tables are kcal mol⁻¹.

| Requirement / energy difference | r2SCAN G | electronic E | hybrid G estimate |
|---|---:|---:|---:|
| coupling1 local chelate | 20.52 | 20.24 | 25.86 |
| coupling2 local lowest chelate | 15.48 | 15.60 | 18.43 |
| coupling2 local connected conformer | 9.17 | 8.75 | — |
| coupling1 common A2 | 25.59 | 38.93 | 24.22 |
| reverse common A2 | 37.52 | 51.35 | 34.70 |
| distal common A2 | 38.86 | 52.01 | 37.56 |
| reverse local A1 | 32.45 | 32.66 | 36.34 |
| distal local A1 | 33.79 | 33.32 | 39.19 |
| reverse minus main mono saddle | 11.94 | 12.42 | 10.48 |
| distal minus main mono saddle | 13.27 | 13.08 | 13.33 |
| reverse minus main di saddle | 22.04 | 35.75 | 16.27 |
| distal minus main di saddle | 23.38 | 36.41 | 19.13 |
| mono minus di initial saddle | 10.10 | 23.33 | 5.80 |
| CO loss A2 to A1 | 5.07 | 18.69 | -1.64 |
| CO loss B2 to B1 | 8.71 | 22.51 | 4.14 |
| betaH from B1 | 19.42 | 22.88 | 16.89 |
| betaH connected local | 14.01 | 16.95 | — |
| betaH from B2 | 28.13 | 45.38 | 21.03 |
| betaH reaction connected | 12.37 | 14.68 | — |
| hydride reorientation local | 7.51 | 8.58 | — |
| hydride reorientation from B1 | 25.29 | 29.20 | 22.12 |
| hydride reorientation from B2 | 34.00 | 51.71 | 26.26 |
| hydride conformer stabilization | -10.30 | -11.08 | — |
| H transfer local | 9.45 | 10.38 | 8.57 |
| H transfer from B2 | 25.63 | 42.43 | 20.48 |
| H transfer reaction | -18.90 | -21.62 | -22.41 |
| P2 closure from B2 | 19.61 | 22.03 | 14.19 |
| P2 closure connected local | 19.55 | 22.02 | — |
| P2 closure reaction | 7.55 | 10.00 | — |
| P2 mono apparent from B1 | 47.38 | 50.38 | 37.96 |
| P2 mono minus di saddle | 36.48 | 50.85 | 27.91 |
| P1 CO2 H transfer reaction | 13.59 | 10.93 | — |

| Common-reference maximum located saddle | P1 | P2 | P1 − P2 |
|---|---:|---:|---:|
| G | 34.00 | 28.76 | 5.24 |
| E | 51.71 | 31.90 | 19.80 |
| hybrid | 26.65 | 26.65 | 0.00 |

### Ordered-cycle known-state energy spans

The previous table gives plotted saddle heights on a common B2 zero. The ordered-cycle spans below apply the reaction-energy correction when a TS precedes a resting minimum; these are the conditional cycle comparisons.

| Energy model | P1 span | P2 span | P1 − P2 |
|---|---:|---:|---:|
| G | 34.00 | 19.61 | 14.38 |
| E | 51.71 | 22.03 | 29.67 |
| hybrid | 26.26 | 18.43 | 7.84 |

## Retained evidence and validation

[results.json](results.json) maps every reported state and metric to evidence IDs, native input decks, stdout logs and optimized XYZ/Hessian files. The compact [network state table](../outputs/execution_jobs/job_50b3329f734a4444abb79ea361e30ecf/outputs/complete_network_states.csv) and full [network JSON](../outputs/execution_jobs/job_50b3329f734a4444abb79ea361e30ecf/outputs/complete_network.json) retain absolute native E/G values, all subtraction orders, inventories and hybrid comparisons. The [declared-input manifest](../outputs/complete_network_manifest.json) points to every source summary and its native job IDs. All computations and code-based scientific analyses were submitted as managed native or programmable jobs; submission receipts remain in their job records. Independent stages were run concurrently within the 48-core envelope.

The workflow was: mapped graph/conformer construction and inexpensive screening; independent r2SCAN optimizations/Hessians for precursor, free molecules, coordination and ligand inventories; chemical-mode-directed TS searches and relaxed scans; independent IRC or opposite-mode endpoint optimizations; geometry-based graph/H/stereo validation; hybrid single points; and managed thermochemical/reference analysis. Screening pilots, failed native attempts and nonconverged paths were retained and reused where valid. No missing result index was treated as validated evidence or as authorization to repeat a calculation.

Key native evidence is directly available here:

| Scientific evidence | Native input | Native output | Supporting analysis |
|---|---|---|---|
| Dicarbonyl initial coupling | [input](../outputs/execution_jobs/job_06752c6d821147e6811c8ec361d8762a/input.inp) | [log](../outputs/execution_jobs/job_06752c6d821147e6811c8ec361d8762a/stdout.log) | [TS/Hessian](../outputs/execution_jobs/job_09854dca8ecc45ff9a3185301e6d7d71/outputs/dft_summary.json) |
| Monocarbonyl initial coupling | [input](../outputs/execution_jobs/job_e9641e2772e64118abba452273cd7feb/input.inp) | [log](../outputs/execution_jobs/job_e9641e2772e64118abba452273cd7feb/stdout.log) | [TS/Hessian](../outputs/execution_jobs/job_83eb28b4eefa414eb5bf07959b819a47/outputs/dft_summary.json) |
| β-H elimination | [input](../outputs/execution_jobs/job_86c0b47d2dc54241997a663deeff05ed/input.inp) | [log](../outputs/execution_jobs/job_86c0b47d2dc54241997a663deeff05ed/stdout.log) | [TS/Hessian](../outputs/execution_jobs/job_15dc116ae53a4d7aa7d6c3352775f4ce/outputs/dft_summary.json) |
| Hydride rearrangement | [input](../outputs/execution_jobs/job_fc35364d17dc48e19729e7141a897661/input.inp) | [log](../outputs/execution_jobs/job_fc35364d17dc48e19729e7141a897661/stdout.log) | [mode assignment](../outputs/execution_jobs/job_21fa93c813094970964696fd654464a9/outputs/dft_summary.json) |
| Actual H14→S6 transfer | [input](../outputs/execution_jobs/job_7db19f70a5ee44349843bf7807cb60ce/input.inp) | [log](../outputs/execution_jobs/job_7db19f70a5ee44349843bf7807cb60ce/stdout.log) | [TS/Hessian](../outputs/execution_jobs/job_43cbf0fd7ff844bc8e0962353733f259/outputs/P1_HRE_TS_summary.json) |
| Dicarbonyl cis-P2 closure | [input](../outputs/execution_jobs/job_f6d802152c7645d1a63a9b7660bcbe8d/input.inp) | [log](../outputs/execution_jobs/job_f6d802152c7645d1a63a9b7660bcbe8d/stdout.log) | [TS/Hessian](../outputs/execution_jobs/job_fa31e299f5004dd29d29b754152a55e6/outputs/dft_summary.json) |
| Reverse initial S2–S6 coupling | [input](../outputs/execution_jobs/job_826f9209a0e94fdeafccd7f6f25b54c3/reverse_TS.inp) | [log](../outputs/execution_jobs/job_826f9209a0e94fdeafccd7f6f25b54c3/stdout.log) | [endpoint graph audit](../outputs/execution_jobs/job_4319f26c046e4a19be5d60a4a6e6d064/outputs/alternative_graph_audit.json) |
| Distal initial S1–S8 coupling | [input](../outputs/execution_jobs/job_9598813cf0554dba87fefb6b63e2faf0/distal_TS.inp) | [log](../outputs/execution_jobs/job_9598813cf0554dba87fefb6b63e2faf0/stdout.log) | [endpoint graph audit](../outputs/execution_jobs/job_4319f26c046e4a19be5d60a4a6e6d064/outputs/alternative_graph_audit.json) |

The optimized endpoint minima are collected in [recovered endpoint analysis](../outputs/execution_jobs/job_6087a5454f914fcc906c984db1853a48/outputs/recovered_endpoints_summary.json). New dicarbonyl initial-coupling endpoint analyses are [reactant](../outputs/execution_jobs/job_77a37dcb0dfe4824bcd69dcc69f1ac90/outputs/coupling2_minus_summary.json) and [rhodacycle](../outputs/execution_jobs/job_78dcb6c4337f4bce912cc23acfce0f5b/outputs/coupling2_plus_summary.json). New H-transfer endpoint analyses are [P1](../outputs/execution_jobs/job_d9c706012afd4b0b882b00532eca8f2e/outputs/P1_HRE_minus_summary.json) and [hydride](../outputs/execution_jobs/job_e471c1d60098488381526fa366fb23e1/outputs/P1_HRE_plus_summary.json). The [P1 IRC audit](../outputs/execution_jobs/job_a1eeb20e6cca4778af88bbe464f5734e/outputs/P1_HRE_IRC_audit.json) preserves its finite-leg/MaxIter limitations. [Product graph and cis validation](../outputs/execution_jobs/job_d4267bb7663c42848806a2b48a4b899b/outputs/product_graph_validation_final.json) tests heavy contacts and hydrogens before accepting target-based CIP. [CO/Cl inventory analysis](../outputs/execution_jobs/job_9251f995380048e7902f687f4474f11c/outputs/inventory.json) retains the precursor and terminal-CO checks.

Hybrid electronic energies are retained in [pilot chelates](../outputs/execution_jobs/job_1ddd6a6cd7114e5ba81b4a8d67aebe2b/outputs/hybrid_summary.json), [main states](../outputs/execution_jobs/job_51788699b39147428a837ba82714fa82/outputs/hybrid_main_summary.json), [chemical saddles](../outputs/execution_jobs/job_cb7520719bfc4495b91cffaa090820b3/outputs/hybrid_critical_summary.json), [actual H-transfer states](../outputs/execution_jobs/job_281de6a03dcd483b88c4268315824ffb/outputs/hybrid_P1_HRE_summary.json), and [dicarbonyl coupling/hydride rearrangement](../outputs/execution_jobs/job_c33615da26cc4a82adb1961a37dc3a69/outputs/hybrid_coupling_reorientation.json). These source records identify each native single-point job; none is interpreted as a hybrid optimization or frequency calculation.

Failed or excluded attempts remain auditable: initial allylic [C–H scan](../outputs/execution_jobs/job_9c46156f6b454711a1d3de597a3022bb/stdout.log), high and nonconverged H-transfer NEB attempts, low-frequency false H-transfer candidates, and startup/MaxIter IRC failures. Constrained scan raw SCF tables are not used as validated Gibbs barriers; native final composite energies and stationary-point thermochemistry are the basis of the headline comparisons.


## CO-loss profile evidence

The saved A2 and B2 relaxed scans move one Rh–CO coordinate to 7.00 Å while keeping the CO molecule intact (C–O ≈1.130 Å). The B2 scan has 12 converged constrained points; throughout the final segment the newly formed S1–S7 linkage remains ≈1.536 Å. Its largest sampled composite electronic-energy requirement is 21.90 kcal mol⁻¹ relative to the optimized bound minimum. The extended A2 scan has 7 converged points and a largest sampled requirement of 21.38 kcal mol⁻¹; the earlier six-point partial segment peaks at 27.59. These are constrained electronic profiles with no thermal or entropy corrections, and their maxima are not located transition states. They provide no basis for a barrierless CO-exchange claim or for adding a Gibbs exchange barrier to the cycle spans. The full pointwise coordinates and energies are retained in [A2 profile analysis](../outputs/execution_jobs/job_30b1c0dcf35b47c78774ca98d04012b9/outputs/A2_CO_profile_analysis.json) and [B2 profile analysis](../outputs/execution_jobs/job_549a79cb635d451f85df4865983642f7/outputs/B2_CO_profile_analysis.json); B2 source coordinates are retained in the [bound-end scan geometry](../outputs/execution_jobs/job_248c0599e4934717bb8518be60503be1/scan.001.xyz) and [7 Å scan geometry](../outputs/execution_jobs/job_248c0599e4934717bb8518be60503be1/scan.012.xyz).

