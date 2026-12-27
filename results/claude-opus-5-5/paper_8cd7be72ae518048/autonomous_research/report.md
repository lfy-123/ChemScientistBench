# Pd/dippf-Catalysed Heck Reaction of 1,2-Dihydronaphthalene: α/β Regioselectivity Study

## Overview

This report presents a DFT investigation of α/β regioselectivity in the Pd/dippf-catalysed Heck arylation of 1,2-dihydronaphthalene (S) with 4-tert-butyliodobenzene under two condition sets. The two sets differ by the presence or absence of exogenous iodide (n-Bu4NI), which the computation explains by selecting between a cationic κ²-dippf catalyst manifold (iodide-poor, α-selective) and a neutral κ¹-dippf manifold (iodide-rich, β-selective). Styrene was used as a matched model-olefin control.

---

## 1. Computational Methods

**Geometry and thermochemistry.** All stationary points were optimised with the r2SCAN-3c composite functional and def2-mSVP basis set, with the CPCM continuum solvation model for diethyl ether, using ORCA. Harmonic frequency calculations at the same level confirmed each minimum (zero imaginary frequencies) and transition state (exactly one imaginary frequency). Thermochemical corrections were computed at T = 373.15 K under a 1 mol/L standard state using the Grimme quasi-RRHO treatment (ω₀ = 100 cm⁻¹, α = 4), which dampens spurious entropy contributions from low-frequency modes. Each species carries a +2.54 kcal/mol concentration correction (RT ln(RT/p₀ × 1000 L m⁻³)) relative to the 1 atm ideal gas reference. All reported Gibbs free energies G are composite quantities: G = E(r2SCAN-3c) + G_corr_1M (from the same level).

**Higher-level single points.** Single-point energies were computed at wB97X-D4/def2-TZVP (CPCM diethyl ether) on every r2SCAN-3c optimised geometry. The composite higher-level G replaces the r2SCAN-3c electronic energy while keeping the r2SCAN-3c thermal correction: G(wB97X-D4) = E(wB97X-D4/def2-TZVP) + G_corr_1M(r2SCAN-3c). Conclusions are drawn from both levels; wB97X-D4 is taken as primary.

**Barrier definition.** For each regioisomeric migratory-insertion transition state TS_X, the activation free energy is:

    ΔG‡(X) = G(TS_X) − G(catalyst reference) − G(free olefin)

The regioselectivity discriminant is defined as:

    ΔΔG‡ = ΔG‡(β) − ΔG‡(α)

So ΔΔG‡ > 0 means the α insertion TS is lower (α preferred), and ΔΔG‡ < 0 means the β insertion TS is lower (β preferred).

**Regiochemical assignment.** For 1,2-dihydronaphthalene: α = aryl delivered to C4 (the benzylic olefinic CH, the end adjacent to the aromatic ring), β = aryl delivered to C3. The α product is therefore 1-(4-tert-butylphenyl)-1,2-dihydronaphthalene and the β product is 3-(4-tert-butylphenyl)-1,2-dihydronaphthalene, matching the supplied product descriptions. For styrene: α = aryl to the CHPh carbon (branched, internal), β = aryl to the CH₂ carbon (linear, terminal).

**Transition-state validation.** The imaginary-mode eigenvector of every TS was analysed (tsmode.py) and confirmed to be dominated by the forming aryl-C/olefin-C bond with concerted Pd–C bond breaking, in the −244 to −321 cm⁻¹ range. Pseudo-IRC endpoints were generated for all eight cationic TSs by displacing ±0.35 Å along the normalised imaginary mode and re-optimising. Reactant-side endpoints converged to κ²-bound olefin complexes (zero imaginary frequencies; Pd–C_ipso ≈ 2.05 Å, C_ipso···C_β ≈ 2.8 Å, two Pd–P contacts, no Pd–I). Product-side endpoints converged to alkylpalladium insertion products (new C–C bond 1.52–1.55 Å; zero imaginary frequencies). Two directly optimised cationic olefin complexes were discarded because the dippf isopropyl groups formed artefactual contacts with the olefin π-system; the IRC reactant-side endpoints were used in their place.

