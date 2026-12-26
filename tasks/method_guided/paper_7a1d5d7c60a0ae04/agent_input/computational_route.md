# Computational route

## 1. System and scope

Start from the D4/D5 oxocarbenium ions and A/B borohydrides in `data/local_reduction_structures.json` and the supplied SDF files. Use the catalyst identities, cis/trans definitions and distinct experimental conditions in `data/system.json`. The local reduction comparisons are D4/A, D4/B and D5/A. The three-borane performance screen requires a molecular explanation, not a full catalytic network or calculated endpoint yields.

## 2. Candidate routes and hypotheses

Construct hydride delivery from both faces of each supplied cation, preserving its specified stereocentre and explicitly assigning the resulting cis/trans ether. Each cation (+1, singlet) plus borohydride (−1, singlet) forms a neutral singlet model. Test relevant ion-pair orientations and ring conformations, including chair-like and boat-like arrangements for the six-membered system, without assigning their relative energies in advance.

Compute cis/trans neutral product minima independently of the formation saddles, with returned borane included in the inventory. Examine whether crowding, C–H···aryl contacts and aryl stacking account for the computed discrimination. For the A/B/C screen, calculate fluoride- and hydride-ion affinities as complementary Lewis-acidity descriptors. Test their explanatory limits relative to activation and conversion rather than treating either affinity as a catalytic rate.

## 3. Scientific methods

Combine conformational sampling, DFT stationary points and solution-refined free energies for competing hydride deliveries. Calculate product energies independently to separate formation selectivity from product stability. Evaluate gas-phase fluoride/hydride affinities with a separate, consistent enthalpy definition for the Lewis-acidity comparison.

## 4. Calculation stages and dependencies

| Stage | Input from this task or this run | Calculation and purpose | Output used next |
|---|---|---|---|
| Molecular preparation | Public graphs and two-dimensional SDFs | Build mapped three-dimensional cations, hydrides, boranes and alternative approach conformers | Independent starting structures |
| Formation competition | Matched ion pairs for D4/A, D4/B and D5/A | Locate B–H-breaking/C–H-forming saddles and validate cis/trans connections | Competing formation states and a common balanced reference per pair |
| Product stability | Independently built cis/trans ethers and returned boranes | Optimize and frequency-check products | Product free-energy differences |
| Catalyst descriptors | A/B/C and their fluoride/hydride adducts | Compute balanced gas-phase affinity enthalpies | FIA/HIA comparisons |
| Energy assembly | Each state's own Hessian and matched single point | Assemble primary RRHO free energies; examine material conformational/soft-mode sensitivity separately | Quantitative comparisons and uncertainty |

## 5. Validation and troubleshooting

Confirm full identities, substituent patterns and stereochemistry; the input SDFs are not optimized geometries. A minimum has no relevant imaginary mode, and each hydride-transfer saddle has one mode involving B–H cleavage and C–H formation. Check connection and stereochemical assignment with reaction-mode displacement/endpoints or IRC as needed. A saddle name alone does not establish cis/trans identity.

Read the actual thermochemistry settings in the output: a default quasi-RRHO treatment is not pure RRHO. If a search changes connectivity or converges to an unrelated saddle, rebuild the approach and revalidate. Single-atom H− and F− require electronic and monatomic thermal treatment, not molecular vibrational frequencies.

## 6. Analysis

Use `G_solution = E_CPCM + (G_RRHO,gas − E_gas)`. Define `ΔΔG‡ = G(TS_trans) − G(TS_cis)` and `ΔG_product = G(P_trans) − G(P_cis)` for each matched pair. When reporting absolute local barriers, subtract the same balanced ion-pair or separated-ion reference, and include returned borane for product reaction energies. Compare A and B through their respective discrimination gaps, not unlike-composition total energies. Under explicitly stated two-channel kinetic assumptions, `cis/trans = exp(ΔΔG‡/RT)`.

For X = F or H, define `affinity_X = −[H(LA–X−) − H(LA) − H(X−)]`, reporting kJ mol−1 and the atomic convention. A full ideal-gas monatomic enthalpy includes `5RT/2` beyond its electronic energy; apply the same convention across all catalysts. Keep this 298.15 K gas-phase enthalpy calculation separate from 353.15 K solution Gibbs quantities.

Explain the D4 catalyst contrast and D4/D5 ring-size contrast using formation, product stability and actual molecular evidence. Assess robustness before claiming a meaningful difference. Keep endpoint yields, qualitative lower bounds and conditional rate ratios distinct, and submit evidence in the original format.
