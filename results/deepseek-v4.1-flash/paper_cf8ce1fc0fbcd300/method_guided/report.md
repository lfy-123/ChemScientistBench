# How P1, P2 and P3 form from the siloxy cyclopropene S: methanol attack on the cyclopropenium ion

**Case:** `case_03` · **System:** S (C18H18F2OSi) + MeOH (3.0 equiv) + TMSCl (5 mol %), CH2Cl2, acidic, room temperature
**Level of theory:** r2SCAN-3c (ORCA 6.1.1) with SMD(CH2Cl2); Gibbs energies at 298.15 K and 1 mol L⁻¹ from GoodVibes 4.3.0 (Grimme quasi-harmonic entropy, 100 cm⁻¹ cutoff, RRHO enthalpy, no symmetry correction)
**Primary result file:** `report/results.json` · **Scope:** the methanol-functionalization stage only, after S has been activated

> **What changed in this version.** The earlier draft reported apparent barriers of 57.7 / 19.0 / 18.7 kJ mol⁻¹ (P1/P2/P3). Those numbers were taken at 1.60 Å, the shortest distance sampled at the time, and the coordinate was still rising there — they are **lower bounds, not maxima**. Extending the same coordinate to 1.45 and 1.35 Å (and building a charge-balanced two-methanol model with Gibbs energies at four distances) gives the results below. The P1 ≫ {P2, P3} conclusion survives and strengthens; the P2-versus-P3 ordering does **not** survive as a single answer.

---

## 1. Answer in brief

**All three products are the same reaction.** Acid-promoted loss of the silyl ether converts S into the cyclopropenium ion **Cat⁺** (C11H7F2⁺); methanol then bonds its oxygen to one of the three ring carbons, and the constitution of the product is fixed by *which* carbon is attacked:

| product | OCH3 goes to the ring carbon bearing | S atom_id | local connectivity |
|---|---|---|---|
| **P1** | phenyl | 9 | C(Ph)–OCH3; ring C=C between C(CF2H) and CH |
| **P2** | CF2H | 5 | C(CF2H)–OCH3; ring C=C conjugated to the phenyl |
| **P3** | H | 16 | CH–OCH3; ring C=C conjugated to the phenyl |

**Activation (two inventories, both reported).**

| inventory | model of the step | P1 | P2 | P3 |
|---|---|---|---|---|
| **A** — 25 atoms, +1 | Cat⁺ + 1 MeOH, proton retained on the methanol oxygen, C–O = 1.45 Å, Gibbs relative to each channel's own relaxed encounter complex | **+67.25** | **+38.10** | **+30.29** |
| **A′** — 25 atoms, +1 | same coordinate at 1.35 Å, electronic energy only | +88.1 | +54.5 | +46.6 |
| **B** — 31 atoms, +1 | Cat⁺ + 2 MeOH → P_j + MeOH₂⁺, Gibbs at C–O = 1.45 Å relative to separated Cat⁺ + 2 MeOH | **+51.9** | **+9.1** | **+26.7** |
| **B′** — 31 atoms, +1 | same, electronic energy only | −40.6 | −83.1 | −75.8 |

All values kJ mol⁻¹. Requested differences, with the subtraction written out:

```
Inventory A (Gibbs at 1.45 A, each channel vs its own encounter complex)
  dG‡(P2/P3) = dG‡(P2) - dG‡(P3) = 38.10 - 30.29 = +7.81   (P2 higher)
  dG‡(P2/P1) = dG‡(P2) - dG‡(P1) = 38.10 - 67.25 = -29.15  (P2 lower)
  dG‡(P3/P1) = dG‡(P3) - dG‡(P1) = 30.29 - 67.25 = -36.96  (P3 lower)

Inventory B (Gibbs at 1.45 A, common reference = separated Cat+ + 2 MeOH)
  dG(P2/P1) = 9.05  - 51.89 = -42.84
  dG(P3/P1) = 26.72 - 51.89 = -25.17
  dG(P2/P3) = 9.05  - 26.72 = -17.67
```