---

## 2. Catalyst Models

**Cationic κ²-dippf manifold (iodide-poor, α-selective conditions).** Under Pd(dba)₂/dippf/DABCO conditions without added iodide, the active arylpalladium species is proposed to be the three-coordinate cationic [(4-tBuPh)Pd(κ²-dippf)]⁺ (ArPd_k2_cation_c0, charge +1). This species arises from iodide dissociation from the neutral ArPdI(κ²-dippf) precursor; the computed unassisted iodide dissociation free energy is +26.6 kcal/mol (r2SCAN-3c, 1 mol/L CPCM). DABCO or base-assisted halide abstraction would lower this cost but was not modelled explicitly. The open coordination site on the three-coordinate cation binds the olefin directly with modest endergonicity.

**Neutral κ¹-dippf manifold (iodide-rich, β-selective conditions).** Under Pd(OAc)₂/dippf/KOPh/n-Bu4NI conditions with added iodide, iodide is retained and the catalyst resting state is neutral ArPdI(κ²-dippf) (ArPdI_k2_c0). Olefin coordination to the square-planar κ² species is geometrically blocked; it requires prior P-arm dissociation to a three-coordinate κ¹ species. The lowest optimised κ¹ isomer (ArPdI_k1_iso1_c0) is T-shaped with the remaining phosphine trans to iodide and the aryl group occupying the open site. The computed P-arm dissociation free energy is +50.7 kcal/mol (r2SCAN-3c), making ArPdI_k1_iso1_c0 a strained high-energy intermediate. The κ¹ species then binds the olefin exergonically (see Section 4). Because the kappa1 reference itself is so high in energy, absolute barriers referenced to it are non-physical (near or below zero), so only within-manifold regioisomeric differences (ΔΔG‡) are interpreted from the neutral kappa1 barriers. All-in total barriers referenced to the common κ² resting state are computed separately for context.

---

## 3. α/β Activation Free Energies

### 3.1 Cationic κ²-dippf manifold, 1,2-dihydronaphthalene

Reference: ArPd_k2_cation_c0 + free S

| Level | ΔG‡(α) | ΔG‡(β) | ΔΔG‡(β−α) | Preferred | Ratio β/α |
|---|---|---|---|---|---|
| r2SCAN-3c | +14.10 | +14.65 | +0.55 | α | 0.48 |
| wB97X-D4/def2-TZVP | +18.13 | +19.34 | +1.21 | α | 0.20 |

All energies in kcal/mol. The observation-implied discriminant from the supplied α/β = 7:1 ratio at 373.15 K is +1.44 kcal/mol. The computed wB97X-D4 ΔΔG‡ of +1.21 kcal/mol matches the sign and is within 0.23 kcal/mol of the implied value, well within the expected DFT error.

The α preference arises because the benzylic C4 carbon provides partial stabilisation of the nascent aryl–C bond at the TS through hyperconjugative and inductive effects from the adjacent aromatic ring, while the β (C3) transition state lacks this stabilisation.

### 3.2 Neutral κ¹-dippf manifold, 1,2-dihydronaphthalene

Reference: ArPdI_k1_iso1_c0 + free S

| Level | ΔG‡(α) | ΔG‡(β) | ΔΔG‡(β−α) | Preferred | Ratio β/α |
|---|---|---|---|---|---|
| r2SCAN-3c | +0.57 | −2.92 | −3.49 | β | 111 |
| wB97X-D4/def2-TZVP | +5.19 | +1.49 | −3.70 | β | 147 |

The kappa1 reference is a strained intermediate 50.7 kcal/mol above the kappa2 resting state, so the near-zero or negative values for the kappa1-referenced barriers are not meaningful as absolute rates. What matters is the sign and magnitude of the discriminant. The computed ΔΔG‡ of −3.49 to −3.70 kcal/mol robustly predicts β preference, consistent with the supplied β/α = 45:1 observation (implied discriminant −2.82 kcal/mol). The overshoot (−3.5 vs −2.8 kcal/mol) is consistent with the neglect of ion pairing, the high n-Bu4NI concentration, and solvation effects not captured by the continuum model.

