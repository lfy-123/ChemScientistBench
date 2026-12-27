# case_09: local cyclization comparison

## Answer

The supplied identities and computed product geometries support the following **formal local connectivity** for the observed trans products:

- Acid: E-hex-3-enoic acid plus 1-adamantanol gives the trans γ-lactone through C–C bond formation between the alkene-derived carbon (P_acid atom 4; substrate chemical C4) and adamantyl bridgehead carbon (P_acid atom 5; AdOH atom 2), followed by ring capture at O (P_acid 15–18). The product minima have C4–C5 = 1.549 Å and C15–O18 = 1.453 Å. Projected substituent directions across the ring plane are +1.426 and −1.410 Å, confirming trans.
- Sulfonamide: the corresponding formal C–C bond forms between P_amide atoms 4 and 5 (substrate chemical C4 and AdOH atom 2), followed by N ring closure, P_amide 3–17. Product distances are C4–C5 = 1.553 Å, C3–N17 = 1.486 Å, N17–S18 = 1.661 Å; ring-plane projections −1.379 and +1.257 Å confirm trans.

These are computed trans product connectivities and minima. They do **not** establish continuous formation pathways or local activation barriers. Repeated DFT transition-state searches failed or converged to an incorrect stationary point. No cyclization ΔG‡ is therefore reported for either reaction. The required kinetic comparison remains unresolved. The endpoint thermodynamics do show that neither product is suppressed on net thermodynamics: balanced net ΔG is −10.67 kcal mol−1 (acid) and −13.62 kcal mol−1 (amide) with the common model below. This favors no claim of thermodynamic inhibition of the sulfonamide, but cannot alone explain observed rates or product formation.

A chemically plausible but unproven acid sequence is protonation of adamantanol, water loss to an adamantyl cation, alkene C–C capture, then intramolecular oxygen capture/deprotonation. The water-loss saddle is validated as connecting protonated adamantanol to the cation/water complex, but neither the subsequent C–C nor O–C forming saddle was validated. For sulfonamide the analogous direct alkene capture/N closure remains an untested pathway hypothesis. In particular, an attempted N-open cation geometry relaxed to the N-protonated cyclic product minimum.

## Models and methods

The supplied full substrate, adamantanol and tosyl identities were retained (no carbon, adamantyl or tosyl truncation). Neutral reactants/products were modeled as singlets. Local cation calculations used charge +1, singlet; water and triflate were modeled as singlets with their expected charges. Chemical C numbering is separate from JSON atom numbering: for both substrate chains chemical C1–C6 = substrate atom_id 6,5,4,3,2,1; sulfonamide N7 = atom_id 7; adamantanol bridgehead = AdOH atom_id 2. New C–C bonds are P atom_ids 4–5 in both products; ring closures are 15–18 in acid and 3–17 in sulfonamide. For the modeled acid carbonyl-oxygen capture lineage S_acid atom_ids 1..8 -> P_acid [17,16,15,4,3,2,18,1]; the two supplied carboxyl oxygens exchange carbonyl/ring roles through proton transfer. Full heavy-atom mapping is recorded in [the preparation identities](../outputs/double_ended_local_identities.json) and model files.

The main endpoint and stationary-point calculations used Gaussian 16, B3LYP-D3(BJ)/def2-SVP, ultrafine integration grid, tight/xqc SCF, tight geometry convergence, and IEFPCM with generic dielectric ε=16.7 and optical dielectric ε∞=1.6256 as a dielectric-only HFIP approximation. The model temperature was 293.15 K. For refined net thermochemistry, def2-TZVP single-point energies were combined with SVP thermal corrections. RRHO G values use the 1 atm ideal-gas convention converted to 1 M, with an entropy-only floor of 100 cm−1 for positive modes below 100 cm−1; enthalpy and ZPE were not altered. This is not an exact room-temperature assignment. Solvent-specific H-bond networks, explicit HFIP, proton shuttles and triflate ion pairing are omitted.

Screening used GFN2-xTB with ALPB acetone in Pysisyphus NEB. This solvent is a screening surrogate only; these paths were used only to generate guesses, not as HFIP energies or validated pathways. Native Gaussian decks/logs and screening evidence remain under `outputs/execution_jobs/`; endpoint structures and energies are in `outputs/endpoint_analysis/` and `outputs/refined_endpoint_energies.json`.

## Net reaction thermochemistry

The common balanced expression is:

`S + AdOH -> P_trans + H2O`.