Note on inventory A: the three encounter complexes are not exactly equal in energy (they differ by up to 1.1 kJ mol⁻¹), so the difference of encounter-referenced barriers (P3−P1 = −36.96) differs slightly from the direct Gibbs difference of the two constrained points (G_1.45(P3) − G_1.45(P1) = −35.82). Both are quoted with their definitions; the barrier differences are the ones used above.

**Ordering.** Both inventories agree that **P1 is the most demanding channel** (−29 to −43 kJ mol⁻¹ relative to P2, −25 to −37 relative to P3) and that the effect is present at every sampled C–O distance from 2.60 to 1.35 Å. **P2 versus P3 is not resolved:** the proton-retained 25-atom coordinate puts P2 *above* P3 by 7.8 kJ mol⁻¹, while the charge-balanced 31-atom coordinate puts P2 *below* P3 by 17.7 kJ mol⁻¹ (1.45 Å) or 9.8 kJ mol⁻¹ (1.60 Å).

**Product stability (inventory C, neutral molecules, independent of any charged state).** Unambiguous ordering **P2 < P3 < P1**:

```
dG(P2/P3) = G(P2) - G(P3) = -8.11 kJ/mol   (P2 more stable)
dG(P1/P2) = G(P1) - G(P2) = +33.03 kJ/mol
dG(P1/P3) = G(P1) - G(P3) = +24.92 kJ/mol
```

**Do formation preference and stability agree?** Yes for the dominant contrast: P1 is the highest channel *and* the least stable product. Between P2 and P3 the two criteria agree with the balanced 31-atom channel (P2 lower and more stable) and disagree with the proton-retained 25-atom channel. The computed energies support net redistribution toward **P2, with P3 competitive and P1 strongly disfavoured**. That is a thermodynamic direction: no exchange rates, time courses, equilibrium constants or product ratios were computed.

---

## 2. What was computed, and why in this form

### 2.1 Electronic structure and thermochemistry

* ORCA 6.1.1, composite meta-GGA **r2SCAN-3c** (def2-mTZVPP-quality basis, D4 dispersion), **CPCM/SMD with `SMDsolvent "dichloromethane"`**; `TightOpt`/`VeryTightOpt`, analytic Hessian with `Freq`.
* Gibbs energies: **GoodVibes 4.3.0**, `--qs grimme --fs 100`, RRHO enthalpy, `--conc 1.0` (1 mol L⁻¹), no symmetry correction, 298.15 K.
* Every state declares charge and multiplicity: neutral substrate/products 0/1; every cyclopropenium, methanolium and oxonium-type state +1/1.
* Constrained points use `%geom Constraints { B i 20 d C }` (zero-based; the methanol oxygen is atom 20 in the 31-atom clusters) with all other coordinates relaxed. They are **constrained points, not stationary points**, and are labelled as such everywhere.

### 2.2 The two proton inventories, and why both are needed

The C–O bond-forming step consumes a proton that must go somewhere:

```
(1)  Cat+ + MeOH          ->  [Cat-O(H)CH3]+                  inventory A (25 atoms)
(2)  Cat+ + 2 MeOH        ->  [Cat-O(H)CH3]+ + MeOH           inventory A + spectator
(3)  Cat+ + 2 MeOH        ->  P_j + CH3OH2+                   inventory B (31 atoms)
```

Inventory A can only describe the *proton-retained* coordinate: with no acceptor present the proton stays on the methoxy oxygen, and this model can never reach a neutral product. Inventory B is charge- and composition-matched on both sides and is the realistic elementary step at 3.0 equivalents of methanol. The two are **never subtracted from one another**; each is used only for differences within itself.

The acid activation of S is not computed. It enters only through the balanced accounting equation

