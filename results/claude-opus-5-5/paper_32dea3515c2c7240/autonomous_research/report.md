# case_06 — Pd/L-pyroglutamate C–H olefination of a racemic tribenzazepine: configuration mapping, selectivity step and configurational persistence

## 1. Summary

The two nitrogen configurations of the substrate **S** (labelled **A** and **B**: the two senses of the saddle-shaped ring helicity that carries N1) were mapped consistently through every Pd species and through the product **P**. For each configuration a productive route was located at r2SCAN-3c/CPCM(MeCN), 363.15 K, from the catalyst resting form Pd(L)(MeCN)₂ through substrate binding, a **concerted metalation–deprotonation (CMD)** of C28–H, the N–H palladacycle and an acrylate π-complex to the C28–Cβ **migratory-insertion** transition state. The CMD and insertion modes were identified from the eigenvectors themselves (proton transfer and C–C bond formation, respectively), and both CMD saddles are connected to their own minima in both directions by converged DFT IRCs.

The step that distinguishes the configurations is the **CMD**. The only matched diastereomeric pair of transition states obtained is TS_CMD_A / TS_CMD_B, with the same composition and the same proton-transfer mode. Their Gibbs energies at 363.15 K differ by **ΔΔG‡ = −1.80 kcal/mol** (B lower; ΔE = −2.31), i.e. a B/A rate ratio of 12.2 and, from a racemic pool, an implied **84.8% ee** with the B-configured product major. The observed 95% ee would require 2.64 kcal/mol, 0.84 kcal/mol more; the computed value therefore has the right size and sign but is not a quantitative reproduction of the ee, and the supplied P SMILES does not fix the product configuration, so only the magnitude can be compared.

Configurational persistence was computed separately for the two isolated molecules under their own defined conditions. **S** inverts in MeCN at 353.15 K with **ΔG‡ = 29.53 kcal/mol** (ΔE = 29.06; k = 3.9×10⁻⁶ s⁻¹, inversion half-life 49 h, racemisation half-life 24.5 h) and is configurationally labile on the reaction time scale. **P** inverts in n-octane at 398.15 K with **ΔG‡ = 34.31 kcal/mol** (ΔE = 32.30; k = 1.2×10⁻⁶ s⁻¹, half-life 158 h) and is configurationally locked. The two barriers differ by 4.78 kcal/mol (Gibbs) or 3.24 kcal/mol (electronic), but they refer to different solvents and temperatures by construction, so this is not a same-condition rate ordering.

Integration: selective CMD plus a configurationally stable product is the qualitative pattern of a dynamic kinetic resolution, and the computed numbers are consistent with enrichment of the order observed. However, the computed *isolated* S inversion is too slow to keep the recovered substrate racemic (an illustrative two-state kinetics gives 22–60% ee of recovered S and a product ee drifting from 81% to 72%, versus the observed 0% and constant 95%); a faster, presumably acid-/metal-assisted racemisation channel (about 1.5–2 kcal/mol lower barrier) is required but was not located. A complete DKR model is therefore not established.

## 2. Scientific model and approximations

The catalytic species is modelled as a **neutral singlet Pd(II)** complex of the dianionic (S)-pyroglutamate ligand L²⁻ bound κ²-*N*,*O* (carboxylate O trans to the metallated carbon, amidate N *cis* to it). The amidate N–H is the internal base that accepts H28 in the CMD step; the pyridin-2-yl N3 anchors the substrate. Acetate, Ag⁺, nitrate, excess acrylate and explicit solvent are not included, and the entry point of the cycle is Pd(L)(MeCN)₂. Complete turnover (β-hydride elimination, Pd–H reoxidation by Ag⁺, product release) was outside the task scope and was not computed; the route is established up to the C–C bond-forming step that fixes the product skeleton.

All species are charge 0, multiplicity 1. Energies are r2SCAN-3c (composite meta-GGA with D4 dispersion and gCP) in CPCM, with ORCA's quasi-RRHO thermochemistry (1.0 cm⁻¹ cut-off). Free energies are evaluated at 1 atm and converted to 1 mol/L **per balanced step** with

ΔG(1 M) = ΔG(1 atm) − Δn·RT·ln(c⁰RT/p⁰),

where Δn = Σn(products) − Σn(reactants) and RT·ln(c⁰RT/p⁰) = **2.4496 kcal/mol** at 363.15 K. Every metric records its temperature, solvent, standard state and particle-number change. The common reference for the cycle is **Pd(L)(MeCN)₂ + S + tert-butyl acrylate at 1 mol/L**, with the two MeCN molecules released carried in all downstream states.

