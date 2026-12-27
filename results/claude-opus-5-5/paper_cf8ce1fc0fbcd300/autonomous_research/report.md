# Case 03 – Competing formation of P1, P2 and P3 in the TMSCl/MeOH methanolysis of siloxy cyclopropene S

Machine-readable results: `report/results.json` (metric, state, evidence and claim IDs quoted below in `code font`).
Geometries (wB97X-D/def2-SVP/SMD) are in `report/geometries/*.xyz`; heavy-atom order equals the `atom_id` order of `data/molecules.json`.

## 1. Question and scope

Starting from preformed S (PhMe2Si–O–C(ring) bearing CHF2, with Ph on the adjacent sp2 ring carbon), with MeOH (3.0 equiv) and TMSCl (5 mol %) in CH2Cl2 at room temperature, three constitutional isomers can form:

| product | methoxy group on | molecules.json |
|---|---|---|
| P1 | ring carbon bearing Ph (sp3), CHF2 on the alkene | `COC1(c2ccccc2)C(C(F)F)=C1` |
| P2 | ring carbon bearing CHF2 (same carbon that carried OSi in S) | `COC1(C(F)F)C(c2ccccc2)=C1` |
| P3 | ring C–H carbon | `COC1C(c2ccccc2)=C1C(F)F` |

Only the methanol-functionalisation stage is treated. No experimental product ratio was supplied (`candidate_order_is_ranking = false`), and none is assumed.

## 2. Mechanistic model and proton inventory (`MODEL_MECH`)

TMSCl + MeOH generates acid. In the model, one proton is carried explicitly as MeOH2+ (charge- and atom-balanced):

1. S + MeOH2+ → SH+ + MeOH (protonation of the siloxy O)
2. SH+ → CAT+ + PhMe2SiOH (ring C–O heterolysis; CAT+ = 1-CHF2-2-Ph-cyclopropenium)
3. CAT+ + MeOH → TS_X → XH+ (C–O bond formation at one of the three ring carbons; X = P1, P2, P3)
4. XH+ + MeOH → X + MeOH2+ (deprotonation; the proton is returned)

Net reaction: S + MeOH → X + PhMe2SiOH; the acid is catalytic and cancels. The three products differ only in step 3. **Activation model:** Curtin–Hammett competition for a common free cation. The activation free energy of each C–O connectivity is defined as ΔG‡(X) = G(TS_X) − [G(CAT+) + G(MeOH)], with every species at 1 M. Differences between channels, ΔΔG‡, are therefore G(TS_X) − G(TS_Y), and the common reference cancels.

## 3. Computational methods

* **Conformers:** RDKit ETKDGv3/MMFF94 with RMSD de-duplication. 2–4 conformers per species (only one each for SH+ and the methanol species) were re-optimised by DFT. The lowest quasi-harmonic G conformer was used, and an audit (`E_assembly`) confirms that every conformer used is the family minimum. Alternatives lie 0.1–1.5 kcal/mol higher.
* **Geometries, frequencies, TS, IRC, scans** (`MODEL_DFT_SVP`): Gaussian 16 C.01 wB97X-D/def2-SVP, SMD(dichloromethane), `int=ultrafine`. TSs were found with `opt=(ts,calcfc,noeigentest)` and verified by frequencies and by IRCs in both directions.
* **Thermochemistry:** GoodVibes 4.3.0 at 298.15 K and 1 mol/L standard state for every species (`--conc 1.0`). Low frequencies were handled with Grimme quasi-RRHO entropy (τ = 100 cm⁻¹) and Head-Gordon quasi-harmonic enthalpy (100 cm⁻¹); frequencies were unscaled (`E_goodvibes`, `code/goodvibes_command.txt`).
* **Single points on SVP geometries:** wB97X-D/def2-TZVP SMD (`MODEL_TZ`, primary level for the charged path) and M06-2X/def2-TZVP SMD (`MODEL_M06`, sensitivity check). DLPNO-CCSD(T)/def2-TZVP (def2-TZVP/C, TightPNO, CPCM CH2Cl2) was run for the three neutral products (`MODEL_DLPNO`, best estimate; T1 = 0.0106–0.0107).
* **Gibbs energy at level L:** G = E(L) + [G_qh(SVP) − E(SVP)], using the same conformer throughout. All energies below are Gibbs energies in kcal/mol at 298.15 K, 1 M, CH2Cl2, unless marked "electronic" (ΔE, no ZPE or thermal terms).
* **Chemical assignment:** perceived bond graphs of all final structures are isomorphic to the intended SMILES. For each TS and adduct, the attacked ring carbon was identified (Ph / CHF2 / H) (`E_connectivity`).