```
(4)  S + MeOH2+ -> Cat+ + PhMe2SiOH + MeOH        dG° = -70.8 kJ/mol
```

which is bookkeeping, is never added to a barrier, and is not evidence about the real acid speciation.

### 2.3 What "activation requirement" means here

No first-order saddle point was located. Two independent, explicitly defined surrogates are reported:

* **A-inventory apparent barrier** `dG‡(j) = G_qh(25-atom C–O = 1.45 Å point of j) − G_qh(relaxed encounter complex of j)`. Same 25-atom composition and charge on both sides.
* **B-inventory coordinate profile** `dG(j, r) = G_qh(31-atom point of j at C–O = r) − G_qh(separated Cat⁺ + 2 MeOH)`. The absolute value of this quantity contains a large association-entropy term of about +85 to +103 kJ mol⁻¹ (the difference between the ΔG and ΔE tables of §3.3 at the same point) that is nearly the same for all three channels; therefore only **differences at the same distance**, `dG(i,r) − dG(j,r)`, are interpreted. The B-inventory "barrier" quoted for a channel is its rise from its own loosest sampled point (2.60 Å) to its own highest sampled point.

A third check removes the distance ambiguity entirely: the electronic energies at a **common distance** are compared directly (§5.2).

### 2.4 Why the earlier numbers were too small

The earlier profiles stopped at 1.60 Å because that was the last point that converged in the first batch. The 1.45 Å and 1.35 Å points show the coordinate still climbing steeply (P1 +45.9 → +58.6 → +88.1 kJ mol⁻¹ electronic at 1.60/1.45/1.35 Å), so the 1.60 Å value was a lower bound on a wall, not a maximum. This is exactly the failure mode that a constrained scan invites, and it is why the balanced model was subsequently given Hessians at four distances rather than one.

---

## 3. Formation of each product

### 3.1 The electrophile

Cat⁺ is a three-membered ring (ring bond lengths 1.378/1.380/1.343 Å) whose carbons carry CF₂H (index 3), phenyl (4) and H (11). A nucleophile must attack one of these three carbons, and that single choice fixes the product. The three relaxed 1:1 encounter complexes (Cat⁺ + MeOH, 25 atoms) are genuine minima with no C–O bond:

| channel | C···O in the encounter complex | O–H | closest contact |
|---|---|---|---|
| P1 | 3.081 Å | 0.969 Å | crowded against the phenyl |
| P2 | 2.453 Å | 0.969 Å | **O–H···F = 2.71 Å** |
| P3 | 2.488 Å | 0.968 Å | none below 3.1 Å |

The choice of approach face does not change this: unconstrained relaxation from the opposite ("down") face returns all three to non-bonded contacts (3.04, 2.56, 2.50 Å) at +5.6, +0.5 and −2.8 kJ mol⁻¹ relative to the up-face encounter complexes (`ev_otherface_P1/P2/P3`). The P1 penalty is not a starting-geometry artefact.

### 3.2 Inventory A: the proton-retained C–O coordinate

Electronic energies relative to each channel's own encounter complex (kJ mol⁻¹):

| C–O / Å | P1 | P2 | P3 |
|---|---|---|---|
| 3.20 | +3.1 | +6.4 | −2.8 |
| 2.40 | +14.2 | +0.1 | +0.2 |
| 1.90 | +35.2 | +5.4 | +6.6 |
| 1.70 | +40.2 | +6.9 | +6.7 |
| 1.60 | +45.9 | +9.2 | +5.6 |
| **1.45** | **+58.6** | **+23.3** | **+16.8** |
| **1.35** | **+88.1** | **+54.5** | **+46.6** |

Gibbs energies at 1.45 Å (Hessian computed at each constrained geometry): **+67.25 (P1), +38.10 (P2), +30.29 (P3) kJ mol⁻¹**. The P1 and P3 Hessians have no imaginary mode; the P2 one has a single −19 cm⁻¹ mode (methyl torsion), so none of the three is a characterised saddle.

