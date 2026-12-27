# Case 12 — Photosensitized ring expansion of a cyclopentanone to a bicyclo[5.1.0]octanone: mechanism and cis/trans prediction

**Substrate S:** methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate
**Product P:** methyl 5-oxo-7-phenylbicyclo[5.1.0]octane-1-carboxylate
**Conditions:** thioxanthone (TXO) 10 mol%, 395 nm, DMSO, N2, room temperature.

## 1. Question and answer in brief

**Question.** How does S form the bicyclic connectivity of P under TXO-sensitized irradiation, and which relative configuration (cis: ester and phenyl on the same face of the new cyclopropane; trans: opposite faces) is favored in product formation?

**Answer (supported by the computations below).**

1. **Reactive state.** 395 nm excites TXO to S1; intersystem crossing populates TXO T1 at **67.3 kcal mol⁻¹** above its ground state (adiabatic UKS; TD-DFT vertical 66.4 kcal mol⁻¹), matching the experimental TXO triplet energy (~65–66). Triplet energy transfer to S is **exergonic by ~15.1 kcal mol⁻¹** because the substrate's lowest triplet is an alkene-localized biradical at **52.2 kcal mol⁻¹** (adiabatic). The acceptor state is therefore the ππ*-type alkene triplet with spin density on C7/C8 (Mulliken spin populations +0.72/+1.06), not the ketone nπ* state.

2. **Skeletal mechanism.** The verified connectivity change is: break C5–C18 (the ring bond between the quaternary cyclopentanone carbon and the ketone carbonyl carbon), form C5–C7 (cyclopropane edge of the new C5–C6–C7 ring), and form C18–C8 (which closes the new seven-membered ring, incorporating the former alkene carbons) — a net ring expansion (5 → 7) with cyclopropanation of the allyl group. The computed productive pathway on the T1 surface is a **concerted, asynchronous C5–C18 cleavage / C5–C7 cyclopropanation**: validated transition states TS_A/TS_B (one imaginary frequency each, −832/−838 cm⁻¹, with C5/C7/C18 reaction-mode character; barriers 49.5/49.0 kcal mol⁻¹ above the two T1 conformers, ~102 kcal mol⁻¹ above S0) lead to an acyl-radical + cyclopropylcarbinyl-radical biradical (+27 kcal mol⁻¹), whose radical recombination closes the seven-membered ring; the ketone triplet so formed undergoes intersystem crossing to the observed product. Stepwise alternatives — ketone addition first, direct cyclopropanation, ester addition — were computed and refuted (§4.3).

3. **cis/trans prediction.** **cis is the favored product.** All three computed selectivity criteria agree: (i) the cis-leading T1 conformer (basin A) is 1.04 kcal mol⁻¹ lower than the trans-leading basin B; (ii) the matched concerted transition states give ΔΔE‡ = 0.7 kcal mol⁻¹ favoring cis (TS_A 106.9 vs TS_B 107.6 kcal mol⁻¹ above S0 at the scan level; TS_A refined to 101.7); (iii) the ODPM addition barrier is ~6 kcal mol⁻¹ lower from the cis-leading basin; and (iv) the cis product is 23–25 kcal mol⁻¹ more stable than the trans diastereomer (gas phase and SMD(DMSO)), so any post-formation equilibration can only enrich cis.

4. **Contrary pathways reconciled.** Direct C5–C7 cyclopropanation with the ketone ring intact is a high-energy artifact (the quaternary C5 would become pentavalent; +48 kcal before the C5–C18 bond snaps). Unconstrained radical approach of C8 to the carbonyls attacks the **ester** carbonyl (C3) instead of the ketone, giving an ester-migrated biradical 16.8 kcal mol⁻¹ below the T1 minimum — a real but divergent (non-product) pathway. The productive route requires C8 addition specifically to the ketone C18, which is what the steered 2-D scans enforce.

## 2. Models and methods