The method is a composite functional; barrier differences carry an expected uncertainty of order 1–3 kcal/mol, and absolute barriers from the very stable pre-CMD complexes are much less reliable (see §9).

## 3. Configuration mapping

The substrate is supplied as the equal mixture of its two mirror-image **nitrogen configurations** (PI1), with no preferred configuration specified. In this molecule N1 is a ring atom of a seven-membered azepine fused to three benzo rings, so the N substituent triad cannot invert without the ring twisting: the two nitrogen configurations correspond to the two **helicities of the ring that carries N1**. That is the coordinate computed here. In every minimum N1 is only slightly pyramidalised, and A is distinguished from B by the saddle shape described by

- φ₁ = C8–C17–C18–C23,
- φ₂ = C18–C23–C24–Cx (Cx = C29 in S, C38 in P),
- ω = C8–N1–Cx–C24.

**Definition used throughout.** Configuration **A**: ω < 0, φ₁ < 0, φ₂ > 0. Configuration **B**: all three signs reversed. The pyridyl torsion (pyrot = C8–N1–C2–N3) is a separate, non-stereogenic degree of freedom.

All A-labelled Pd states keep A signs and all B-labelled states keep B signs, e.g. TS_CMD_A (−42.4, +44.1, −68.1°) versus TS_CMD_B (+42.1, −44.5, +68.1°). Free S(A) and S(B), and free P(A) and P(B), are enantiomers and therefore exactly isoenergetic; only the Pd(L) adducts, where the chiral ligand makes them diastereomers, carry energy differences.

The **product keeps the configuration of the substrate it came from**: in the A route every intermediate from pre2_A through TS_ins_A has A helicity signs, and the same holds for the B route. Thus the two nitrogen configurations of S map onto the two configurations of P as A → A and B → B, and the configuration of the olefinated ring carbon is fixed by the configuration of the azepine nitrogen from which it was formed. Descriptor values for every structure are in `outputs/geom/geom_checks_v2.json`.

## 4. Connected productive routes

### 4.1 Key states and relative Gibbs energies (363.15 K, MeCN, 1 mol/L, reference Pd(L)(MeCN)₂ + S + acrylate)

| State | Composition | G / Eh | ΔG / kcal mol⁻¹ | imag. mode / cm⁻¹ |
|---|---|---|---|---|
| Pd(L)(MeCN)₂ | C₉H₁₁N₃O₃Pd | −867.290914 | reference | none |
| MeCN (×2) | C₂H₃N | −132.712841 | — | none |
| acrylate | C₇H₁₂O₂ | −424.199468 | — | none |
| **pre2_A** (Pd(L)(S_A), η²-arene) | C₂₉H₂₀F₃N₃O₃Pd | −1934.070450 | **−15.82** | none |
| **pre2_B** (Pd(L)(S_B), η¹-arene) | C₂₉H₂₀F₃N₃O₃Pd | −1934.066743 | **−13.49** | none |
| **TS_CMD_A** | C₂₉H₂₀F₃N₃O₃Pd | −1934.011222 | **+21.35** | −1403.6 |
| **TS_CMD_B** | C₂₉H₂₀F₃N₃O₃Pd | −1934.014095 | **+19.54** | −1396.8 |
| **post_A** (N–H palladacycle) | C₂₉H₂₀F₃N₃O₃Pd | −1934.071921 | **−16.74** | none |
| **post_B** (N–H palladacycle) | C₂₉H₂₀F₃N₃O₃Pd | −1934.069011 | **−14.92** | none |
| **pi_A** (acrylate π-complex) | C₃₆H₃₂F₃N₃O₅Pd | −2358.262981 | **−9.02** | none |
| **pi_B** (lowest of 3 conformers) | C₃₆H₃₂F₃N₃O₅Pd | −2358.260945 | **−7.74** | none |
| **TS_ins_A** | C₃₆H₃₂F₃N₃O₅Pd | −2358.232164 | **+10.32** | −302.8 |
| TS_ins_B (scan-derived, unmatched) | C₃₆H₃₂F₃N₃O₅Pd | −2358.202707 | +28.81 (upper bound) | −320.0 |

(Electronic energies are tabulated in `report/results.json` and `outputs/derived/derived_v1.json`.)

Balanced steps and their standard-state treatment (ΔG in kcal/mol):

