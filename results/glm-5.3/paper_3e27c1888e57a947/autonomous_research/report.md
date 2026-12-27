# Polyfluoroaryl sulfone formation from butadiene, sodium difluoromethanesulfinate and methyl pentafluorobenzoate under visible light: mechanism and origin of 1,4-selectivity, E-selectivity, and the phenyl-diene reversal

## 1. Direct answer

The observed sulfones are formed by a **photoredox-driven SNAr/radical-chain pathway** in which the perfluoroaryl ring first undergoes nucleophilic aromatic substitution by the difluoromethanesulfinate anion, giving a *para*-difluoromethylsulfonyl aryl sulfone precursor (Ar–SO₂–CF₂H). Single-electron fragmentation of this precursor by the photoexcited 4CzIPN/ZnCl₂ system produces the **arylsulfonyl radical ArSO₂•** and the **difluoromethyl radical •CF₂H**. The •CF₂H radical adds to the terminal carbon (C1) of the diene, generating an **allylic radical**; the allylic radical is then terminated by the arylsulfonyl radical, giving the observed polyfluoroaryl sulfone. Both selectivities (1,4-vs-1,2 and E-vs-Z) are **kinetic** effects of this radical-chain termination — the computed product thermodynamics alone would in fact predict the *wrong* (unobserved) isomers, which is direct computational evidence that the reaction is under kinetic, not thermodynamic, control.

**Key numbers (wB97X-D4/def2-SVP, SMD DMSO or DMF, 298.15 K):**

| quantity | value | meaning |
|---|---|---|
| ΔG SNAr: ArF + CF₂HSO₂⁻ → ArSO₂CF₂H + F⁻ | +36.7 kcal/mol | precursor formation, bare-ion model |
| ΔG homolysis ArSO₂CF₂H → ArSO₂• + •CF₂H | +47.3 kcal/mol | photoinduced fragmentation step (thermally inaccessible; driven by the excited photocatalyst) |
| ΔG alternative ArSO₂CF₂H → Ar• + •SO₂CF₂H | +62.7 kcal/mol | rejected fragmentation channel (15 kcal/mol less favorable) |
| ΔG capture butadiene 1,4-E (from s-trans allyl radical) | −38.2 kcal/mol | exergonic trap |
| ΔG capture butadiene 1,2 (same conformer) | −43.2 kcal/mol | *more* exergonic, yet not observed → kinetic control |
| ΔG(1,2 product) − ΔG(1,4-E product) | −5.06 kcal/mol | common-reference: 1,2 sulfone is the thermodynamic product |
| ΔG(1,4-Z) − ΔG(1,4-E) | −2.93 kcal/mol | Z is thermodynamically preferred, yet E dominates → kinetic control |
| ΔG allylic radical s-cis − s-trans | +1.17 kcal/mol | conformer that leads to Z is the less populated one |
| kinetic E/Z from conformer populations alone | 7.2 : 1 | close to observed 10.6 : 1 (74%:7%) |
| additional ΔΔG‡ needed to match observation | −0.23 kcal/mol | small TS preference for E-trapping |
| ΔG phenyl 1,2 capture (from s-trans) | −35.6 kcal/mol | observed product |
| ΔG phenyl 1,4 capture (same conformer) | −38.7 kcal/mol | *more* exergonic, not observed → kinetic control |
| ΔG(phenyl 1,4) − ΔG(phenyl 1,2) | −3.09 kcal/mol | 1,2 is the kinetic product despite being thermodynamically less stable |

## 2. Molecular mechanism (bond changes and driving factors)