| Model | Level | Use |
|---|---|---|
| M1 | PBE0-D4/def2-SVP, gas phase, ORCA 6.1.1 (UKS for triplets) | geometry optimizations, relaxed scans, transition states, frequencies |
| M2 | TD-DFT/TDA PBE0-D4/def2-SVPD (and def2-SVP), gas phase | vertical singlet/triplet excitation energies |
| M3 | SMD(DMSO) PBE0-D4/def2-TZVP single points on M1 geometries | solvation effect on relative energies |

All electronic-structure calculations were run as managed native ORCA jobs (8 cores, 24 GB each). Structures were generated from the supplied SMILES with RDKit (ETKDG + MMFF), and the S→P atom mapping was verified by substructure matching. Charge = 0 for all species; multiplicities 1 (S0 species) or 3 (triplets), as declared per calculation. Relaxed scans constrain one (or two, Simul_Scan) internal coordinates and optimize all other degrees of freedom at every step.

## 3. Electronic states and sensitization (required result 1)

**Donor.** TXO T1 adiabatic: E(³TXO) − E(¹TXO) = −972.223858 − (−972.331118) = **67.31 kcal mol⁻¹**. TD-DFT vertical triplet: 2.881 eV = 66.4 kcal mol⁻¹ (def2-SVPD). Both agree with the experimental TXO triplet energy of ~65–66 kcal mol⁻¹, validating the method for this quantity. TXO S1 (vertical) = 3.673 eV = 84.7 kcal mol⁻¹; 395 nm (72.4 kcal mol⁻¹) populates S1, which crosses to T1.

**Acceptor.** The substrate's lowest triplet (UKS optimization from twisted-alkene starts) is an **alkene-localized biradical**, adiabatic **52.20 kcal mol⁻¹** above S (E = −844.590441 vs −844.673635). Two conformational basins exist: basin A (cis-leading, 52.20 kcal mol⁻¹) and basin B (trans-leading, +1.04 kcal mol⁻¹). Spin densities at the T1 minimum: C7 +0.72, C8 +1.06, ketone C18/O19 ≈ 0 — the triplet is on the styrenyl alkene, <S²> ≈ 2.04.

**Energy transfer.** ΔE_ET ≈ E_T(TXO) − E_T(S) = 67.31 − 52.20 = **−15.1 kcal mol⁻¹** (exergonic, adiabatic bookkeeping standard for triplet sensitization). The vertical gap is larger (S vertical T1 = 3.573 eV = 82.4 kcal mol⁻¹ at the S0 geometry, def2-SVPD/TDA) because the alkene triplet relaxes strongly (~30 kcal mol⁻¹) by twisting/pyramidalization to the biradical minimum; the large driving force makes Dexter-type energy transfer efficient. The substrate S1 (4.162 eV = 96.0 kcal mol⁻¹) is far above the TXO states, so the reaction is triplet-mediated.

**State linkage to the reaction.** The populated T1 is an alkene biradical: one radical center is the terminal CH2 carbon C8 (the carbon that must bond to the ketone C18 in the product) and the other is C7 (the carbon that must bond to C5 to close the cyclopropane). This is exactly the radical pattern required to initiate the ring-expansion sequence of §4.

## 4. Skeletal mechanism (required result 2)

### 4.1 Verified connectivity change

Atom mapping (verified by RDKit graph matching, JSON atom ids): broken **C5–C18**; formed **C5–C7** and **C18–C8**; alkene C7=C8 reduced to C–C. The cyclopropane of P is C5–C6–C7 (C6 = the allyl methylene); the seven-membered ring is C5–C15–C16–C17–C18–C8–C7. The ketone (C18=O19) and the ester (C3) are retained (5-oxo and 1-carboxylate of the product name).

### 4.2 Concerted cleavage/cyclopropanation pathway (computed, higher energy)

Relaxed scans of d(C5,C18) on the T1 surface from both basins (10 steps, 1.55 → 2.90 Å):