| Step | Δn | ΔG(1 atm) | ΔG(1 M) |
|---|---|---|---|
| Pd(L)(MeCN)₂ + S → Pd(L)(S_A) + 2 MeCN | +1 | −13.37 | **−15.82** |
| Pd(L)(MeCN)₂ + S → Pd(L)(S_B) + 2 MeCN | +1 | −11.04 | **−13.49** |
| Pd(L)(S_A) → TS_CMD_A (CMD) | 0 | — | **37.17** from pre2_A |
| Pd(L)(S_B) → TS_CMD_B (CMD) | 0 | — | **33.04** from pre2_B |
| CMD, A / B (reaction) | 0 | — | −0.92 / −1.42 |
| reverse CMD, A / B | 0 | — | 38.09 / 34.46 |
| post_A + acrylate → pi_A | −1 | +5.28 | **+7.73** |
| post_B + acrylate → pi_B | −1 | +4.73 | **+7.18** |
| pi_A → TS_ins_A | 0 | — | **19.34** |
| post_A + acrylate → TS_ins_A | −1 | +24.61 | **27.06** |
| pi_B → TS_ins_B (scan) | 0 | — | 36.54 (upper bound) |

### 4.2 Route A

pre2_A → TS_CMD_A → post_A → pi_A → TS_ins_A. The pre-CMD minimum is an η²-arene complex (Pd–C28 2.297, Pd–C29 2.237 Å; C28–H 1.087 Å). The CMD saddle has C28–H 1.441 and N53–H 1.440 Å, so the proton is halfway transferred; displacing ±0.25 Å along the imaginary mode gives C28–H 1.222/1.670 and N53–H 1.684/1.202 Å. The DFT IRC (job `99b6df47…`) converges in both directions: forward to the N–H palladacycle (C28–H 2.64, N–H 1.02 Å) and backward to an agostic C–H complex (C–H 1.15, N–H 2.22, Pd–H 1.80 Å) that optimises to pre2_A. The N–H palladacycle (Pd–C28 1.972, N–H 1.019 Å) binds acrylate to give the π-complex (Pd–Cβ 2.109, Pd–Cα 2.168, C28⋯Cβ 2.937 Å) at +7.7 kcal/mol; the insertion saddle has C28⋯Cβ 1.945 Å and an imaginary mode that forms the C28–Cβ bond (1.748/2.143 Å at ±0.25 Å).

### 4.3 Route B

pre2_B → TS_CMD_B → post_B → pi_B → TS_ins_B. This route is fully connected through CMD: the IRC (job `c855cade…`) gives the agostic complex on one side and the N–H palladacycle on the other, and both endpoints optimise to minima. The B pre-complex is η¹-arene (Pd–C29 2.221, Pd–C28 2.867 Å), and the CMD saddle has C28–H 1.432, N53–H 1.477 Å with the same proton-transfer mode. Acrylate binding (+7.2) and the π-complex are essentially isosteric with A (Pd–Cβ 2.148, Pd–Cα 2.182 Å).

The **B insertion saddle is not reliable**. OptTS started from the pseudo-enantiomer of TS_ins_A (job `9665ba27…`) was stopped while still descending (several imaginary modes), and the only converged B saddle comes from a relaxed C28⋯Cβ scan that began in a conformer 10.4 kcal/mol above pi_B (scan energies −2358.7642 → −2358.7307 Eh); it lies 18.5 kcal/mol above TS_ins_A (18.5 in Gibbs energy, 18.0 in electronic energy), which is not chemically credible as a diastereomeric difference. It is reported as an upper bound and is not used in any selectivity claim.

### 4.4 Product connectivity implied by the insertion regiochemistry

In both insertion saddles the forming bond is C28–Cβ with Pd on Cα (TS_ins_A: C28–Cβ 1.945, C28–Cα 2.818, Pd–Cα 2.089, Pd–Cβ 2.294 Å; the corresponding B values are 1.924/2.846/2.102/2.248 Å). The insertion product is therefore the linear alkyl C28–CH₂–CH(Pd)–CO₂tBu. β-hydride elimination from Cβ (which retains two H) would form C28=CH–CO₂tBu, i.e. the observed connectivity of P (alkenyl on C28, ester on the terminal carbon), with the E arrangement favoured by the trans relationship in that intermediate. The elimination step and the E/Z ratio were not computed, but the regiochemistry of the computed step is the one that leads to P rather than to the branched 2-aryl acrylate.

## 5. The productive step that distinguishes A and B