## 4. Results

### 4.1 Validation of the stationary points

| structure | imaginary modes | key distance | IRC end points (wB97X-D/SVP, electronic) |
|---|---|---|---|
| TS_P1 (attack at C–Ph) | 1 (−261 cm⁻¹) | C···O 1.837 Å | → CAT+···MeOH (C–O 2.62 Å, −5.74) and → P1H+ (C–O 1.574 Å, −0.97) |
| TS_P2 (attack at C–CHF2) | 1 (−213 cm⁻¹) | C···O 1.854 Å | → CAT+···MeOH (2.41 Å, −2.04) and → P2H+ (1.554 Å, −1.29) |
| TS_P3 (attack at C–H) | 1 (−245 cm⁻¹) | C···O 1.930 Å | → CAT+···MeOH (2.51 Å, −1.68) and → P3H+ (1.567 Å, −1.79) |

All minima (S, SH+, CAT+, silanol, MeOH, MeOH2+, P1–P3, P1H+–P3H+) have zero imaginary frequencies. Each IRC branch descends monotonically from its TS (`E_irc_*`).

### 4.2 Formation channels (charged states; reference CAT+ + MeOH, 1 M each)

| quantity | definition | wB97X-D/TZVP | M06-2X/TZVP | wB97X-D/SVP |
|---|---|---|---|---|
| ΔG‡(P1) | G(TS_P1) − G(CAT+) − G(MeOH) | **18.70** | 17.78 | 12.02 |
| ΔG‡(P2) | G(TS_P2) − G(CAT+) − G(MeOH) | **11.64** | 9.43 | 4.57 |
| ΔG‡(P3) | G(TS_P3) − G(CAT+) − G(MeOH) | **10.68** | 9.93 | 5.44 |
| ΔΔG‡(P2 − P3) | G(TS_P2) − G(TS_P3) | **+0.96** | −0.50 | −0.87 |
| ΔΔG‡(P2 − P1) | G(TS_P2) − G(TS_P1) | **−7.07** | −8.35 | −7.45 |
| ΔΔE‡(P2 − P3), electronic | E(TS_P2) − E(TS_P3) | +0.80 | −0.66 | −1.03 |
| ΔΔE‡(P2 − P1), electronic | E(TS_P2) − E(TS_P1) | −6.83 | −8.11 | −7.21 |
| ΔG(P1H+) | vs CAT+ + MeOH | 19.61 | 17.62 | 11.97 |
| ΔG(P2H+) | vs CAT+ + MeOH | 12.30 | 9.16 | 4.33 |
| ΔG(P3H+) | vs CAT+ + MeOH | 11.82 | 9.95 | 5.35 |
| G(TS_P1) − G(P1H+) | | −0.91 | +0.16 | +0.06 |
| G(TS_P2) − G(P2H+) | | −0.66 | +0.27 | +0.24 |
| G(TS_P3) − G(P3H+) | | −1.14 | −0.03 | +0.09 |

Subtraction order: a negative ΔΔG‡(P2 − Y) favours P2 over Y.

**Nature of the activation.** Electronic energies relative to CAT+ + MeOH are small: +6.95 (P1), +0.12 (P2), −0.68 (P3) at wB97X-D/TZVP. On the SVP electronic surface each TS lies only 0.9–1.3 kcal/mol above its adduct. Along the IRC it lies 1.7–2.0 (P2, P3) or 5.7 (P1) kcal/mol above the last point on the encounter side. After TZ single points and thermal corrections, the TS free energy falls *below* that of the adduct by 0.7–1.1 kcal/mol. This is the usual sign that a saddle on the lower-level surface has essentially no barrier on the free-energy surface. So C–O bond formation has no significant intrinsic barrier. The computed ΔG‡ (≈10–12 kcal/mol for P2/P3 and ≈19 for P1 at TZ) consists mainly of the cost of bimolecular association at 1 M and of how stable each oxonium adduct is. The "barrierless" statement refers specifically to the free-energy profile relative to the adduct, using TZ//SVP energies with SVP thermal corrections. A small electronic saddle does exist on the SVP surface (`C3_activation_nature`).