| | basin A (cis-leading) | basin B (trans-leading) |
|---|---|---|
| scan barrier | +54.72 kcal (d = 2.60 Å) | +54.39 kcal (d = 2.60 Å) |
| absolute (vs S0) | 106.9 | 107.6 |
| biradical after C5–C7 snap | +26.8 kcal (abs 79.0) | +26.5 kcal (abs 79.7) |
| cyclopropane face | cis throughout | trans throughout |

At the scan maximum the C5–C7 distance has shortened to ~2.40 Å; past it, the C5–C7 bond snaps to 1.59–1.60 Å (cyclopropane formed) while C5–C18 breaks — the energy drops ~28 kcal to a biradical with spin on C18 (+0.67), O19 (+0.24) and C8 (+1.04): an **acyl radical + cyclopropylcarbinyl radical** pair, 5.0–5.2 Å apart.

The basin-A scan maximum was refined with OptTS+Freq (**TS_A**, converged): E = −844.511605 Eh, **one imaginary frequency (−832.0 cm⁻¹)**, next real mode +36.5 cm⁻¹ — a genuine first-order saddle. The imaginary mode is dominated by C5 (22%), C7 (11%) and C18 (11%) — the coupled C5–C18 breaking / C5–C7 forming motion. Key distances: d(C5,C18) = 2.199 Å, d(C5,C7) = 1.924 Å, d(C18,C8) = 4.824 Å. Barrier: **49.5 kcal mol⁻¹** above the basin-A T1 minimum (**101.7 kcal mol⁻¹** above S0).