The CMD step is the only one for which a **matched diastereomeric transition-state pair** exists. TS_CMD_A and TS_CMD_B have the same atoms and the same coordination (Pd–O 2.074/2.080, Pd–N53 2.027/2.021, Pd–C28 2.075/2.080 Å), mirror-related helicity, and the same proton-transfer mode at −1403.6/−1396.8 cm⁻¹. Their Gibbs energies at 363.15 K differ by

- **ΔΔG‡ = G(TS_B) − G(TS_A) = −1.803 kcal/mol** (B lower),
- ΔΔE = −2.312 kcal/mol,
- k_B/k_A = exp(−ΔΔG‡/RT) = **12.2**,
- implied ee = tanh(−ΔΔG‡/2RT) = **84.8%** (B-configured major).

For comparison, 95% ee corresponds to 2.64 kcal/mol (90% to 2.12). The computed discrimination is thus 0.84 kcal/mol short of the observed value — the right order of magnitude for a CMD step but not an exact reproduction.

Two points determine how this number is used. First, the barriers *from each pre-complex* are 37.17 (A) and 33.04 (B) kcal/mol; they differ by more than the TS–TS gap because the pre-complexes have different hapticity (η² for A, η¹ for B). Under equal substrate availability (racemic S, rapid binding equilibrium) the product ratio is governed by the transition-state difference, not by the binding energies; this is the Curtin–Hammett assumption, and it is stated rather than proven for the real mixture. Second, in this model CMD is effectively irreversible: its reverse barrier (38.1/34.5 kcal/mol) and the downstream insertion barrier from the palladacycle + acrylate (27.1 kcal/mol for A) both lie well above the CMD barrier, so CMD can set the configuration of the product.

## 6. Configurational inversion of S (MeCN, 353.15 K)

| Quantity | Value |
|---|---|
| ΔE‡ | 29.06 kcal/mol |
| ΔG‡ (353.15 K) | **29.53 kcal/mol** |
| k (Eyring) | 3.93×10⁻⁶ s⁻¹ |
| inversion half-life | 49.0 h |
| racemisation half-life (ln2/2k) | 24.5 h |
| extrapolated racemisation half-life at 363.15 K | 7.5 h |

The saddle (one imaginary mode, −29.3 cm⁻¹) is a ring-twist: φ₁ +25.2, φ₂ +18.2, ω −13.2° sit between the A minimum (−43.8, +43.5, −70.5°) and the B side. Minimisation from +1.0 Å along the mode returns S_A; from −1.0 Å it gives a B-side **pyridyl rotamer B′** (ω +64.1°, pyrot −103.8°, E = −1332.4321 Eh). A DFT relaxed pyridyl-rotation scan (15 converged points, job `d140b498…`) takes B′ to the B minimum (ω +70.6°, E = −1332.4494 Eh, the mirror of S_A) with a maximum rise of only 0.11 kcal/mol at −86.3°, so B′ → B is essentially barrierless. This establishes connectivity A ↔ B through a single saddle plus a free pyridyl rotation.

**Persistence assessment.** At 353.15 K, isolated S has a half-life of about two days; at the reaction temperature (363 K, extrapolating the same Gibbs barrier) the racemisation half-life is about 7.5 h. S is therefore not configurationally stable over the 6–36 h reaction, but — quantitatively — this isolated rate is *not* fast enough to keep the recovered substrate racemic (see §8).

## 7. Configurational inversion of P (n-octane, 398.15 K)

| Quantity | Value |
|---|---|
| ΔE‡ | 32.30 kcal/mol |
| ΔG‡ (398.15 K, vs global-minimum conformer) | **34.31 kcal/mol** (34.16 vs conformer c2) |
| k (Eyring) | 1.22×10⁻⁶ s⁻¹ |
| inversion half-life | 158 h |

Five DFT conformers of P were optimised (spread 0–3.6 kcal/mol; global minimum = B-configured, G = −1755.195255 Eh; A conformers c1/c2 lie 0.19/0.14 kcal/mol above it, c0/c3 at 3.60/3.56). The refined inversion saddle (TightOpt, DefGrid3) has exactly one imaginary mode at **−8.49 cm⁻¹**, delocalised over the CF₃ and peripheral hydrogens; its helicity descriptors (φ₁ +24.3, φ₂ −25.6, ω −31.7°) are intermediate between A and B. Displacing ±1.0 Å along the mode gives an A conformer (ω −69.8°) on one side and a B rotamer B′ (ω +39.5°, pyrot −92.9°) on the other. B′ is linked to the B global minimum by a converged xTB NEB-TS path whose four DFT single points lie at most 4.8 kcal/mol above B′ (about 17 kcal/mol below the inversion saddle), and the image next to B optimises to the B minimum (E = −1755.590977 Eh). A separate pyridyl-rotation saddle (13.01 kcal/mol above the global minimum, −51.9 cm⁻¹) does not change the helicity.