**Comparison of the channels.** Attack at the Ph-bearing carbon (P1) is disfavoured by 7–8 kcal/mol at every level. Mechanistically, this channel destroys the conjugation of Ph with the cationic ring and leaves an alkene that carries only CHF2. For P2 versus P3 the difference is below 1 kcal/mol, and its sign changes with method: +0.96 at wB97X-D/TZVP versus −0.50 and −0.87 at M06-2X/TZVP and wB97X-D/SVP. Both channels must therefore be considered competitive. The computations do not resolve which one forms faster.

### 4.3 Ionisation of S (common to all channels)

| step | wB97X-D/TZVP | M06-2X/TZVP | wB97X-D/SVP |
|---|---|---|---|
| S + MeOH2+ → SH+ + MeOH | −4.52 | −2.72 | −4.50 |
| SH+ → CAT+ + PhMe2SiOH | −14.10 | −13.41 | −4.09 |

Relaxed scan of the SH+ ring C5–O4 bond (wB97X-D/SVP, electronic): ΔE = 0, 0.97, 2.56, 3.83, 4.38, 4.26 kcal/mol at C–O = 1.50, 1.60, 1.70, 1.80, 1.90, 2.00 Å. The Si–O bond shortens from 1.84 to 1.74 Å over the same range. The profile passes a maximum of about +4.4 kcal/mol near 1.90 Å, which is consistent with a facile ionisation. The scan was stopped after 6 of 16 points, and no TS was optimised. The ionisation free energy depends strongly on basis set (SVP vs TZVP).

### 4.4 Neutral products (computed separately from the charged formation states)

| quantity (G, kcal/mol) | DLPNO-CCSD(T)//SVP (best) | wB97X-D/TZVP | M06-2X/TZVP | wB97X-D/SVP |
|---|---|---|---|---|
| G(P2) − G(P3) | **−2.31** | −1.04 | −2.59 | −2.63 |
| G(P1) − G(P2) | **+7.42** | +7.74 | +8.32 | +7.43 |
| G(P1) − G(P3) | **+5.11** | +6.70 | +5.73 | +4.80 |
| ΔE(P2 − P3), electronic | −2.73 | −1.46 | −3.01 | −3.05 |

Stability order (all levels): **P2 < P3 < P1** (P2 most stable). The P1 penalty (7.4–8.3 kcal/mol) is robust. The P2/P3 gap (1.0–2.6 kcal/mol) is the method-sensitive part, with wB97X-D/TZVP giving the smallest value. P2 keeps the Ph group conjugated with the ring C=C and places OMe on the carbon bearing the electron-withdrawing CHF2. In P3 the alkene carries both Ph and CHF2. In P1 the alkene loses its conjugation with Ph.

Overall reaction S + MeOH → X + PhMe2SiOH (acid cancels): P1 +4.56 / +3.64, P2 −3.19 / −4.67, P3 −2.14 / −2.08 kcal/mol (wB97X-D/TZVP / M06-2X/TZVP). Only P2 and P3 are exergonic products.

Proton-transfer steps XH+ + MeOH → X + MeOH2+ (wB97X-D/TZVP): +3.57 (P1), +3.14 (P2), +4.66 (P3). These values depend on the MeOH2+ proton-carrier model (see §5).

### 4.5 Do formation and stability agree? Direction of redistribution