TfOH and bulk HFIP cancel from this net stoichiometry. Water is treated as a dissolved 1 M component, not as pure liquid water. TZVP composite floor-G values in hartree are:

- Acid: P −774.689027626; H2O −76.464190353; S −385.179444711; AdOH −465.956776932.
- Sulfonamide: P −1499.829169804; H2O −76.464190353; S −1110.314877221; AdOH −465.956776932.

Using ΔG = G(P)+G(H2O)−G(S)−G(AdOH), and 1 Eh = 627.5095 kcal mol−1:

- Acid: [−774.689027626 −76.464190353 −(−385.179444711) −(−465.956776932)] × 627.5095 = **−10.665 kcal mol−1**.
- Sulfonamide: [−1499.829169804 −76.464190353 −(−1110.314877221) −(−465.956776932)] × 627.5095 = **−13.621 kcal mol−1**.

RRHO G before the low-frequency entropy floor gave −10.354 and −11.797 kcal mol−1, respectively. SVP-only floor-G estimates were −10.296 and −15.549 kcal mol−1. The sensitivity of the amide value to low-frequency treatment and basis/model choice limits fine quantitative interpretation; both signs remain exergonic.

## Activation evidence and failures

The protonated adamantanol minimum has floor-G = −465.846168522 Eh and zero imaginary frequencies. A water-loss saddle has floor-G = −465.825343759 Eh and one mode at −61.479 cm−1; its mode derivative lengthens the adamantyl C–O bond. Optimizations displaced ±0.20 Å along this mode give a retained protonated alcohol minimum (C–O 1.564 Å) and a cation/water complex minimum (C–O 3.699 Å), supporting that elementary connection. This is the **water-loss activation step**, not the requested alkene cyclization barrier.

An acid endpoint-guided QST2 run returned a nominal stationary point with only −12.095 cm−1 imaginary frequency, but its mode couples alkene–adamantyl C–C approach and ring O–C closure. Both ±mode optimizations converged to the same noncyclic minimum (one successful endpoint C4–C5 = 2.490 Å; ring O–C15/18 = 3.389 Å). It is not a validated TS. A separate refined acid candidate with −31.406 cm−1 also retained C4–C5 = 3.598 Å and ring O–C = 3.916 Å; no established reactant/product connection was obtained. Acid QST3, NEB-guess TS, Cartesian repair, and forward scans failed or failed convergence. The amide relaxed-NEB TS optimization, earlier NEB TS refinement and endpoint-guided QST3 all failed; no single-mode connected sulfonamide TS was obtained. An early amide direct optimization relaxed toward cyclic product, which is not transition-state evidence. Outputs with failures are retained with their original logs for audit.

Thus the local ΔG‡ values under a common reference are **not available**. Reporting path maxima, isolated endpoint energy differences or the water-loss barrier as cyclization barriers would be invalid. A validated IRC/endpoint connection is also absent for the proposed C–C and ring-closure steps.

## Evidence files

- Neutral and trans product minima, geometries, frequencies: [endpoint summary](../outputs/endpoint_analysis/summary.json), [refined energies](../outputs/refined_endpoint_energies.json), and `../outputs/endpoint_analysis/*_final.xyz`.
- Product and double-ended mappings: [prepared models](../outputs/prepared_models/), [double-ended local identities](../outputs/double_ended_local_identities.json), [reactant/product guesses](../outputs/double_ended_local/).
- Water-loss saddle and displacement tests: [activation summary](../outputs/activation_summary.json), [refined water-loss analysis](../outputs/waterloss_refined_analysis/).
- Acid questionable QST2 geometry: [QST2 analysis](../outputs/acid_onward_qst2_analysis/); one displaced endpoint geometry [acid capture endpoint](../outputs/acid_capture_endpoint.xyz).
- Failed and completed Gaussian inputs/logs are preserved under `../outputs/execution_jobs/` by job ID. NEB profiles and screening structures are under `../outputs/` and `../outputs/execution_jobs/`.

## Limitations and unresolved work

The local saddle searches did not yield a chemically assigned, connected TS for either C–C bond formation or heteroatom ring closure. Therefore local activation free energies, rate comparison, and a computationally established full mechanism remain unresolved. Net reaction thermodynamics and trans product minima support product stability/connectivity, not the kinetic explanation. Explicit HFIP hydrogen bonding, triflate ion pairs, proton inventories and broader conformational sampling could change relative barriers substantially. The partial report preserves this distinction.