The reversal of regioselectivity in the neutral manifold arises primarily from the geometric constraints of the κ¹ coordination environment. With iodide cis to the open site, the olefin binds with iodide and aryl on adjacent coordination sites. This arrangement preferentially delivers the aryl group to C3 (β) because the approach geometry from the κ¹ T-shaped complex has less steric congestion at the C3 end than at the C4 benzylic end.

---

## 4. Olefin-Bound State Access and Binding Energies

Binding/access energies separate the cost of reaching olefin-bound states from competition within those states.

**Cationic κ²-dippf complexes (IRC reactant-side endpoints).**

| Complex | Level | ΔG_bind |
|---|---|---|
| TS_cat_S_a_up_c0_R (α-approach) | r2SCAN-3c | +4.36 |
| TS_cat_S_a_up_c0_R (α-approach) | wB97X-D4 | +2.01 |
| TS_cat_S_b_dn_c0_R (β-approach) | r2SCAN-3c | +6.11 |
| TS_cat_S_b_dn_c0_R (β-approach) | wB97X-D4 | +4.38 |
| TS_cat_sty_a_up_c0_R (styrene α) | r2SCAN-3c | +3.19 |
| TS_cat_sty_b_dn_c0_R (styrene β) | r2SCAN-3c | −0.35 |

All ΔG_bind in kcal/mol relative to [ArPd_k2_cation + free olefin]. The cationic coordination site binds both olefins with mild endergonicity (+2 to +6 kcal/mol), so olefin-bound states are directly accessible under the iodide-poor conditions. The activation free energy from the complex to the TS (ΔG_insert = ΔG‡_total − ΔG_bind) is +7 to +16 kcal/mol.

**Neutral κ¹-dippf complexes.**

The neutral κ¹ olefin complexes OC_neu_S_iso2_inplane_up_c0 and OC_neu_sty_iso1_perp_up_c0 are strongly bound relative to their κ¹ reference (binding energy −17.8 kcal/mol for S and −12.8 kcal/mol for styrene), which is why kappa1-referenced TS barriers are near or below zero. However, referenced to the actual κ² resting state plus free olefin, the combined access free energy (P-arm dissociation + olefin binding) is:

| System | Level | ΔG_access |
|---|---|---|
| 1,2-dihydronaphthalene κ¹ OC | r2SCAN-3c | +32.9 |
| styrene κ¹ OC | r2SCAN-3c | +37.9 |

All energies in kcal/mol. Olefin-bound states in the neutral manifold are therefore roughly 30–38 kcal/mol less accessible than in the cationic manifold, explaining why iodide retention both changes the regiodirection and suppresses the overall reaction rate (lower combined yield under β-selective conditions).

The total barrier from the neutral κ² resting state to the neutral β TS (the productive channel under iodide-rich conditions) is approximately +47.8 kcal/mol (r2SCAN-3c), compared with approximately +40.7 kcal/mol for the cationic α channel (including the iodide-loss cost). This 7 kcal/mol difference in total effective barriers is consistent with the lower combined yield observed under the β-selective conditions.

---

## 5. Styrene Control

Styrene reproduces the manifold-determined regiodirection in both conditions and shows the expected substrate dependence.

**Cationic κ² manifold, styrene:**

| Level | ΔG‡(α) | ΔG‡(β) | ΔΔG‡(β−α) |
|---|---|---|---|
| r2SCAN-3c | +10.19 | +11.63 | +1.44 |
| wB97X-D4/def2-TZVP | +13.71 | +16.03 | +2.32 |

Styrene is α-selective in the cationic manifold, same direction as 1,2-dihydronaphthalene, with a somewhat larger discriminant (+1.44/+2.32 vs +0.55/+1.21 kcal/mol). The difference in discriminants (ΔΔΔ G‡ = +0.89/+1.11 kcal/mol) reflects the stronger α-directing stabilisation at the internal (CHPh) carbon of styrene: direct conjugation with the phenyl group at the forming C–C bond stabilises the α TS more than the allylic-benzylic stabilisation available in the cyclic substrate.