* **P1:** both criteria disfavour it. Its TS is 7–8 kcal/mol higher, it is the least stable product (5–8 kcal/mol), and its overall formation is endergonic. P1 can still form reversibly, but it is not thermodynamically favoured.
* **P2 vs P3:** the formation step does not discriminate between them (|ΔΔG‡| ≤ 1 kcal/mol, method-dependent sign), whereas product stability favours P2 by 1.0–2.6 kcal/mol (2.3 at DLPNO-CCSD(T)). Kinetic formation may therefore yield both P2 and P3, and stability selects P2.
* **Redistribution:** every computed step linking the products back to CAT+ has a low barrier in this model: O-protonation, then C–O heterolysis of XH+ with G(TS) − G(XH+) ≤ ~0.3 kcal/mol at every level. Under acid, re-ionisation could therefore return P3 (and P1) to the common cation. The computed free energies support redistribution in the direction **P3 → P2 and P1 → P2/P3**, i.e. toward the thermodynamically preferred P2.
* This is a thermodynamic direction only. Exchange rates, time courses (the stated reaction time is 5 min) and equilibrium ratios were **not** computed. Whether interconversion actually occurs under the reaction conditions depends on the unspecified acid activity.

## 5. Approximations, near-degeneracies and limitations

* **Acid and counter-ion are not explicit.** HCl generation, the chloride counter-ion and silyl by-products are not modelled. MeOH2+ in implicit CH2Cl2 serves as the proton carrier, so absolute protonation and deprotonation energies (and the 1 M association free energies) are model-dependent. Comparisons among the three channels at the TS and adduct stage involve identical compositions and are unaffected by this choice.
* **Method sensitivity.** The P2/P3 TS ordering, the P2H+/P3H+ ordering (P3H+ lower by 0.5 kcal/mol at wB97X-D/TZVP, higher by 0.8 at M06-2X) and the size of the P2/P3 neutral gap all vary with method. The P2 < P3 < P1 product order and the P1 kinetic penalty do not.
* **Single-point approach.** TZ and DLPNO energies are single points on SVP geometries with SVP thermal corrections. The negative TS-minus-adduct free energies at TZ are an artefact of this approach on an almost flat surface, not a physical "negative barrier".
* **Encounter complexes** were not optimised, only located as IRC end points.
* **Conformational sampling is limited** (2–4 DFT conformers per species, one TS conformer per channel).
* **Failed or abandoned attempts (retained in the evidence or listed here):**
  * Forward C···O addition scans crashed (segmentation fault) or failed to converge.
  * Reverse scans from P3H+ stalled near 1.66 Å.
  * P3 TS guesses at 1.80 and 2.00 Å hit the 100-step limit (`E_fail_TSP3_1p80`, `E_fail_TSP3_2p00`); the 1.90 Å guess converged to TS_P3.
  * P1_c02 had SCF oscillation and was cancelled.
  * P1H_c06 did not converge (`E_fail_P1H_c06`).
  * The first IRC runs stopped in l123 in their second direction and were rerun with the LQA integrator.
  * The first DLPNO jobs exceeded the memory limit and were rerun with `%maxcore 2500`.
  * The SH+ scan was cancelled after 6 points.
* **Not computed:** kinetic simulations, rate constants and equilibrium ratios.

## 6. Conclusions

1. All three isomers can be explained by methanol capture of one common cyclopropenium ion, generated from S by acid-promoted ionisation (O-protonation followed by low-barrier C–O heterolysis), at its three ring carbons. P1, P2 and P3 correspond to C–O bond formation at the Ph-, CHF2- and H-bearing carbons respectively. Each connectivity has an IRC-verified TS.
2. C–O bond formation has essentially no intrinsic barrier. Relative to CAT+ + MeOH (1 M), ΔG‡ = 18.7 (P1), 11.6 (P2) and 10.7 (P3) kcal/mol at wB97X-D/TZVP. ΔΔG‡(P2 − P3) = +0.96 (−0.50 at M06-2X), so P2 and P3 compete on equal footing. ΔΔG‡(P2 − P1) = −7.1 (−8.4 at M06-2X), so P1 formation is disfavoured.
3. Neutral-product stability: P2 < P3 < P1, with G(P2) − G(P3) = −2.3, G(P1) − G(P2) = +7.4 and G(P1) − G(P3) = +5.1 kcal/mol (DLPNO-CCSD(T)//wB97X-D/SVP + qRRHO, 298.15 K, 1 M, CH2Cl2).
4. Formation and stability agree that P1 is disfavoured. They differ for P2/P3: formation is unselective while thermodynamics favours P2. Because the steps linking the products to the common cation have low barriers, the energies support acid-mediated redistribution toward P2 (P3 → P2, P1 → P2/P3), but rates and equilibrium ratios were not computed.