**Persistence assessment.** P is configurationally locked at 398 K (half-life ~6.6 days). Extrapolating the same Gibbs barrier to 363.15 K gives k = 1.7×10⁻⁸ s⁻¹, i.e. **<0.5% ee loss over 36 h** (95 → 94.6%). The supplied heating experiments (2 h in MeCN at 100/110/120/130 °C, 95/94/92/87% ee) are reproduced in trend and magnitude by the same barrier evaluated at those temperatures (predicted 94.9/94.7/94.1/92.2%); the observed losses correspond to an effective barrier of 33.4 kcal/mol, 0.9 kcal/mol below the computed octane value. This cross-check mixes solvents (computed octane, experimental MeCN) and is a consistency check, not a fit.

## 8. S versus P, and integration with the observed enrichment

**Comparison.** ΔG‡(P) − ΔG‡(S) = +4.78 kcal/mol and ΔE‡(P) − ΔE‡(S) = +3.24 kcal/mol; P is the more persistent molecule. The Gibbs difference includes 1.54 kcal/mol of thermal and solvation contribution and arises from two different definitions (S: MeCN, 353.15 K; P: n-octane, 398.15 K). The two numbers must not be combined into a single same-condition rate ordering; what is robust is the sign of the electronic-energy difference and the qualitative conclusion.

**Supported inference.** A racemic substrate that can invert, converted through a CMD step that prefers one configuration by 1.8 kcal/mol, with a product that cannot invert on the reaction time scale, is the qualitative pattern of a dynamic kinetic resolution. The B/A competition predicts ~85% ee from a racemic pool; the observed 95% ee lies 0.84 kcal/mol beyond the computed difference.

**What the kinetics show about the substrate racemisation.** An illustrative two-state calculation (not a DKR model) was run with S_A ⇌ S_B at the computed isolated rate (k_inv = 1.28×10⁻⁵ s⁻¹ at 363.15 K), irreversible consumption with k_B/k_A = 12.16, and the total conversion forced to the supplied yields (27/41/63/82% at 6/12/24/36 h):

| Scenario | recovered-S ee at 6 h | product ee at 6 h → 36 h |
|---|---|---|
| computed k_inv, computed k_B/k_A | 22% | 81 → 72% |
| no substrate inversion | 30% | 80 → 22% |
| k_inv × 10 | 5% | 84 → 84% |
| k_inv computed, k_B/k_A = 39 (95% ee) | 26% | 94 → 88% |

Observations: 0% ee of recovered S at every time and 95% ee of product at every time. The computed isolated inversion is **too slow** to reconcile either observation: it leaves a substantial kinetic-resolution ee in the recovered substrate and makes the product ee drift downwards as the slow enantiomer accumulates. A racemisation about ten-fold faster than the isolated one (barrier lower by ~1.7 kcal/mol) keeps the recovered S near 4% ee and the product ee constant. Such a rate could come from the acid (pyroglutamic acid, and HNO₃/AcOH formed in situ) or from Ag⁺/Pd coordination, none of which is modelled; alternatively the isolated barrier is overestimated by ~2 kcal/mol by the composite method.

Therefore the data support **a kinetic resolution operating on a rapidly racemising substrate** — the qualitative DKR picture — but not a complete DKR model, not an exact ee, and not the identity of the fast racemisation pathway. The product configuration (B-configured major in the model) also cannot be checked, because the supplied P SMILES encodes only connectivity and E-alkene geometry.

## 9. Validation of the calculations

**Minima and saddle points.** Every reported minimum has zero imaginary modes (Pd(L)(MeCN)₂, MeCN, acrylate, S_A at 353 and 363 K, pre2_A/B, post_A/B, pi_A, pi_B, all P conformers). Every reported saddle has been checked in its *final* Hessian: TS_CMD_A −1403.6, TS_CMD_B −1396.8, TS_ins_A −302.8, TS_ins_B_scan −320.0, S_TS_inv −29.3, P_TS_inv −8.49, P_rotTS −51.9 cm⁻¹. Optimisations terminated normally and reached ORCA's convergence criteria (`*** OPTIMIZATION RUN DONE ***`, `HURRAY`). Imaginary-mode counts were taken from the last frequency block; grep counts over whole logs are inflated by earlier Hessian cycles and were not used.