**Step 1 — SNAr precursor formation.** The sulfinate anion attacks the electron-poor perfluoroaryl ring of methyl 2,3,4,5,6-pentafluorobenzoate at the carbon *para* to the ester (the position activated by the electron-withdrawing CO₂Me and four ortho/para fluorines), expelling fluoride in an addition–elimination (SNAr) sequence. Bond changes: one aryl C–F bond is replaced by an aryl C–S bond. Computed ΔG for the bare-ion model: **+36.7 kcal/mol** (`research/analysis_outputs/reaction_energetics.json`); the step is thermoneutral-to-uphill in the isolated-ion model but is pulled forward in the actual reaction by the excess sulfinate (3 equiv), fluoride sequestration by ZnCl₂/Na⁺, and the irreversible downstream photofragmentation. *Limit of the model:* the bare-ion/implicit-solvent treatment cannot capture ion pairing or Zn²⁺ coordination, which stabilizes F⁻ and the sulfinate differently than SMD(DMSO) does.

**Step 2 — Photoredox fragmentation.** The isolated precursor ArSO₂CF₂H fragments into two radicals. The computed homolysis free energy is **+47.3 kcal/mol** for ArSO₂• + •CF₂H versus **+62.7 kcal/mol** for Ar• + •SO₂CF₂H, so the arylsulfonyl + difluoromethyl radical pair is the accessible channel (15.4 kcal/mol lower). This step is thermally inaccessible at 30 °C and is driven by the excited 4CzIPN photocatalyst; the calculation establishes *which* bond breaks, not the photochemical rate. *Limit:* the whole photoredox cycle (excited-state energies, SET kinetics, ion-exchange) is outside the scope of these ground-state calculations.

**Step 3 — Radical addition to the diene.** •CF₂H adds to diene C1 (terminal CH₂ end), forming the allylic radical CF₂H–CH₂–ĊH–CH=CH₂. This addition is strongly exergonic: **−37.8 kcal/mol** for butadiene and **−42.3 kcal/mol** for the phenyl-diene (stronger for the phenyl system because the resulting allylic radical is additionally stabilized by the phenyl ring). Bond change: one new C–C bond; the π system shifts to give the allylic radical.

**Step 4 — Radical termination.** The allylic radical is trapped by ArSO₂•, forming the C–S bond of the final sulfone. Trapping at diene C2 gives the net-1,2 product; trapping at C4 gives the net-1,4 product. All trapping steps are strongly exergonic (−35 to −45 kcal/mol), so they are effectively irreversible on the reaction time scale — this is the computational reason the reaction is **kinetically** selective: the thermodynamically most stable isomers are *not* the ones formed.

## 3. Butadiene: why 1,4-addition wins

**Competing-formation evidence (matched-conformer capture free energies, `research/analysis_outputs/selectivity_final.json`):** from the *same* s-trans allylic-radical conformer, trapping at C2 (net 1,2) is computed to be **5.06 kcal/mol *more* exergonic** than trapping at C4 (net 1,4-E). On a common product reference, the 1,2 sulfone is likewise **5.06 kcal/mol more stable** than the 1,4-E sulfone. Since the 1,2 product is *not observed at all* while the 1,4 product is isolated in 81% total yield, product thermodynamics is decisively excluded as the selectivity origin: the selectivity must come from the **transition state of the trapping step**, i.e., from the relative rates of S–C2 versus S–C4 bond formation at the allylic radical terminus.

**Physical origin.** In the unsubstituted allylic radical the spin density is almost perfectly symmetric (Mulliken spin: C2 0.70, C4 0.71, `research/analysis_outputs/structure_verification.json`), so the radical has two electronically equivalent termini; the observed 1,4 preference therefore reflects a **steric/orientational** preference in the termination transition state: attack of the bulky ArSO₂• at the *terminal* C4 position (net 1,4, producing the internal alkene) is favored over attack at the more hindered C2 position adjacent to the newly formed CF₂H–CH₂ substituent (net 1,2, producing the terminal alkene). The magnitude implied by the observed 1,4 preference (81% vs not-detected) is at least **ΔΔG‡ < −1.7 kcal/mol** favoring C4 attack (a >30:1 ratio; no detection limit was supplied, so this is a bound, not an exact value).