Shape: P1 rises monotonically and steeply from 2.40 Å inwards; P2 is nearly flat to 1.60 Å and then climbs; P3 has a shallow basin near 1.60 Å and then climbs. At 1.35 Å the ordering is P3 < P2 ≪ P1 with a resolved P2–P3 gap of 7.9 kJ mol⁻¹.

**What this inventory does and does not say.** It says that closing a C–O bond while the proton remains on the methoxy oxygen is expensive and strongly disfavoured at the phenyl-bearing carbon. It does **not** describe product formation, because the proton has nowhere to go. Releasing the P1 constraint from the 1.45 Å point makes the structure run back to a hydrogen-bonded contact at 3.08 Å (`ev_release_P1` on the 25-atom surface).

### 3.3 Inventory B: the charge-balanced 31-atom step

Cat⁺ + 2 CH₃OH, where the second methanol is placed on the O–H axis and can accept the proton. Gibbs energies relative to separated Cat⁺ + 2 MeOH (kJ mol⁻¹):

| C–O / Å | P1 | P2 | P3 |
|---|---|---|---|
| 2.60 | +40.95 | +32.93 | +33.10 |
| 1.90 | **+62.00** | +27.45 | +34.93 |
| 1.60 | +55.44 | +12.18 | +22.01 |
| 1.45 | +51.89 | **+9.05** | +26.72 |

Electronic energies over the same grid (kJ mol⁻¹): P1 −45.5 → −36.8 → −43.1 → −40.6; P2 −57.4 → −66.3 → −81.8 → −83.1; P3 −51.8 → −57.8 → −74.2 → −75.8.

Three features matter:

1. **P1 has a genuine maximum** at 1.90 Å, 21.0 kJ mol⁻¹ above its own 2.60 Å point (electronic: +8.7). That maximum is the closest thing to a transition state obtained in this work: the 1.90 Å Hessians of all three channels carry large imaginary modes (−158, −140, −178 cm⁻¹), consistent with a maximum along the constrained coordinate, but no IRC or mode projection was done.
2. **P2 decreases monotonically** to the shortest distance; every point lies below the corresponding P3 point and far below P1.
3. **P3 passes through a shallow maximum** at 1.90 Å (+1.8 kJ mol⁻¹ above its 2.60 Å point), dips to 1.60 Å and then rises slightly again at 1.45 Å.

Unconstrained relaxation confirms that the C–O bond really forms in this inventory (`ev_balanced_endpoints`, constitutions from a bond-graph analysis with Cordero radii + 0.45 Å):

| start | final C–O | constitution |
|---|---|---|
| P1-face 3.6 Å | C3–O 1.507 Å | **P2** |
| P2-face 3.6 Å | C3–O 1.513 Å | **P2** |
| P3-face 3.6 Å | C11–O 1.513 Å | **P3** |
| P1 1.90 Å released | C3–O 1.503 Å | **P2** |
| P2 1.90 Å released | C3–O 1.518 Å | **P2** |
| P1 1.45 Å released | C4–O 1.545 Å | **P1** |
| P2 1.45 Å released (Opt+Freq) | C3–O 1.506 Å | **P2**, 0 imaginary modes |

In all of these the extra proton is not on a carbon: it is shared between the two methanols (O1–H 1.09–1.13 Å, O2–H 1.29–1.37 Å). So in the balanced inventory the "oxonium" is a **bridging-proton cluster**, not the O-protonated cation of inventory A. The P1 constitution is only reachable when the constraint is released from a point that already has the C4–O bond nearly formed.

### 3.4 Why the 25-atom oxonium is not a bound species

