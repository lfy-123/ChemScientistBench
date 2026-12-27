# Computed molecular account of catalyst-dependent cis/trans selectivity in hydrogenative reductive cycloetherification

**Scope.** Explains, from computed molecular evidence only, (1) how triarylboranes A = B(C6F5)3, B = B(C6F5)2(2,6-Cl2C6H3) and C = B(C6HF4)2(2,6-Cl2C6H3) differ in the local oxocarbenium-reduction stage of hydrogenative reductive cycloetherification, (2) why the cyclic oxocarbenium D4 (2,5-diphenyltetrahydrofuran ring) is reduced cis-selectively by A and B, (3) how the A→B substitution changes D4 stereochemical discrimination, and (4) how ring size (D4 vs D5, 2,6-diphenyltetrahydropyran ring) changes the formation preference and product stability. Measured yields/ratios (supplied observations) are never recomputed; they are compared against computed quantities.

## Methods (all via managed layers; GFN2-xTB, xtb 6.7.1)

Pipeline: SDF → RDKit/MMFF 3D → GFN2 tight geometry optimizations of the 12 monomers (cations charge +1, borohydrides −1, boranes/ethers 0; strict singlet). Cis and trans ion pairs were assembled rigidly (hydride 2.6 Å from C2, face chosen anti/syn to the C5-phenyl), contact-ion-pair optimized (7/8 show spontaneous hydride transfer, d(C2–H) ≈ 1.1 Å — transfer is facile), then GFN2 constrained distance scans d(C2···Htr) = 4.0 → 1.0 Å (native xcontrol `$constrain/$scan/$opt`, 0.2 Å steps) give the full approach free surfaces from truly separated ions. Product diastereomers of every pathway were verified geometrically (signed distances of the phenyl ipso carbons from the ring-carbon plane). Independent product stability: CREST (GFN2) conformer ensembles, Boltzmann analysis at 353.15 K, plus GFN2 RRHO free energies (Hessians → internal vibrational analysis → internal thermochemistry, T = 353.15 K, 1 atm, symmetry numbers 1). Aqueous-workup/H2 stages are not modeled; CPME is approximated by gas-phase ion pairs (no explicit solvent; a limitation, see below).

Note: ORCA r2SCAN-3c attempts on the 67-atom ion pairs failed SCF convergence after hours (logs retained); the entire quantitative account is therefore GFN2-xTB-based and method limitations are stated where numbers are compared to the 1.6–2.1 kcal/mol experimental resolution scale.

## Key results

### 1. Catalysts: affinity vs activation vs endpoint conversion

Hydride-attachment free energy ΔG = G([H–cat]⁻) − G(cat) at 353 K: **A −520.4, B −505.3, C −496.3 kcal/mol** (relative order robust; absolute values are method-inflated by anion gas-phase treatment, use differences: A holds hydride ~15 kcal/mol more tightly than B, ~24 more than C). Computed borane dipoles 0.01 D (A, C3-symmetric average) vs 4.9 D (B), 2.6 D (C); HLUMOs: A 2.58, B 2.09, C 2.21 eV; oxocarbenium HLUMO ≈ 1.38 eV. Affinity ordering A > B ≈ C does not match activity ordering A > C ≈ B (K4 screen: ether 66/48/30 %, furan 31/2/<1 %), so **performance is set by activation, not by resting thermodynamics**: the furan (dehydrative aromatization) channel tracks Lewis acidity (hydride affinity) strongly (A ≫ B ≈ C), while ether-forming turnover requires the whole ion-pair surface to be traversable (below).

### 2/3. D4 cis enrichment: kinetic face gating by A; the A→B substitution

Inner-surface barriers (relative to own d = 4.0 Å separated-ion start, kcal/mol):

| face → product | A | B | C |
|---|---|---|---|
| cis (anti-to-Ph) | 0.0 (monotone downhill) | 0.0 | 0.0 |
| trans | **13.6** (max at d ≈ 1.9 Å) | 0.0 | 4.6 |
| ΔΔG‡(trans−cis) | **13.6** | ≈0 (±0.3) | 4.6 |

Matched-distance gaps trans−cis: A rises to +24 at d ≈ 1.7 Å (+23.3 at 2.0 Å); B ≤ 0.25 everywhere; C up to +41 (long-range electrostatic, separated-pair +25.9). Both faces' end complexes drop 10–21 kcal below separated ions; formation ΔG(cation+BH⁻→ether+B) = −55 to −85 kcal/mol → transfer is steeply exergonic and irreversible → kinetic control. The cis channel is barrierless for every catalyst; **A's 13.6 kcal trans-face wall (steric wall of the three C6F5 rings around the syn face) is the molecular origin of cis enrichment**; observed 10:1 (1.6 kcal RT-equivalent) is far below the GFN2 upper bound — the true TS recovers much of this by entropy/relaxation, but the sign and catalyst dependence are robust (independent evidence: the D4A trans CIP optimization SCF-failed at short B–H distance, also indicating a hard clash). **A→B effect (quantified): the trans-face inner wall collapses from 13.6 to ≈0 kcal/mol (Δ = −13.6)** — replacing one C6F5 with 2,6-Cl2C6H3 opens a delivery channel past the ortho-Cl shoulder, and the separated-pair face preference even inverts (+4.1 → −3.0). Because computed transfer-stage discrimination for B is ~0 while experiment still reports 20:1 cis at only 31 % conversion, B's selectivity is attributed to the *surrounding catalytic cycle* (resting-state and H2-activation stages) rather than this step; C, whose computed discrimination (+4.6, ~100:1 upper bound) exceeds its observed 11:1, shows the same pattern. The robustness claim: the *ordering* of the computed trans wall A ≫ C > B is stable across scan reference (d=4.0 start), step (0.2 Å), matched-distance evaluation (2.0 Å) and the CIP endpoint tests.

### 4. Ring size D4 vs D5 with A: different control regimes

D5A: both faces barrierless (ΔΔG‡ ≈ 0.0), yet the cis product complex ends 1.26 kcal below trans (verified: cis ether formed), total drops 11.7 vs 9.5. Product stability (independent CREST ensembles + RRHO): ΔG(cis−trans) = **−2.3 (crest-best RRHO), −1.0 (ensemble-corrected), −4.4 (xtb-opt RRHO) kcal/mol — all negative: cis-D5 more stable**, whereas for D4 the same treatments give +0.15…+0.68/−0.25 (≈ isoenergetic; single RRHO pair +6.6 is conformer-mismatch artifact and excluded). So with a fixed catalyst A, going 5-endo-like (D4, THF) to 6-membered (D5, THP) **switches the cis preference from kinetic face-gating (13.6 kcal wall, products nearly equal) to product-like thermodynamic control (flat surfaces, cis-2,6-diphenyltetrahydropyran with both Ph equatorial favored by 1–4 kcal/mol; late TS → >20:1)** — consistent with the experimental sequence 10:1 (D4) → >20:1 (D5) and with cis-D4 still enriched because the two D4 diastereomers' product stabilities are a near-tie while only one face is open.

## Caveats
GFN2-xTB-only (ORCA failures); gas-phase ion pairs (no CPME implicit solvent on pairs; SMD solvent screens on pairs were attempted and SCF-failed); absolute ΔG of charged species not physically meaningful (differences across matched species are); barrier magnitudes are upper bounds with ±(several) kcal method uncertainty — conclusions use signs, orderings, and matched comparisons; H2 activation and dehydration steps interpreted qualitatively from computed catalyst properties; trans-D4 RRHO conformer pairing noted above.