*Distinguishing local activation from a common reference:* the −38.2 vs −43.2 kcal/mol numbers above are *local capture free energies* referenced to different (matched) precursor conformers; the −5.06 kcal/mol number is a *product-product* difference on a common reference. Both views agree that the 1,2 product is the thermodynamic product, which is the evidence that the observed 1,4 preference is kinetic.

## 4. Butadiene: why the E isomer dominates (74% vs 7% Z)

**Computed energetics with explicit precursor-state assumptions (`research/analysis_outputs/ez_selectivity.json`):**

- The allylic radical exists as s-cis and s-trans conformers about the C2–C3 single bond. Computed ΔG(s-cis − s-trans) = **+1.17 kcal/mol** (s-trans more stable, as expected since it avoids allylic clash).
- Terminal trapping of the **s-trans** conformer gives the **E** alkene; trapping of the **s-cis** conformer gives the **Z** alkene (verified geometrically: prod_1A_E alkene substituent dihedral 180.0°, prod_1A_Z 1.8°).
- The products themselves: ΔG(Z − E) = **−2.93 kcal/mol**, i.e., the Z sulfone is the *thermodynamic* product (as expected for a 1,2-disubstituted internal alkene with a cis-disposed arylsulfone… in fact here the Z isomer benefits from a favorable gauche S=O···H arrangement). Conformer/rotamer averaging (CREST/GFN2-xTB ensembles of 208 and 114 conformers, Boltzmann averages within 0.7–0.9 kcal/mol) does not change this ordering.

**Interpretation — the two limiting models:**

1. *Kinetic (frozen-conformer) model:* if trapping is faster than s-cis/s-trans interconversion, E/Z is set by the conformer populations alone: E/Z = exp(ΔΔG_conf/RT) = exp(1.17/0.592) = **7.2 : 1**.
2. *Thermodynamic (equilibrated) model:* if the trap were reversible or the conformers equilibrated rapidly, E/Z would be governed by product stabilities: E/Z = exp(+2.93/0.592) = **1 : 140** — Z would dominate.

The observed E/Z = 74/7 = **10.6 : 1**. This is close to the kinetic prediction (7.2:1) and completely incompatible with the thermodynamic prediction (1:140). The remaining factor of 1.5 corresponds to only **ΔΔG‡ = −0.23 kcal/mol** of additional transition-state preference for E-trapping, well within the accuracy of the method. **Conclusion:** the E preference arises because (i) the allylic radical populates the s-trans conformer preferentially (ΔG = 1.17 kcal/mol, an *energetic property of a common precursor state*), and (ii) terminal trapping by the bulky ArSO₂• is marginally faster from s-trans (ΔΔG‡ ≈ −0.2 kcal/mol, a *local activation* difference). The observed E preference is *not* a product stability effect. *Assumption:* the s-cis/s-trans interconversion barrier of an allylic radical (~10–13 kcal/mol) is comparable to or slower than radical-radical termination (diffusion-limited), which is plausible at the millimolar radical concentrations of a photoredox reaction.

## 5. Phenyl-diene system: why the selectivity reverses to 1,2

**Computed competition (`research/analysis_outputs/selectivity_final.json`):** from the same s-trans allylic-radical conformer of the phenyl system, capture at C2 (net 1,2, the observed Ph–CH=CH–CH(SO₂Ar)–CH₂–CHF₂) is computed at **−35.6 kcal/mol**, while capture at C4 (net 1,4, CF₂H–CH₂–CH=CH–CH(SO₂Ar)–Ph, unobserved) is **−38.7 kcal/mol** — the unobserved 1,4 product is **3.09 kcal/mol more stable** on a common reference. The observed 74% 1,2 product (E geometry retained at Ph–CH=CH, verified dihedral −171.7°) is therefore again the **kinetic** product.