Six independent relaxations were aimed at the O-protonated oxonium: three from the cation side (constrain and relax with the proton on O1/O2/O3) and three by protonating the isolated product on its methoxy oxygen and relaxing without any constraint. Six distinct structures, six distinct energies. **Five lose the C–O contact** and end as protonated methanol hydrogen-bonded to the intact cyclopropenium ion (nearest O···ring-C 2.48–2.76 Å); only the direct P3 oxonium keeps a C–O bond (1.629 Å, no imaginary mode). **No proton transfer to a ring carbon was observed in any structure** (`ev_oxonium_fate`). This is a real result about the 25-atom model: without a proton acceptor, the oxonium is not a minimum.

### 3.5 Deprotonation

Removing the extra proton from the balanced cluster to give the neutral product plus CH₃OH₂⁺ costs 36.6 (P1), 46.4 (P2) and 36.8 (P3) kJ mol⁻¹ from the three 1.45 Å points, and 39.2–45.4 kJ mol⁻¹ from the four relaxed species. The spread is about 10 kJ mol⁻¹ — smaller than the P1 penalty, so deprotonation does not reverse the ordering, but large enough that it cannot be treated as a channel-independent constant.

---

## 4. Neutral-product stability (inventory C)

Each product was optimised and frequency-checked as an isolated closed-shell molecule (C₁₁H₁₀F₂O, charge 0, no imaginary modes, OCH₃ on a ring carbon):

| product | G_qh / Hartree | G_RRHO / Hartree |
|---|---|---|
| **P2** | **−699.77064773** | −699.77279052 |
| P3 | −699.76755772 | −699.77039537 |
| P1 | −699.75806607 | −699.76048543 |

Ordering **P2 < P3 < P1**. Differences (quasi-harmonic; RRHO in brackets):

```
dG(P2/P3) = G(P2) - G(P3) = -8.11 kJ/mol   [-6.29]
dG(P1/P2) = G(P1) - G(P2) = +33.03 kJ/mol  [+32.31]
dG(P1/P3) = G(P1) - G(P3) = +24.92 kJ/mol  [+26.02]
```

Consistency: ΔG(P1/P3) − [ΔG(P1/P2) + ΔG(P2/P3)] = 0.00.

A second MMFF94 conformer of each product changes these by at most 1.3 kJ mol⁻¹, so the ordering is conformer-robust.

**Structural origin.** In P2 and P3 the ring C=C (1.308 and 1.310 Å) is conjugated with the phenyl group; in P1 the C=C (1.297 Å) lies between the CF₂H and CH carbons and the phenyl sits on the saturated quaternary carbon that also carries the methoxy group. P1 also places methoxy and phenyl on the same carbon. This is a qualitative structural reading of the audited geometries, not an energy decomposition.

---

## 5. Comparison of the three channels

### 5.1 Summary

| quantity | P1 | P2 | P3 | definition |
|---|---|---|---|---|
| A: ΔG at 1.45 Å | **+67.25** | +38.10 | +30.29 | vs own 25-atom encounter complex |
| A: ΔE at 1.35 Å | +88.14 | +54.47 | +46.61 | electronic only |
| B: ΔG at 1.45 Å | +51.89 | **+9.05** | +26.72 | vs separated Cat⁺ + 2 MeOH |
| B: ΔE at 1.45 Å | −40.63 | −83.12 | −75.81 | electronic only |
| B: rise from own 2.60 Å | **+21.05** | 0.00 | +1.83 | own coordinate |
| C: G(product) / Hartree | −699.75807 | −699.77065 | −699.76756 | neutral molecule |
| C: ΔG vs P2 | +33.03 | 0 | +8.11 | neutral molecule |

Requested differences (order given explicitly in §1):

```
dG‡(P2/P3) = +7.81 (A, 1.45 A)   or   -17.67 (B, 1.45 A)
dG‡(P2/P1) = -29.15 (A)          or   -42.84 (B)
dG‡(P3/P1) = -36.96 (A)          or   -25.17 (B)
dG(P2/P3)  = -8.11 (C)
dG(P1/P2)  = +33.03 (C)
dG(P1/P3)  = +24.92 (C)
```