Insertion barriers are uniformly 3–4 kcal/mol lower for styrene than for 1,2-dihydronaphthalene on the same catalyst reference (ΔΔG‡_insert_a = −3.9 kcal/mol, ΔΔG‡_insert_b = −3.0 kcal/mol at r2SCAN-3c), consistent with styrene's greater reactivity in Heck reactions.

The β-side styrene cationic complex is the only exergonic cationic binding case (ΔG_bind = −0.35 kcal/mol, r2SCAN-3c), suggesting a very flat binding energy surface for styrene.

**Neutral κ¹ manifold, styrene:**

| Level | ΔG‡(α) | ΔG‡(β) | ΔΔG‡(β−α) |
|---|---|---|---|
| r2SCAN-3c | −4.07 | −5.40 | −1.33 |
| wB97X-D4/def2-TZVP | +0.13 | −0.07 | −0.20 |

Styrene is β-selective in the neutral manifold, same direction as 1,2-dihydronaphthalene, but with a substantially weaker discriminant (−1.33 at r2SCAN-3c, −0.20 at wB97X-D4). The near-zero wB97X-D4 value indicates that the β preference for styrene in the neutral manifold is method-sensitive and close to degenerate; no experimental benchmark exists to validate it. The reduced discrimination relative to the cyclic substrate arises because styrene lacks the fused-ring constraint that creates the geometric preference for the C3 (β) approach in the neutral κ¹ pocket.

---

## 6. Coordinator–Regioselectivity Connection

The central mechanistic conclusion is that catalyst coordination controls regiodirection, and substrate electronic structure modulates its magnitude:

1. **Iodide loss generates the cationic κ² species.** The uncoordinated site on the three-coordinate cation is symmetrically exposed and accommodates the olefin in both facial approaches with similar energy. Within this environment, the electronic stabilisation of the forming aryl–C bond at the benzylic/internal carbon (C4 of S, CHPh of styrene) is the dominant factor, selecting the α regioisomer.

2. **Iodide retention forces the neutral κ¹ pathway.** The κ² square-planar geometry blocks direct olefin coordination; the olefin must displace one phosphine arm. In the resulting T-shaped κ¹ complex, the iodide ligand and the steric profile of the dippf isopropyl groups create an asymmetric environment that preferentially orients the aryl group toward C3 (β) over the more hindered C4 benzylic site.

3. **Access cost and reactivity.** The P-arm dissociation adds ≈ 33 kcal/mol to the effective access cost in the neutral manifold relative to the cationic manifold, explaining the lower combined yield under the iodide-rich conditions. The regiodiscrimination and the access cost are distinct: ΔΔG‡ reflects competition within the accessible manifold, while ΔG_access determines how much catalyst populates the olefin-bound state.

---

## 7. Limitations and Unresolved Questions

- Absolute barriers in the neutral manifold referenced to the strained κ¹ minimum are physically non-meaningful as rates; only their difference is used.
- Iodide dissociation in the cationic pathway was computed as an unassisted 1 mol/L ion-pair separation; DABCO/KOPh halide abstraction would lower the effective cost.
- Counterion pairing (K⁺, n-Bu₄N⁺), salt concentration effects, and the difference in base identity between the two condition sets are not modelled.
- The computed β discriminant for 1,2-dihydronaphthalene (−3.5 to −3.7 kcal/mol) somewhat exceeds the observation-implied −2.82 kcal/mol.
- The neutral styrene discriminant is near zero at the wB97X-D4 level (−0.20 kcal/mol); no experimental benchmark exists.
- PBE0-D4/def2-TZVP single points were not completed for all species; wB97X-D4 is used as the primary higher level.
- One optimised transition-state face per regioisomer was retained; the symmetry-equivalent face is expected to be near-degenerate.