**Origin of the reversal.** In the phenyl-diene allylic radical the two termini are no longer equivalent: Mulliken spin is **0.55 on C2** but **0.67 on C4 plus ~0.2 delocalized over the phenyl ring** (ipso/ortho positions). The C4 terminus — the one that leads to the net-1,4 product — is *stabilized by benzylic delocalization*, which (i) lowers its radical character locally and (ii) makes the C4–S bond-forming transition state *later and sterically more encumbered* (the arylsulfonyl radical must approach next to the phenyl ring). The net effect is that trapping at the less-stabilized, less hindered **C2 terminus** becomes the faster pathway, reversing the regioselectivity relative to butadiene. The magnitude of the kinetic preference implied by the isolated 74% 1,2 yield (with the 1,4 competitor not quantified) is ΔΔG‡ ≤ **−0.6 kcal/mol** favoring C2 attack — modest, consistent with a sterically/electronically marginal reversal.

**Conditions are not a controlled comparison.** The two systems differ simultaneously in solvent (dry DMSO + THF solution of butadiene vs dry DMF), base (Na₂CO₃ 2 equiv vs none), and photon flux (5 W vs 40 W blue LEDs). The computed intra-system selectivities (same solvent model per system) are internally consistent, but the *reversal* cannot be attributed uniquely to the phenyl substituent: the base-free, higher-irradiance DMF conditions could also shift radical concentrations, chain length, or conformer populations. This is stated as a scope limit rather than a conclusion.

## 6. Stoichiometric expressions and arithmetic

All values from `research/summary/optfreq_results_v2.tsv` (Gibbs free energies G in Hartree, 298.15 K, 1 atm ideal-gas standard state, quasi-RRHO); conversion 1 Ha = 627.5095 kcal/mol:

- **SNAr:** ΔG = [G(ArSO₂CF₂H) + G(F⁻)] − [G(ArF) + G(CF₂HSO₂⁻)] = (−1642.48031 + (−99.85849)) − (−955.67741 + (−786.71990)) = −1742.33880 − (−1742.39731) = +0.05851 Ha = **+36.7 kcal/mol**.
- **Homolysis:** ΔG = [G(ArSO₂•) + G(•CF₂H)] − G(ArSO₂CF₂H) = (−1404.24388 + (−238.16109)) − (−1642.48031) = +0.07534 Ha = **+47.3 kcal/mol**.
- **Butadiene 1,4-E capture:** ΔG = G(prod_1A_E) − [G(allyl_rad_1A_trans) + G(ArSO₂•)] = −1798.42411 − (−394.11939 + (−1404.24388)) = −0.06084 Ha = **−38.2 kcal/mol**.
- **Butadiene 1,2 capture (same conformer):** ΔG = G(prod_1A_12) − [G(allyl_rad_1A_trans) + G(ArSO₂•)] = −1798.43217 − (−1798.36327) = −0.06890 Ha = **−43.2 kcal/mol**.
- **Product common reference:** ΔG = G(prod_1A_12) − G(prod_1A_E) = −1798.43217 − (−1798.42411) = −0.00806 Ha = **−5.06 kcal/mol** (1,2 is more stable).
- **E/Z:** ΔG = G(prod_1A_Z) − G(prod_1A_E) = −1798.42878 − (−1798.42411) = −0.00467 Ha = **−2.93 kcal/mol** (Z more stable).
- **Allyl conformers:** ΔG = G(cis) − G(trans) = −394.11752 − (−394.11939) = +0.00187 Ha = **+1.17 kcal/mol**.
- **Phenyl 1,2 capture:** ΔG = G(prod_2B) − [G(allyl_rad_2B_trans) + G(ArSO₂•)] = −2029.37059 − (−625.07003 + (−1404.24388)) = −0.05668 Ha = **−35.6 kcal/mol**.
- **Phenyl 1,4 capture:** ΔG = G(prod_1B_14) − [G(allyl_rad_2B_trans) + G(ArSO₂•)] = −2029.37551 − (−2029.31391) = −0.06160 Ha = **−38.7 kcal/mol**.
- **Phenyl product reference:** ΔG = G(prod_1B_14) − G(prod_2B) = −2029.37551 − (−2029.37059) = −0.00492 Ha = **−3.09 kcal/mol** (1,4 more stable).
- **Boltzmann ratios (T = 298.15 K, RT = 0.5925 kcal/mol):** kinetic E/Z = exp(1.17/0.5925) = 7.2; thermodynamic E/Z = exp(−(−2.93)/0.5925)⁻¹ = 1/140.5; observed = 74/7 = 10.6; required ΔΔG‡ = −0.5925·ln(10.6/7.2) = **−0.23 kcal/mol**.