### 5.2 Distance-independent check

At every distance where all three channels have a converged point, the B-inventory Gibbs ordering is **P1 highest**:

| C–O / Å | P2−P1 | P3−P1 | P2−P3 |
|---|---|---|---|
| 2.60 | −8.02 | −7.85 | −0.17 |
| 1.90 | −34.55 | −27.07 | −7.48 |
| 1.60 | −43.26 | −33.43 | −9.83 |
| 1.45 | −42.84 | −25.17 | −17.67 |

The electronic version behaves the same way (at 1.45 Å: −42.49, −35.18, −7.31). Two independent starting geometries for the P1 1.90 Å point reproduce its constrained electronic energy to 0.06 kJ mol⁻¹ (−36.73 vs −36.79 kJ mol⁻¹ relative to separated), so the P1 maximum is not a single-start artefact.

### 5.3 Validation status of the claimed points

* **Minima** (products, references, encounter complexes): converged, zero imaginary modes; the two exceptions are S (−11.6 cm⁻¹) and PhMe2SiOH (−7.3 cm⁻¹), whose single low-frequency silyl/phenyl torsion is absorbed by the quasi-harmonic treatment. Both are declared as soft-mode cases, not claimed as strict minima.
* **Constrained points**: P1/P3 at 1.45 Å (25 atoms) have no imaginary mode; P2 at 1.45 Å has −19 cm⁻¹. The 31-atom 1.90 Å points have −140 to −178 cm⁻¹, the 2.60 Å points 0 to −18 cm⁻¹, and the 1.60/1.45 Å points 0 to −24 cm⁻¹. None is claimed as a saddle; the imaginary modes are reported as observations about the constrained surface.
* **Relaxed 31-atom species**: converged, zero imaginary modes except the P3-from-3.6 species (−12.8 cm⁻¹).

### 5.4 Mechanistic reading

1. **Steric and hydrogen-bonding control at the attacked carbon.** In P2 the incoming methanol can point its O–H at a CF₂H fluorine; the O–H···F contact tightens from 2.80 to 2.41 Å as the C–O distance contracts. P1 has no such contact and must sit over the phenyl ring. This is geometric evidence, not an interaction-energy decomposition.
2. **Conjugation in the product.** P2 and P3 keep the ring C=C conjugated to the phenyl; P1 cannot.
3. **A real but modest barrier only for P1.** On the balanced surface P1 alone shows a maximum (1.90 Å); P2 and P3 are downhill or nearly flat. This is consistent with the product ordering, where P1 is also the least stable.
4. **P2 versus P3 has no mechanism-level discriminator in the data.** The 25-atom and 31-atom models disagree, and the disagreement tracks the proton inventory rather than any single geometric feature.

---

## 6. Do formation preference and product stability agree?

**Where they agree.** P1 is the highest channel in both inventories and the least stable product by 25–33 kJ mol⁻¹. P2 is the lowest channel in the balanced inventory and the most stable product. These two statements are robust to the choice of model.

**Where they do not.** For P2 versus P3 the criteria diverge as soon as the proton inventory changes: the neutral products and the balanced 31-atom channel prefer P2 by 8–18 kJ mol⁻¹, while the proton-retained 25-atom channel prefers P3 by 7.8 kJ mol⁻¹. Since the experiment runs with 3.0 equivalents of methanol (a proton acceptor is present in large excess), the balanced inventory is the more defensible description of the reaction step, which makes P2 the more likely of the two — but this is a judgement about model validity, not a computed result.

**Redistribution direction supported by the energies.** On the fully balanced, all-neutral stoichiometry S + MeOH → P_j + PhMe₂SiOH, the reaction Gibbs energies are −15.3 (P2), −7.2 (P3) and +17.7 (P1) kJ mol⁻¹. These differences are identical to the neutral-product differences of §4 because the co-product PhMe₂SiOH cancels; the absolute values inherit the reservoir accounting and should be read as a direction, not a yield. The computed thermodynamics therefore support net conversion toward **P2, with P3 competitive and P1 disfavoured**.