**Chemical assignment of each saddle.** Modes were not assigned visually: each was displaced by ±0.25 Å and the key distances followed. CMD: C28–H shortens/lengthens while N53–H lengthens/shortens (A: 1.222/1.670 and 1.684/1.202 Å; B: 1.195/1.674 and 1.728/1.229 Å) — a proton transfer. Insertion: C28–Cβ 1.748/2.143 (A) and 1.736/2.113 Å (B) — C–C bond formation. The S and P inversion modes change the ring helicity descriptors from one sign pattern to the other; the P rotation mode leaves them unchanged.

**Pathway connectivity.** Route A CMD: converged DFT IRC in both directions. Route B CMD: converged DFT IRC in both directions. The first-located A saddle (Pd–H 1.526 Å, −902.5 cm⁻¹) was excluded because its IRC endpoint is a Pd–H species (Pd–H 1.49, C–H 2.25, N–H 2.47 Å) rather than the CMD product; using it would have given a spurious ΔΔG. S inversion: quasi-IRC endpoints in both directions plus a 15-point relaxed pyridyl scan. P inversion: quasi-IRC endpoints in both directions plus an xTB NEB-TS with DFT single points and a DFT-optimised endpoint. The B insertion saddle is reported only as an upper bound because it belongs to an unmatched conformer (the matched OptTS was cancelled unconverged).

**Energies.** Each metric states its type (electronic or Gibbs), temperature, solvent, standard state and particle-number change; each cycle step carries an explicit Δn and the 2.4496 kcal/mol (363.15 K) ideal-gas → 1 mol/L correction. All cycle states share the Pd(L)(MeCN)₂ + S + acrylate reference with the two liberated MeCN carried through. Eyring rate constants are labelled as such, and the 363.15 K inversion rates are labelled as explicit extrapolations of one Gibbs barrier (no separate ΔH/ΔS fit).

**Excluded or superseded calculations** (retained in `report/results.json`, evidence E28): the Pd–H-type A saddle; the first P inversion saddle with two imaginary modes (−15.2/−13.3 cm⁻¹), superseded by the TightOpt/DefGrid3 one-mode saddle; the unconverged matched B insertion OptTS; and the earlier agostic Pd_pre/Pd_post complexes that are not IRC-connected to the matched CMD saddles.

## 10. Open questions

1. The dataset does not contain a matched B insertion saddle; insertion selectivity for B is therefore not computed. (For A, insertion is 27 kcal/mol from the palladacycle + acrylate, below the CMD barrier, so CMD is turnover- and selectivity-determining in the model.)
2. The reduced model (no acetate, Ag⁺, nitrate, explicit MeCN) over-stabilises the Pd(L)(S) complexes and gives CMD barriers of 33–37 kcal/mol from them, incompatible with the observed 36 h at 90 °C. The resting state and the absolute rate are unresolved; only the reference-free TS–TS difference is used.
3. The isolated S inversion is too slow to explain 0% ee of recovered S; the actual racemisation route (acid-, Ag- or Pd-assisted) was not located. A barrier ~1.5–2 kcal/mol lower than computed would reconcile the data.
4. The P inversion saddle is extremely soft (−8.49 cm⁻¹); its Gibbs energy is sensitive to the low-frequency treatment (ΔE 32.3 vs ΔG 34.3 kcal/mol).
5. No exact ee is predicted (85% vs 95%); the CMD ΔΔG‡ rests on one conformer per saddle, and the absolute product configuration cannot be compared with the supplied SMILES.
6. A complete DKR model — catalyst speciation, assisted racemisation, Curtin–Hammett verification under the real mixture, and turnover kinetics including β-hydride elimination and Ag⁺ reoxidation — remains to be built.

## 11. Data and provenance

All calculations are managed ORCA 6.1.1 jobs; each state and metric in `report/results.json` points to the job's `input.inp`, `stdout.log` and final geometry. Derived quantities come from three programmable jobs: `derived_tables_v2.py` (cycles, competition, Eyring; `outputs/derived/derived_v1.json`), `geom_checks.py` (descriptors, distances, mode displacements; `outputs/geom/geom_checks_v2.json`), `persistence_check.py` and `kinetic_illustration.py` (`outputs/derived/persistence_v1.json`, `outputs/derived/kinetic_illustration_v1.json`). The superseded previous version of this report and its results file are kept under `outputs/derived/` for audit.