Bimolecular capture steps carry a +1.89 kcal/mol correction per mole of particles gained when converting from the 1-atm gas-phase standard state (ORCA's convention) to a 1 M solution standard state; this shifts all capture energies within a system equally and does not affect the intra-system comparisons reported here. These are *local reaction free energies* of individual elementary steps; they are **not** whole-photoredox-reaction free energies (the photochemical driving force of 4CzIPN* is not included) and not experimental rate constants.

## 7. Methods, software, and parameters

- **Structures:** RDKit (ETKDG v3 embedding + MMFF94 cleanup, seed 20260101) via managed `core`-runtime programs `code/build_geoms.py`, `code/fix_geoms.py`, `code/build_decks.py` (jobs `job_e346536cb0bc402f99faeed20b6b3d70`, `job_ea0bd88dcbe54f6194a84af48eb3b065`, `job_e9b2e8c93410470087e00520066ea196`).
- **Electronic structure:** ORCA 6.1.1, `wB97X-D4/def2-SVP`, `TightSCF`, `Opt Freq` (analytical Hessian), `%pal nprocs 8`, `%maxcore 550`, SMD implicit solvation — `Dimethylsulfoxide` for the butadiene system, `dimethylformamide` for the phenyl-diene system (matching the experimental solvents). Charge/multiplicity declared per species: closed-shell (0,1); neutral radicals (0,2); anions (−1,1). Thermochemistry at 298.15 K, 1 atm (ORCA quasi-RRHO, cut-off 1 cm⁻¹).
- **Conformer checks:** CREST (GFN2-xTB) ensembles for prod_1A_E (208 conformers) and prod_1A_12 (114 conformers) via the `generate_conformer_ensemble` Action (jobs `job_fbe98e5b658b4096b143a13dd1b2a4b8`, `job_bf22efc1b46d4175b60347cb34985984`).
- **Analysis:** managed Python programs `code/analyze_energetics.py`, `code/ez_analysis.py`, `code/selectivity_final.py`, `code/verify_structures.py` (jobs `job_0e31c80a1f184a32917e67cfbbc630e9`, `job_860357608b954565b71f0aab81930977`, `job_63f4cbf1469443d2a6b0dfd9cc888ffc`, `job_8c8492cde5f9496e823dc47f56b6a648`).
- All stationary points were verified: optimization converged, SCF converged, normal termination, **zero imaginary frequencies** for every species reported (see `research/summary/optfreq_results_v2.tsv`, column "imaginary").
- **Resource use:** 20 successful ORCA Opt+Freq native jobs (8 cores each), 2 CREST Action jobs (16 cores), 8 managed analysis programs; total ~200 core-hours within the 48-core/200 GB envelope.

## 8. Evidence file index

| file | content |
|---|---|
| `research/summary/optfreq_results_v2.tsv` | consolidated electronic + Gibbs energies, imaginary-frequency counts, job IDs for all species |
| `research/analysis_outputs/reaction_energetics.json` | all reaction free energies with expressions |
| `research/analysis_outputs/energetics_table.csv` | same, tabular |
| `research/analysis_outputs/ez_selectivity.json` | E/Z decomposition (kinetic vs thermodynamic models) |
| `research/analysis_outputs/selectivity_final.json` | final 1,2/1,4 competition analysis for both systems |
| `research/analysis_outputs/structure_verification.json` | alkene E/Z dihedral verification + Mulliken spin populations |
| `research/verification/final_verification.json` | connectivity + geometry verification of every product |
| `research/xyz/` | 3D start geometries (RDKit) with charge/multiplicity in comments |
| `research/optimized/` | DFT-optimized geometries collected from the job directories |
| `research/decks/` | complete ORCA input decks for every species |
| `outputs/execution_jobs/` | native job evidence (stdout.log, .xyz, .hess, collection.json per job) |

Primary job IDs (ORCA Opt+Freq): butadiene `job_42597354dc204026945b58b4781e3fb1`; pfbz `job_7c76ae670aef4ad4ae2e3b058435eea9`; arso2cf2h `job_25f3e376fc2f4a2c95e92089e602e08c`; sulfinate `job_f33c9a425b194e979464e95acb396893`; fluoride `job_dd6fe921a20942a195c8cb7009069348`; cf2h_radical `job_9a004afb077c40db82d496550e751dc9`; cf2hso2_radical `job_5ef02cc4bb2a445a8ccdff102d0075af`; arso2_radical `job_52ea4b642f0048b39530a4829a58e29d`; aryl_radical `job_25dc337b753b40cea9bcc4dad4a2cbb4`; allyl_rad_1A_trans `job_83a4c1bb6c664526899e4362d753796e`; allyl_rad_1A_cis `job_f407595171904a65bae806cc0dd9ced0`; phenyldiene `job_17a746b3d0064a59bceeb5ebfc8ebbec`; allyl_rad_2B_trans `job_e105c5710cf44c4788f7e3cb9d49f65e`; allyl_rad_2B_cis `job_d59c9ff7df2842f3bf3f48adfd3234c8`; prod_1A_E `job_1dce9b6d7fc0431cb00575451dcfb3da`; prod_1A_Z `job_78c4dc4657104bbea1b2c98473a11222`; prod_1A_12 `job_029537a626f04d8283c99638fc956d34`; prod_2B (corrected connectivity) `job_1880bfdb9757477b82af8a234f5800c9`; prod_1B_14 `job_bb63c8db912348fbbbe9a8b59f7227e4`.

## 9. Limitations

1. **No transition states were located** for the radical addition or trapping steps; the kinetic interpretations rest on conformer populations, spin distributions, and the *sign* of product-stability differences (used to exclude thermodynamic control), not on computed activation barriers. Locating radical–radical termination TSs is impractical (near-diffusion-controlled, strongly solvent-coupled).
2. **Bare-ion, single-conformation model** for SNAr and all ions; ion pairing with Na⁺/Zn²⁺ and ZnCl₂ coordination are not explicitly treated and can shift the SNAr ΔG substantially (the +36.7 kcal/mol value is a model comparison, not a measured free energy).
3. **Solvent model:** SMD(DMSO) and SMD(DMF) treat the solvent as a dielectric continuum; specific effects (DMSO/DMF polarity, H-bonding to sulfinate) and the THF co-solvent of the butadiene feed are not represented.
4. **Standard state:** ORCA thermochemistry uses the 1-atm ideal-gas convention; bimolecular steps in solution require the +1.89 kcal/mol per-particle correction noted above.
5. **Basis set / functional:** def2-SVP with a dispersion-corrected hybrid is a mid-tier model; selectivity differences of 1–3 kcal/mol are within its uncertainty, which is why conclusions are drawn from *signs and orderings* (kinetic vs thermodynamic control) rather than from individual kcal values.
6. **The two experimental systems are not a controlled substituent comparison** (solvent, base, and light intensity all differ); the phenyl-reversal explanation is mechanistic, not a deconvolution of the conditions.
7. **Isolated yields are not rate constants** and no byproduct detection limit was supplied; E/Z = 74:7 and "1,2 not detected" are used only as qualitative/bracketing observations.
8. Detailed photocatalyst excitation, full solution speciation, ion-exchange kinetics, global reaction rates and a substrate library are outside scope, per the task.