**What is not claimed.** No exchange rates, time courses, equilibrium constants or product ratios were computed. An 8 kJ mol⁻¹ preference corresponds to roughly a factor of 25 at 298 K if it acted alone in a genuine equilibrium; it is not a yield, and the reaction may well be under kinetic control. The activation differences are constrained-coordinate differences from a local charged model, not rate constants.

---

## 7. Scope, simplifications and limitations

1. **Only the methanol-functionalization stage is treated.** Acid activation of S, the fate of the trimethylsilyl group, TMSCl/HCl speciation and the chloride counterion were not computed; S → Cat⁺ is represented only by the balanced accounting equation (4).
2. **No validated transition state.** The activation numbers are constrained-coordinate differences. On the 25-atom surface the constraint had to be released to show that the proton-retained wall is not a bound path; on the 31-atom surface the 1.90 Å points are maxima with large imaginary modes but no IRC or mode projection was done. The absolute barrier from S is therefore unknown.
3. **Two inventories, one unresolved disagreement.** The P2/P3 ordering reverses between them. Nothing computed here decides which description applies.
4. **The 31-atom absolute Gibbs energies are not reaction free energies.** Relative to three separated molecules they are +9 to +62 kJ mol⁻¹ even where the electronic energy is 40–85 kJ mol⁻¹ *below* the separated pair; the difference is a large, channel-independent association-entropy term. Only same-distance differences are used.
5. **Solvation is implicit** (SMD/CPCM, CH₂Cl₂). No explicit solvent, no ion pairing, no acid or chloride speciation; the second methanol is the only explicit proton acceptor.
6. **Conformational coverage is limited.** One conformer family per species and one approach geometry per channel were carried to DFT; a second product conformer changes the energies by ≤1.3 kJ mol⁻¹. The 31-atom profiles are single-path slices, not free-energy surfaces.
7. **Charged and neutral quantities are never mixed.** Inventory A, inventory B and the neutral products (C) each use their own balanced reference; no number in this report subtracts a charged species from a neutral one.

---

## 8. Computational provenance

All numbers come from managed jobs recorded in `outputs/execution_jobs/`. Principal jobs for this version:

| stage | jobs |
|---|---|
| 25-atom 1.45 Å Hessians | `job_af55596ce54d4111a93c95b74cf50d9f` (P1), `job_0e548d4e7eb441cb880f6b4dc89e487a` (P2), `job_f00c17f8905c40e88b35c7881d39e483` (P3) |
| 25-atom 1.35 Å points | `job_cfd58b9e5afe473abca648ea12d5362f`, `job_c100826616f9401382bc1e61046eea14`, `job_0a8a9d0f6c39416d8798509dc923d9cf` |
| other-face relaxations | `job_baef0ccf77b249c28b90af647d0f7ba6`, `job_b2737fda163540c8873000ed821e1a93`, `job_82c33c9e0fda44f59925e5738250c718` |
| 25-atom oxonium fate (6 starts) | `job_86a99dd210ff4adaac78a69ffa17bdca`, `job_d8e2aff94b4e45a09927758c2d3d1951`, `job_6d150cc604cf4fa19e646fd8c753f819`, `job_4c2cd4ca573943299eafdcdd52c99824`, `job_890d20a80dcd4adf83b5eb2b8087eb25`, `job_06d8e08bfa994d8388c1b8f1ca9ff110` |
| 31-atom constrained points + Hessians | dedicated Freq jobs at 2.60, 1.90, 1.60 and 1.45 Å for each channel, listed in `ev_c31_*_freq` of `report/results.json` |
| 31-atom relaxed endpoints | `job_8d0a92a3d68f495fa7924a066f1e5b4d`, `job_8c58388a203146548bd251e8afed209e`, `job_90a30710654e486c817bdbe18a04475f`, `job_3bd1272527bc446ab4a2b7c8a8dff483`, `job_f7505f6c9d1a424fb35bc6f5733eea29`, `job_a97b74d5f9ef4cd5bbfb019ee18e0fd5`, `job_17d7c834c19e4d7b8c93c533761b656c` |
| independent P1 1.90 Å start | `job_eda41fed6c9745a794ecb149b895abb3` |
| GoodVibes | one action job per Hessian; the mapping is in `outputs/analysis_inputs/gv31.json` and `gv_extra.json` |
| analysis | `job_b2b4fb5529a2437db02ba7e2569410e8`, `job_fd6bf8f5231a418fb766e6346f33a71e`, `job_a180a416007848a18fbb024df6bcc993`, `job_2ac619c80650408cbb6685001699f428`, `job_82b5d50b37eb4e17af1029297f6d2977` (final numbers), `job_9a6968dea32f4f4eaec0f952186c4e2f` (results assembly) |