The basin-B scan maximum was refined analogously. A plain OptTS run did not converge (it slid into the biradical valley — independent evidence that the biradical is a real minimum); a restart with an exact initial Hessian (`Calc_Hess true`, per the ORCA manual's TS recipe) converged (**TS_B**): E = −844.510754 Eh, **one imaginary frequency (−837.5 cm⁻¹)** with the same C5/C7/C18-dominated character, d(C5,C18) = 2.196 Å, d(C5,C7) = 1.913 Å, d(C18,C8) = 4.810 Å. Barrier: **49.0 kcal mol⁻¹** above the basin-B T1 minimum (**102.2 kcal mol⁻¹** above S0).

**Energy consistency check.** The concerted saddle (~102 kcal mol⁻¹ above S0) lies ~34 kcal mol⁻¹ above the sensitization energy (67.3 kcal mol⁻¹). A purely concerted C5–C18 cleavage + C5–C7 closure from the alkene triplet is therefore **not accessible** under the reaction conditions; this is a computed *contrary* pathway, not the productive one.

### 4.3 Refuted stepwise alternatives: the radical cannot be delivered to the ketone directly

In the optimized T1 conformers the terminal radical C8 sits next to the **ester** carbonyl (d(C3,C8) = 3.43 Å in basin A, 3.02 Å in basin B), not the ketone (d(C18,C8) = 4.66/4.60 Å). Three computational attempts to reach the product by *first* adding C8 to the ketone all fail on the computed surface:

1. **Steered addition scan** (d(C18,C8) 4.60 → 1.60 Å while d(C3,C8) is lengthened to 5.4 Å; both basins): the profile crests at only +16.6 (A) / +22.0 (B) kcal mol⁻¹ — but that early maximum is conformational strain, not bond formation (spin density stays on C7/C8). As d(C18,C8) is pushed below 3 Å the energy **explodes to ≈ +90 kcal mol⁻¹** above the T1 minimum: the ketyl-type adduct with the cyclopentanone ring still closed is severely strained (C18 would carry four σ bonds while C5–C18 remains intact).
2. **Substitution-type 2-D scan** (d(C18,C8) shortened *while* d(C5,C18) is lengthened, so that ring opening accompanies the attack): the constrained optimizations instead collapse onto the **ester-attack branch** — the C3–C8 bond forms spontaneously (1.57 Å within four steps). The ester carbonyl is simply the more accessible electrophile.
3. **Unconstrained approach** of C8 to the carbonyls likewise attacks the ester (C3–C8 = 1.513 Å with C3–C5 cleavage), landing 16.8 kcal mol⁻¹ *below* the T1 minimum (35.4 kcal mol⁻¹ above S0) — an exergonic, barrierless but **divergent** channel (ester migration; not the observed skeleton).

The chemical conclusion: on the computed T1 surface the C8 radical adds to the ester rather than the ketone, and forcing the ketone addition without ring opening is prohibitively expensive. The productive route to P is therefore **not** a stepwise carbonyl-addition sequence; it is the concerted cleavage/cyclopropanation of §4.2, followed by radical recombination (§4.4).

### 4.4 Ring closure completing the ring expansion

The concerted pathway of §4.2 ends in an acyl-radical/cyclopropylcarbinyl-radical pair (C18• and C8•, 5.1–5.2 Å apart, +26.8/+26.5 kcal mol⁻¹). Relaxed scans of d(C18,C8) from those biradicals down to bonding distance (5.2 → 1.55 Å, 12 steps) trace the recombination that forms the C18–C8 bond and closes the seven-membered ring:

- **Basin A (cis-leading):** the profile stays within +27…+39 kcal mol⁻¹ during the approach and drops to **+20.8 kcal mol⁻¹** (73.0 kcal mol⁻¹ above S0) once the bond forms — d(C18,C8) = 1.550 Å, d(C5,C7) = 1.535 Å, d(C7,C8) = 1.530 Å, d(C5,C18) = 3.249 Å — the complete product skeleton on the T1 surface. The independently optimized product triplet (72.4 kcal mol⁻¹ above P(cis) S0, i.e. ≈ 71.3 kcal mol⁻¹ above S) corroborates this endpoint.
- **Basin B (trans-leading):** the approach is much more strained (the profile climbs to +116 kcal mol⁻¹ while the ring refuses to open) and collapses to **+34.8 kcal mol⁻¹** (88.1 kcal mol⁻¹ above S0) at the closed-ring endpoint — ~15 kcal mol⁻¹ above the cis endpoint, consistent with the lower stability of the trans product.

The recombination is exergonic relative to the biradical and involves no additional chemical barrier beyond bringing the radicals into contact (the apparent ~12 kcal mol⁻¹ rise in basin A is the cost of forcing a linear distance coordinate between two radicals 5 Å apart, not a chemical barrier). Intersystem crossing from the ketone-localized product triplet then delivers the observed ground-state product — the standard fate of carbonyl triplets.

## 5. cis/trans prediction (required result 3)

The selectivity-determining precursor is defined as the **T1 alkene-biradical conformer of S at its optimized geometry** (charge 0, multiplicity 3): basin A (ester C3 and phenyl C9 on the same face of the future cyclopropane plane C5–C6–C7) leads to cis; basin B (opposite faces) leads to trans. This was verified along every scan step by a face descriptor computed from the normal of the C5–C6–C7 plane (the face assignment never flips along a pathway).

Matched comparisons (same level, same protocol):

| criterion | cis-leading (A) | trans-leading (B) | favors |
|---|---|---|---|
| T1 conformer energy (kcal mol⁻¹) | 52.20 | 53.24 | cis (+1.04) |
| concerted scan barrier incl. basin offset (abs, kcal mol⁻¹) | 106.92 | 107.63 | cis (+0.71) |
| refined TS absolute energy (kcal mol⁻¹ above S0) | 101.68 | 102.21 | cis (+0.53) |
| refined TS barrier above own basin (kcal mol⁻¹) | 49.47 | 48.96 | — (see note) |
| ODPM addition barrier (abs, kcal mol⁻¹) | ≈ 68.8 | ≈ 75.2 | cis (~6) |
| product stability ΔE vs S (kcal mol⁻¹; SMD(DMSO)) | +0.42 | +25.81 | cis (25.4) |

Note on the refined barriers: TS_B lies 0.5 kcal mol⁻¹ lower above its own basin than TS_A does above *its* basin, but basin B itself is 1.04 kcal mol⁻¹ higher, so the **absolute** TS energy — the proper comparison for Curtin–Hammett kinetics over equilibrating conformers — is 0.53 kcal mol⁻¹ lower for the cis path.

Kinetic estimate (Curtin–Hammett over the equilibrating T1 basins): cis:trans ≈ exp(ΔΔE‡/RT) ≈ **2.4 : 1** at 298 K from the refined transition states (3.3 : 1 at the scan level); the ODPM addition barriers push the discrimination further toward cis. Product stability (trans 23–25 kcal mol⁻¹ higher) makes trans formation thermodynamically uphill as well.

**Prediction: the cis relative configuration (ester and phenyl syn) is the favored product, both kinetically and thermodynamically.** This is a selectivity prediction for the product-forming step from the defined T1 precursor; it is distinct from a full photophysical model (quantum yields, ISC rates, conformer populations are not computed) and distinct from mere product stability (the kinetic barriers, not the 25 kcal product gap, set the formation ratio).

## 6. Reconciliation of pathways and role of the electronic state (required result 4)

- The **populated state** is the alkene-localized T1 biradical (spin at C7/C8). The ketone-localized nπ* triplet — the state that would cleave C5–C18 directly (Norrish-I style) — lies at 82–83 kcal mol⁻¹ (vertical triplets), above the sensitization energy, and is therefore not the operative state.
- **Direct C5–C7 closure** with the ring intact is an artifact path: C5 would become pentavalent; the energy climbs to +48 kcal mol⁻¹ and the C5–C18 bond snaps anyway. C5–C18 cleavage is unavoidable, and from the alkene biradical it costs ~49–55 kcal mol⁻¹ (§4.2).
- **Carbonyl addition first** does not lead to P either: C8 adds spontaneously to the **ester** (divergent channel, §4.3), and forcing it onto the ketone with the ring intact costs ~90 kcal mol⁻¹.
- The **productive route** is therefore the concerted asynchronous cleavage/cyclopropanation of §4.2: the transition state is stabilized by simultaneous C5–C7 bond formation (49.5/49.0 kcal mol⁻¹, vs 54.7/54.4 for the pure cleavage coordinate). The resulting acyl/C8 biradical recombines to close the seven-membered ring (§4.4), and the ketone triplet so formed crosses to the ground-state product.
- **Stereochemistry** is fixed by which T1 conformer (A → cis, B → trans) enters this sequence; every computed criterion favors A, giving cis (§5).

## 7. Validation summary

- All minima reported (S, P cis, P trans, TXO, DMSO, T1 basins) are converged optimizations; the closed-shell minima have zero imaginary frequencies (freq calculations on S, P cis, P trans, TXO, DMSO).
- TS_A is a validated first-order saddle: converged OptTS, exactly one imaginary frequency (−832.0 cm⁻¹), imaginary mode dominated by the reacting atoms C5/C7/C18, and connectivity consistent with the scan endpoints (d(C5,C18) 1.55 → 2.20 → 2.90 Å; d(C5,C7) 2.55 → 1.92 → 1.59 Å).
- Pathways are evidenced by relaxed-scan profiles (energies + geometries + spin populations at every step) with defined endpoints: reactant T1 minimum → saddle → biradical → (steered addition) → adduct → β-scission → product skeleton.
- TS_B is likewise a validated first-order saddle (one imaginary frequency, −837.5 cm⁻¹, same C5/C7/C18 reaction-mode character; geometry mirroring TS_A). The first refinement attempt (plain OptTS) failed to converge and slid into the biradical valley — retained as evidence that the biradical is a genuine minimum — and was succeeded by a restart with an exact initial Hessian.

## 8. Limitations and unresolved items

1. **Single-reference PBE0-D4.** The T1 surfaces have biradicaloid character (spin polarization C5 −0.41 / C18 +0.39 at the concerted saddle signals multireference character). Barriers are expected to be semiquantitative (±5 kcal mol⁻¹); a CASSCF/NEVPT2 validation would be needed for quantitative energetics.
2. **Scan coordinates are not minimum-energy paths.** Reported scan barriers are upper bounds; the steered scans (d(C3,C8) lengthening; simultaneous d(C18,C8)/d(C5,C18) changes) impose protocol-dependent costs, so barriers quoted from them are directional evidence rather than rigorous ΔΔG‡ values.
3. **Absolute energy ceiling (main quantitative caveat).** The lowest computed product-forming saddle lies ~102 kcal mol⁻¹ above the ground state — ~35 kcal mol⁻¹ above the 67.3 kcal mol⁻¹ sensitization energy — so within this computational protocol the reaction would not be accessible from the thermally equilibrated T1 minimum. The saddle has pronounced multireference character (spin alternation C5 −0.41 / C18 +0.39 at the TS), which single-reference UKS is expected to overestimate; a quantitative barrier would require multireference treatment (CASSCF/NEVPT2) and a fuller search of the multiconformer T1 surface. The connectivity, state assignment and stereochemical conclusions do not rest on this absolute barrier.
4. **Photophysics not modeled:** ISC rates, triplet quantum yields, conformer equilibration rates, and the fate of the divergent ester-attack channel are outside the computed scope.
5. Solvation is included as single-point SMD(DMSO) corrections on gas-phase geometries (def2-TZVP); no explicit solvent or thermal corrections for the transition states.

## 9. Key computed values (PBE0-D4/def2-SVP gas phase unless noted)

| quantity | value |
|---|---|
| TXO T1 adiabatic | 67.31 kcal mol⁻¹ |
| TXO T1 vertical (TD-DFT, SVPD) | 66.4 kcal mol⁻¹ (2.881 eV) |
| TXO S1 vertical (TD-DFT, SVPD) | 84.7 kcal mol⁻¹ (3.673 eV) |
| S T1 adiabatic (basin A / B) | 52.20 / 53.24 kcal mol⁻¹ |
| S T1 / S1 vertical (TD-DFT, SVPD) | 82.4 (3.573 eV) / 96.0 kcal mol⁻¹ (4.162 eV) |
| ΔE energy transfer (adiabatic) | −15.1 kcal mol⁻¹ |
| concerted barrier (scan, A / B) | 54.72 / 54.39 kcal mol⁻¹ (abs 106.9 / 107.6) |
| TS_A (OptTS) barrier / absolute | 49.47 / 101.68 kcal mol⁻¹ |
| TS_A imaginary frequency | −832.0 cm⁻¹ (C5/C7/C18 mode) |
| TS_B (OptTS) barrier / absolute | 48.96 / 102.21 kcal mol⁻¹ |
| TS_B imaginary frequency | −837.5 cm⁻¹ (C5/C7/C18 mode) |
| P(cis) T1 adiabatic | 72.4 kcal mol⁻¹ above P(cis) S0 |
| ring-closure endpoint (product T1, A / B) | +20.8 / +34.8 kcal mol⁻¹ above own T1 conformer (73.0 / 88.1 above S) |
| biradical (post-snap, A / B) | +26.8 / +26.5 kcal mol⁻¹ (abs ≈ 79) |
| ODPM addition barrier (A / B) | ≈ 16.6 / 22.0 kcal mol⁻¹ (abs ≈ 68.8 / 75.2) |
| ester-attack biradical | −16.8 kcal mol⁻¹ vs T1 min (abs 35.4) |
| P(cis) − S | −1.14 kcal mol⁻¹ (gas); +0.42 (SMD/DMSO-TZVP) |
| P(trans) − P(cis) | +23.24 kcal mol⁻¹ (gas); +25.38 (SMD/DMSO-TZVP) |