Derived data: `outputs/final_analysis/final_numbers_v2.json`, `final_numbers.json`, `two_meoh_surface.json`, `profile_extension.json`, `oxonium_fate.json`, `energies.json`; geometries in `outputs/report_geoms/`; ORCA inputs and logs under `outputs/execution_jobs/`.

---

## 9. Direct answers

1. **How each product forms.** Acid-promoted loss of PhMe₂SiOH from S gives the cyclopropenium ion Cat⁺; methanol then forms a C–O bond to one ring carbon, and that choice fixes the product: P1 at the phenyl-bearing carbon, P2 at the CF2H-bearing carbon, P3 at the CH carbon. With one methanol and the proton retained (25 atoms, +1), the C–O = 1.45 Å activation requirement is **67.25 (P1), 38.10 (P2) and 30.29 (P3) kJ mol⁻¹** (Gibbs, vs each channel's own encounter complex; 88.1/54.5/46.6 kJ mol⁻¹ electronic at 1.35 Å). With two methanols and charge balance (31 atoms, +1, product + CH₃OH₂⁺), the C–O = 1.45 Å Gibbs energies relative to separated Cat⁺ + 2 MeOH are **51.9 (P1), 9.1 (P2) and 26.7 (P3) kJ mol⁻¹**, and only P1 shows a genuine maximum along the coordinate (1.90 Å, +21.0 kJ mol⁻¹ above its own 2.60 Å point).
2. **Channel comparison.** **ΔG(P2/P3) = +7.81** (25-atom barriers, 1.45 Å; P2 higher) or **−17.67** (31-atom, 1.45 Å; P2 lower); **ΔG(P2/P1) = −29.15** (25-atom) or **−42.84** (31-atom), i.e. P2 is much lower than P1 in both; **ΔG(P3/P1) = −35.82** (25-atom, direct difference of the two constrained points) or **−25.17** (31-atom). Ordering: P1 highest in every case; P2/P3 unresolved and model-dependent.
3. **Neutral-product stability.** G(P2) = −699.77065, G(P3) = −699.76756, G(P1) = −699.75807 Hartree at 298.15 K; ordering **P2 < P3 < P1**; **ΔG(P2/P3) = −8.11, ΔG(P1/P2) = +33.03, ΔG(P1/P3) = +24.92 kJ mol⁻¹**.
4. **Do the two criteria favour the same outcome?** For P1, unambiguously yes: it is the highest channel and the least stable product. For P2 versus P3 they agree under the charge-balanced 31-atom description (P2 lower and more stable) and disagree under the proton-retained 25-atom description (P3 lower, P2 still more stable). The computed energies support net redistribution toward **P2, with P3 competitive and P1 strongly disfavoured** (thermodynamically P2 > P3 ≫ P1). No exchange rates, time courses, equilibrium constants or product ratios were computed, and the reaction may be under kinetic control.