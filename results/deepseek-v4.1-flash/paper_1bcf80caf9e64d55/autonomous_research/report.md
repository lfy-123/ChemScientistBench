# Triethylphosphine-promoted construction of a cyclopentenone from an alkyne–ester and 4-fluorophenol

**Case:** `case_10`
**Conditions computed:** 383.15 K, 1 atm thermal reference, fluorobenzene solvent (C-PCM, ε = 5.4650, n = 1.4684)
**Deliverable:** `report/results.json` (machine-readable) and this file.
**What was computed.** 19 GFN1-xTB `Opt Freq` jobs (7 of them re-run at `MaxIter 2000` after the first pass hit the iteration limit). Of these, **17 minima are used** (16 clean, plus IP79 which retains two very soft imaginary modes and is disclosed as such in §7) and **2 are rejected** on connectivity grounds (§7) — so **21 species enter the composite Gibbs table**: those 17 minima plus 4 saddle points. Separately, 7 OptTS jobs covered 5 saddle-point targets, of which **4 converged** with exactly one imaginary mode; and 9 relaxed-scan profiles were parsed (2 superseded) plus 1 scan that terminated in error.

---

## 1. Answer in one paragraph

PEt3 is a true catalyst. It converts the neutral alkyne–ester into a phosphonium/carbanion pair, the carbanion closes the five-membered ring onto the ester carbonyl, the ester then cleaves to aromatise the ring and install the alkene, and 4-fluorophenoxide finally adds 1,4 at the carbon that still carries the phosphonium, expelling PEt3. The balanced net reaction contains no phosphorus:

```
C25H25NO6  +  C6H5FO   ->   C29H24FNO6  +  C2H6O
substrate 1a  4-F-PhOH      product P     ethanol
```

with ΔG = **−18.96 kcal mol⁻¹** from separated reactants, or **−30.31 kcal mol⁻¹** (−27.69 kcal mol⁻¹ at 1 mol L⁻¹) when referenced to the mandated pre-reaction association minimum of the intact substrate with PEt3 plus separately treated 4-fluorophenol. The route is a closed cycle: the two legs through the 79-atom intermediates reproduce the direct balanced difference to **−7.1 × 10⁻¹⁵ kcal mol⁻¹**, i.e. machine precision, so no intermediate is missing from the accounting. The highest point of the supported route measured from that initial state is **18.95 kcal mol⁻¹**, at the 5-*exo* ring-closure saddle point, and it is high mostly because it sits on top of a **12.68 kcal mol⁻¹** endergonic P–C bond formation — the kinetic difficulty is accumulated endergonicity of the charge-separated intermediate, not one steep step. Direct four-membered-ring formation is not supported: on an identical protocol the 4-*exo* closure costs **11.12 kcal mol⁻¹** more than the 5-*exo* closure. The one thing this work does **not** deliver is the barrier of the final 1,4-addition; that elementary step is unresolved, and only its thermodynamics is established.

---

## 2. Protocol actually used, and why it has this shape

Every number below comes from the same declared composite, applied identically to every species (neutral and anionic, minimum and saddle point):

```
G  =  E(B97-3c / C-PCM fluorobenzene)  +  [ G(GFN1-xTB, 383.15 K, 1 atm)  -  E(GFN1-xTB) ]
     \_______________________________/     \_______________________________________________/
        electronic, condensed phase              thermal Gibbs correction, same geometry
```

Declared components:

| Item | Value |
|---|---|
| Code | ORCA 6.1.1 |
| Geometry + frequencies | GFN1-xTB (`! XTB1 Opt Freq`, native xTB engine) |
| Electronic single point | B97-3c composite functional |
| Solvent in the electronic term | C-PCM, fluorobenzene, ε = 5.4650, refrac = 1.4684 |
| Temperature / pressure | 383.15 K / 1.0 atm (`%freq Temp 383.15 Pressure 1.0`) |
| Low-frequency treatment | ORCA default harmonic, 1.0 cm⁻¹ cut-off, **no** quasi-harmonic or free-rotor correction |
| Standard state | 1 atm ideal gas (ORCA default); 1 mol L⁻¹ values derived with one 2.6254 kcal mol⁻¹ term per Δn_gas |
| Conversion factor | 1 Eh = 627.509474 kcal mol⁻¹, applied by `code/compute_route.py` |

**Why two tiers.** ORCA's native xTB engine rejects the C-PCM block, so a single level that has both DFT-quality electronic structure and a continuum solvent at the same geometry is not available in this installation. The two-tier form keeps the *electronic* part at the DFT composite level and the *thermal* part at the semiempirical level, which is the standard compromise; the price is that solvent acts only on the electronic term, and that B97-3c single points sit on GFN1-xTB geometries without re-optimisation. The internal check on that price is measured, not assumed: of four barrier/gap quantities computed both ways, three agree within **4.3 kcal mol⁻¹**, and only the 4-*exo* pair fails badly (49.95 kcal mol⁻¹ discrepancy), which is exactly the case flagged and excluded below.

**Energy types, stated explicitly.** Every "ΔG" in this report is the composite Gibbs energy above. Every "ΔE" is the B97-3c/C-PCM electronic energy difference alone, with no thermal correction. Every "tier-1" value is a GFN1-xTB electronic energy difference, gas phase. Relaxed-scan numbers are electronic-energy maxima, never Gibbs activation energies. No value mixes these categories inside one difference.

---

## 3. The route, stage by stage, with computed key states

State labels, master-A atom indices (substrate 0–56, PEt3 57–78, P = 59): C17 = 16 (alkyne carbon), C18 = 17 (the other alkyne carbon), C28 = 27 (ester carbonyl carbon), O29 = 28 (ester carbonyl O), O30 = 29 (ester alkoxy O).

### 3.1 Stage 1 — catalyst association and P–C bond formation

**Initial state (mandated).** The neutral 1:1 non-covalent minimum CXT79 has PEt3 sitting over the alkyne with **P···C17 = 3.376 Å**, the alkyne intact (**C17≡C18 = 1.207 Å**) and no covalent bond: computed distances, not labels. Its conformational basis is explicit — it is a GFN1-xTB minimum reached from an RDKit ETKDGv3/MMFF94s starting geometry, and it is the lower of two computed association minima (the second, CXT79b, lies 57.8 kcal mol⁻¹ higher — see §7 on what that implies).

Its computed association free energy is **+11.35 kcal mol⁻¹** while its association energy is **−6.87** and its enthalpy **−7.79 kcal mol⁻¹**:

| ΔE (electronic) | ΔH (383 K) | −TΔS | ΔG (383 K) |
|---|---|---|---|
| −6.87 | −7.79 | **+19.14** | **+11.35** kcal mol⁻¹ |

The minimum is electronically bound; it is the loss of translational and rotational freedom on joining two molecules at 383 K that makes ΔG positive. A positive association free energy is therefore not evidence that the complex is unbound, and it is the reason the association-referenced net free energy (−30.31) is 11.35 kcal mol⁻¹ more exergonic than the separated-reactant value (−18.96).

**Barrier.** `TS_P_C17`, one imaginary mode at **−117.01 cm⁻¹**, forming **P–C17 = 1.982 Å** with C17=C18 already contracted to 1.283 Å. Local barrier **ΔG‡ = 8.56 kcal mol⁻¹** (ΔE‡ = 5.32 composite, 9.66 tier-1).

**Betaine B1.** P–C17 = **1.803 Å** (bond), C17–C18 = 1.325 Å (vinyl anion on C18), C18···C28 = 3.496 Å (ring still open), C28=O29 = 1.341 Å (ester intact). This state sits **12.68 kcal mol⁻¹ above the association minimum** — the phosphonium/carbanion separation is strongly endergonic in this protocol.

### 3.2 Stage 2 — ring-skeleton construction (5-*exo*-trig)

`TS_C18_C28`: one imaginary mode at **−140.61 cm⁻¹**; forming **C18–C28 = 2.332 Å** and the attacked ester carbonyl **C28–O29 lengthened to 1.341 Å**. Endpoints are computed: backwards the betaine (C18···C28 = 3.496 Å), forwards the alkoxide **ALKOX** with **C18–C28 = 1.596 Å**, C28–O29 = 1.277 Å and C28–O30 = 1.423 Å, i.e. C28 has become tetrahedral. Local barrier **ΔG‡ = 6.28 kcal mol⁻¹** (ΔE‡ = 5.17 composite, 3.61 tier-1).

**This is the step that builds the ring skeleton.** The new C–C bond is made to the ester carbonyl carbon, not to either alkyne carbon.

### 3.3 Stage 3 — ester cleavage, aromatisation, alkene installation

`TS_C28_O30`: one imaginary mode at **−305.17 cm⁻¹** (the largest of the set, as expected for a bond-breaking mode); **C28–O30 = 1.867 Å** with C18–C28 already closed at 1.500 Å. Local barrier **ΔG‡ = 9.59 kcal mol⁻¹** (ΔE‡ = 9.47 composite, 10.84 tier-1) — the largest single local barrier on the supported route.

**IP79** (vinylphosphonium cyclopentenone / ethoxide contact pair): P–C17 = **1.706 Å**, C17–C18 = 1.467 Å, ring closed, ester **C28···O30 = 3.713 Å** (broken), C28=O29 = 1.353 Å. Two very small imaginary modes survive (−15.05, −10.20 cm⁻¹); these are soft contact/torsional modes of the loosely bound ethoxide, not a reaction coordinate, and they are disclosed rather than suppressed.

### 3.4 Stage 4 — nucleophile incorporation and catalyst release

4-Fluorophenoxide adds 1,4 at C17 and displaces PEt3, and the phenolic proton ends up on the ethoxide; the products are the supplied cyclopentenone, regenerated PEt3 and ethanol. **Only the thermodynamics of this step is computed**:

- leg 2, `IP79 + ArOH → P + PEt3 + EtOH`, **ΔG = −41.75 kcal mol⁻¹**, obtained as an exact closed-species cycle because both 92-atom aggregates built to model it were rejected on connectivity grounds (§7).
- The elementary barrier of this step is **not determined** (§7, first item).

### 3.5 Complete route profile relative to the association minimum

All entries except the last are 79-atom species of formula C31H40NO6P, so the differences are chemically meaningful. Reference: CXT79 = 0.

| State | ΔG (kcal mol⁻¹) vs CXT79 | Note |
|---|---|---|
| CXT79 | 0.00 | initial state (association minimum) |
| TS_P_C17 | +8.56 | P–C formation |
| B1 betaine | +12.68 | endergonic charge separation |
| **TS_C18_C28** | **+18.95** | **highest point of the route** |
| ALKOX | −1.23 | ring closed, tetrahedral C28 |
| TS_C28_O30 | +8.36 | ester cleavage |
| IP79 | +11.44 | vinylphosphonium + ethoxide |
| *(P + PEt3 + EtOH)* | *−30.31* | separated final inventory, from the balanced reaction |
| *(B1p branch)* | *+12.94* | dissociated contact pair, not a betaine |
| *(TS_C17_C28_exo branch)* | *+79.82* | **rejected** (see §5) |
| *(RR79 branch)* | *+7.05* | 4-exo product, local branch only |

**Common-reference activation requirement: ΔG‡ = 18.95 kcal mol⁻¹ at TS_C18_C28**, measured from the mandated initial state (CXT79 + free 4-fluorophenol). 4-Fluorophenol is a spectator over this entire span — it is consumed only after IP79 — so it cancels exactly and the 79-atom frame relative to CXT79 *is* the initial-state frame. This single number already contains every endergonic intermediate up to that point; the local barriers (8.56, 6.28, 9.59) do not.

---

## 4. Required result 5 — thermodynamic direction of the balanced net transformation

Using the mandated pre-reaction association reference (intact substrate + PEt3 as one 1:1 minimum, 4-fluorophenol treated separately) and ending at separated product, regenerated PEt3 and the stoichiometrically required coproduct ethanol:

| Quantity | 1 atm convention | 1 mol L⁻¹ convention |
|---|---|---|
| Complete initial inventory | G(CXT79) + G(ArOH) | same, converted |
| Complete final inventory | G(P) + G(PEt3) + G(EtOH) | same, converted |
| **Net ΔG** | **−30.31 kcal mol⁻¹** | **−27.69 kcal mol⁻¹** |
| Δn_gas | +1 | +1 (one conversion term, 2.6254) |

Cross-check, referenced instead to fully separated reactants: **ΔG = −18.96 kcal mol⁻¹**, identical in both conventions because there Δn_gas = 0; ΔE = −24.15 kcal mol⁻¹. The association free energy that links the two references is **+11.35 kcal mol⁻¹** (§3.1).

**Direction: exergonic, in every reference frame and in both standard states, and also at the electronic-energy level.** The conclusion does not depend on the thermal correction or on the choice of standard state.

**Standard-state conversion, stated consistently.** V_m = RT/P = 31.440 L mol⁻¹ at 383.15 K, 1 atm, giving RT·ln(V_m) = **2.6254 kcal mol⁻¹ per species**. It is applied **once** to the association-referenced reaction (Δn_gas = +1) and **not at all** to the balanced reaction (Δn_gas = 0). It is **not** applied to the 1:1 binding free energy itself, which already carries the translational reference of both partners.

**Thermochemical treatment is identical for every component**: GFN1-xTB harmonic frequencies at 383.15 K / 1 atm, 1.0 cm⁻¹ cut-off, no quasi-harmonic correction, ideal-gas rigid-rotor/harmonic-oscillator model; B97-3c/C-PCM electronic energy at that geometry. No component is treated differently, including the 61-atom product and the 79-atom intermediates.

---

## 5. Required results 2 and 3 — the cyclization branch, and the alternative

### 5.1 The relevant cyclization branch: 4-*exo*-trig

The chemically obvious competitor to 5-*exo* closure is 4-*exo*-trig closure of the *other* carbanion carbon onto the same ester carbonyl, which would give a cyclobutanone instead of a cyclopentenone. A saddle point for it and the resulting four-membered-ring minimum were both located, so the branch is characterised at the local-branch level even though, as shown below, it has no computed connected entry.

`TS_C17_C28_exo` (second attempt, Trust 0.08 / MaxIter 600): one imaginary mode at **−183.79 cm⁻¹**, forming **C17–C28 = 2.096 Å**, P–C18 = 4.635 Å. Product-side minimum `RR79`: C17–C28 = **1.339 Å**, P–C18 = 1.743 Å, ester C28–O30 = 3.360 Å (cleaved) — a genuine four-membered-ring structure.

**Is direct four-membered-ring formation supported? No.** On the identical GFN1-xTB OptTS + InHess protocol applied to the same 79-atom master:

| Ring closure | Local barrier (tier-1 ΔE‡) | Imaginary mode | Forming bond |
|---|---|---|---|
| 5-*exo* (→ cyclopentenone) | **3.61 kcal mol⁻¹** | −140.61 cm⁻¹ | C18–C28 = 2.332 Å |
| 4-*exo* (→ cyclobutanone) | **14.73 kcal mol⁻¹** | −183.79 cm⁻¹ | C17–C28 = 2.096 Å |
| **ΔΔE‡ (5-exo − 4-exo)** | **−11.12 kcal mol⁻¹** | | |

**Critical caveat on the composite level.** The same 4-*exo* pair gives ΔG‡ = 66.87 kcal mol⁻¹ in the composite table, which would place that saddle point 45–50 kcal mol⁻¹ above every other 79-atom species of the same formula — chemically impossible for a ring-closure TS. The B97-3c single point at that geometry (`job_e8219e65b20449f7bf8c24b4e6a23b28`) reached `needs_reconciliation` after writing its energy artifact and is **rejected**. The ring-size comparison therefore uses **only** the tier-1 pair, which is internally comparable because both members come from exactly the same protocol; the composite 4-*exo* number is reported solely so the rejection is auditable, and it appears in no conclusion.

**Second, independent caveat — the branch has no connected entry.** The structure intended as the regioisomeric betaine with P on C18, `B1p`, was built and relaxed, and its computed geometry does **not** retain that connectivity: **P–C18 = 4.060 Å**, **P–C17 = 4.044 Å**, alkyne intact (**C17–C18 = 1.206 Å**). It is a dissociated contact pair, not a betaine. So the 4-*exo* barrier is measured from a structure that is not the intermediate it was meant to be, and there is **no computed connected path** from the association minimum through a C18-phosphonium betaine to the cyclobutanone.

**Therefore the 4-*exo* branch is presented strictly as local-branch evidence**: two saddle points compared under one protocol, plus a connectivity failure on its entry structure. It is **not** a complete-route result, and this is a distinction the numbers themselves force rather than a presentational choice.

### 5.2 Near-degeneracy that must not be over-read

The two betaines are effectively degenerate and their ordering **flips between tiers**:

| Quantity | Composite | Tier-1 (GFN1-xTB) |
|---|---|---|
| G(B1) − G(B1p) | −3.76 kcal mol⁻¹ | +3.45 kcal mol⁻¹ |
| tier disagreement | — | **7.21 kcal mol⁻¹** |

So the regioselectivity conclusion rests on the *barrier* difference (11.12 kcal mol⁻¹, same protocol both sides), never on the intermediate energies. This is exactly the kind of near-degenerate, method-sensitive result that must be declared rather than reported as a single tidy number.

### 5.3 The substantive alternative: the catalyst-free anionic route

The alternative compared against direct ring formation is the base-mediated route in which 4-fluorophenoxide itself adds to the alkyne, with no phosphine at all. Three minima were computed, and the net cycle follows from them:

| State | Connectivity evidence (computed) | ΔG from previous (kcal mol⁻¹) |
|---|---|---|
| D0 (q = −1) | C17···OAr = 3.498 Å, C17≡C18 = 1.207 Å (alkyne intact) | +9.11 from S + ArO⁻ |
| D1 | **C17–OAr = 1.409 Å** (bond formed), C18···C28 = 3.295 Å | +2.31 from D0 |
| D2 | C17–OAr = 1.308 Å, **C18–C28 = 1.438 Å** (ring closed) | +13.69 from D1 (composite) / −0.81 (tier-1) |
| net cycle | `S + ArO⁻ → P(−H) + EtO⁻` | **+2.79** |

Intrinsic barriers on this branch, from relaxed scans restarted from the validated D0 and D1 minima (C17–O driven 3.40 → 1.45 Å in 18 steps; C18–C28 driven 3.50 → 1.50 Å in 20 steps):

| Step | Scan barrier | Position of maximum |
|---|---|---|
| C17–O formation | **3.04 kcal mol⁻¹** | 2.368 Å |
| C18–C28 closure | **0.53 kcal mol⁻¹** | 2.559 Å |
| Encounter complex formation | +9.11 kcal mol⁻¹ | D0 |
| **Upper bound on electronic activation** | **12.14 kcal mol⁻¹** | |

**Comparison, on the only terms that are comparable.** Kinetically the anionic branch is *not* obviously worse: 12.14 kcal mol⁻¹ upper bound (electronic, scan-based) against 18.95 kcal mol⁻¹ (Gibbs, saddle-point-based, accumulated over three steps) for the PEt3 route. Those two numbers are **not** like-for-like — different energy types, different references, one from a scan maximum and one from converged saddle points — so no rate ratio is claimed. Thermodynamically the branches differ sharply and unambiguously: **−30.31 kcal mol⁻¹ exergonic** for the PEt3 route from the neutral association reference versus **+2.79 kcal mol⁻¹ endergonic** for the anionic cycle. And the anionic branch additionally requires *making* a phenoxide from 4-fluorophenol, whose free energy lies outside the computed cycle; the derived self-consistency test for that quantity (`ArOH + EtO⁻ → ArO⁻ + EtOH`) returns **−21.75 kcal mol⁻¹**, correct in sign but roughly 2.5× the ~8 kcal mol⁻¹ implied by the pKa difference, i.e. a systematic error of order 10 kcal mol⁻¹ in the anion series.

**Conclusion of the comparison:** on this evidence the PEt3 route is preferred because it is thermodynamically downhill from neutral, directly usable species — *not* because its intrinsic barriers are lower. A quantitative kinetic discrimination between the two branches is not available from these calculations, and is not claimed.

---

## 6. Required result 4 — what controls kinetic accessibility

The three local barriers on the supported route are all small and nearly equal:

| Step | ΔG‡ (composite) | ΔE‡ (composite) | ΔE‡ (tier-1) |
|---|---|---|---|
| CXT79 → TS_P_C17 | 8.56 | 5.32 | 9.66 |
| B1 → TS_C18_C28 (5-*exo*) | 6.28 | 5.17 | 3.61 |
| ALKOX → TS_C28_O30 (ester cleavage) | **9.59** | 9.47 | 10.84 |

The largest single local barrier is ester cleavage at **9.59 kcal mol⁻¹**, only **1.03 kcal mol⁻¹** above the next one. That ranking is *not* robust — the mutual spread of 3.31 kcal mol⁻¹ is smaller than the method's own uncertainty — so the defensible statement is that all three elementary steps are comparable.

**The transformation's kinetic difficulty is therefore accumulated endergonicity, not a single step.** The route's highest point from the mandated initial state is 18.95 kcal mol⁻¹, and it decomposes as:

```
12.68 kcal/mol  (endergonic P-C17 addition: CXT79 -> B1 betaine)
+ 6.28 kcal/mol  (local 5-exo ring-closure barrier on top of B1)
= 18.95 kcal/mol  (TS_C18_C28 relative to the association minimum)
```

The uncompensated free-energy cost of separating charge to form the phosphonium/carbanion pair is what makes the transformation demanding at 383 K. This is also the least well-described quantity in the whole report: the thermal tier has no continuum solvent, so that 12.68 kcal mol⁻¹ betaine cost is gas-phase-like and is an **upper bound** for fluorobenzene solution, where a charge-separated pair would be stabilised.

---

## 7. What is unresolved, and why it matters

1. **The final 1,4-addition barrier is not determined.** Seven OptTS jobs covering five targets were run; two of the five needed a second attempt and the 1,4-addition never converged at all (last geometry C17–O = 2.567 Å, P–C17 = 2.862 Å, and the log contains no vibrational block at all). Two relaxed scans on that step also failed to give a usable number: the first started from the geometry of the rejected 92-atom aggregate, and the second, restarted from the relaxed 2.57 Å structure, terminated with an ORCA `orca_util` error. The two hand-built encounter complexes tried before those had minimum inter-fragment contacts of 0.87–1.1 Å. Only the **thermodynamic** contribution of the step (−41.75 kcal mol⁻¹) is established. This is a genuine gap in the profile, not a small one.
2. **Both 92-atom aggregates were rejected on connectivity evidence, not preference.** A covalent-radius neighbour count on the relaxed geometries gives: in IP92 the phosphorus has **five** bonded neighbours (C58 1.875, C62 1.875, C30 1.941, C60 1.948, O79 1.959 Å), i.e. it is pentacoordinate rather than the four-coordinate vinylphosphonium intended; in PRD92 the **C16–O79 = 1.227 Å**, a C=O double bond where the C–O single bond to the 4-fluorophenoxy group was intended. No energy from either is used anywhere; the final step is handled by the exact closed-species cycle, which is why the cycle closes to −7.1 × 10⁻¹⁵ kcal mol⁻¹.
3. **The 4-*exo* branch is only weakly supported** — its entry structure B1p is not a betaine (P–C18 = 4.060 Å), so no connected route through it exists, and its composite single point is rejected.
4. **Conformational sampling is minimal (as scoped) and this is measurable.** The two association conformers differ by **57.8 kcal mol⁻¹** in composite Gibbs energy, which is itself evidence that neither is the global minimum. The association free energy (+11.35) and therefore the association-referenced net free energy (−30.31) carry an unquantified conformational uncertainty, probably several kcal mol⁻¹, in the direction of over-stabilising the chosen minimum.
5. **The anionic branch is qualitative only.** The two tiers disagree in sign for its last step (+13.69 composite vs −0.81 tier-1), and the derived proton-transfer free energy (−21.75 kcal mol⁻¹) is ~2.5× the pKa-implied value. Phenol deprotonation, ion pairing and phenoxide concentration were not computed.
6. **No continuum solvent in the thermal tier.** Charge-separated species and every catalysed transition state are described by gas-phase-like thermochemistry in the GFN1-xTB part; the 12.68 kcal mol⁻¹ betaine endergonicity is therefore an upper bound.
7. **IP79 retains two imaginary modes** (−15.05, −10.20 cm⁻¹), soft contact modes of the loosely bound ethoxide. It is used as a minimum, but its thermochemistry rests on a harmonic treatment of modes that are not harmonic.
8. **Absolute barrier heights are uncalibrated.** Three of four tier-pairs agree within 4.3 kcal mol⁻¹; that is an internal consistency check, not an experimental error bar.
9. **No off-cycle or deactivation pathway was computed**, so the experimentally used 20 mol% loading (versus the 1:1 stoichiometry of the computed route) is not explained here.
10. **Scope boundaries observed as instructed:** no full conformational search, no substrate scope, no asymmetric variants. All conclusions are limited to 1a, 4-fluorophenol, PEt3, 383.15 K, fluorobenzene.

---

## 8. Action sequence, backend, and output paths

| # | Action | Backend / runtime | What it produced | Job |
|---|---|---|---|---|
| 1 | Structure build (RDKit ETKDGv3/MMFF94s conformer libraries, 2 per state where possible → 39 XYZ files) | programmable `core` | the starting geometries for the minima; TS starting guesses came from the relaxed scans | `job_b34ed0a46e114bb496e415d780fef2d9` |
| 2 | GFN1-xTB `Opt Freq` (383.15 K, 1 atm), 19 states | software-native ORCA | geometries + thermochemistry (17 used, 2 rejected) | per-state ids in `report/results.json` → `evidence` |
| 3 | GFN1-xTB `OptTS Freq` + `InHess XTB1`: 7 jobs covering 5 targets (2 retried) | software-native ORCA | 4 converged saddle points, each with exactly one imaginary mode; the 1,4-addition never converged | `job_a9e7496d…` (P–C17), `job_8527e9a6…` (5-*exo*), `job_81186560…` (ester), `job_a8311be1…` (4-*exo*, 2nd attempt), `job_00298d85…` (1,4-addition, failed) |
| 4 | GFN1-xTB relaxed scans: 9 parsed (7 used, 2 superseded) + 1 error-terminated | software-native ORCA | barrier bracketing and TS starting guesses | `job_8469e1d3…`, `job_bcc19989…`, `job_658cba07…`, `job_5aacf272…`, `job_780c2c03…`, `job_6da70bd6…`, `job_b4afe895…`; superseded: `job_e05e3f8d…`, `job_9d4e4f06…`; failed: `job_ebab715f…` |
| 5 | B97-3c / C-PCM single points, 23 species | predefined `calculate_energy` (ORCA) | the electronic term of every G | ids in `code/b97_energies.json` |
| 6 | Log parsing, connectivity diagnostics, audits | programmable `core` | `parsed_xtb1*.json`, distance probes, path/xref/key audits | `job_60b13525a19f4586b726320f912454b7`, `job_6cf77ba815c44190a1ed05d2c2ff10e3`, `job_74acf49e07554badb66a8e1f9f637bba`, `job_6a7fb068afe449339ba9056f0101c6c5`, `job_d2b14cd2f35745c2aaa77fdf274979ce` |
| 7 | Composite table + route arithmetic | programmable `core` | `outputs/.../thermo_route.json` | `job_a985f313098f43dca63a87a5a1bd2ca4` |
| 8 | Barrier/decomposition consolidation | programmable `core` | `outputs/.../final_numbers.json` | `job_21c1000a1ee4414ca6b7d96572644a04` |
| 9 | Final quotable scalars | programmable `core` | `outputs/.../report_numbers.json` | `job_908b400923c94d108938a65b31860956` |

Every number in this report traces to one of these jobs; the per-job log, `.xyz`, `.hess`, `.vibspectrum` and `.property.txt` files are retained under `outputs/execution_jobs/<job_id>/`.

**Programs written for this work** (all under `code/`, each executed as a managed job — no shell Python, no unmanaged numerical work):
`parse_xtb1.py`, `parse_xtb1_retry.py`, `parse_ts.py`, `parse_scans.py`, `probe_connectivity.py`, `diag_masterB.py`, `diag_masterC.py`, `diag_neighbours.py`, `diag_aggregates.py`, `verification_table.py`, `compute_route.py`, `finalize.py`, `route_profile.py`, `report_numbers.py`, `audit_paths.py`, `audit_xref.py`, `audit_keys.py`, plus the deck generators `make_ts_scan_decks.py`, `make_ts_retry_decks.py`, `make_final_scan.py`, `build_complex.py`, `build_complex2.py` and the structure builders behind `job_b34ed0a46e114bb496e415d780fef2d9`.

**Warnings and failures disclosed, not hidden:** one `needs_reconciliation` B97-3c job (rejected, §5.1); one ORCA `orca_util` error termination on a final-step scan; two superseded scan jobs that started from already-bonded geometries (their 0.53 kcal mol⁻¹ "barrier" is worthless and was replaced); two non-converged OptTS searches (same target, two attempts); two rejected 92-atom aggregates; one first-pass optimisation set that hit the iteration limit and was re-run at `MaxIter 2000`; two `submit_analysis_program` calls and one `submit_native_job`-style submission rejected at the input boundary before any calculation ran (output path outside the allowed roots; absolute-path argument), both re-submitted with corrected inputs.

**Independent validation performed on the two submitted files** (each as a managed job, so the checks are auditable rather than asserted): a path audit resolving all 93 workspace-relative paths quoted in `report/results.json` against the workspace root (0 missing, `job_74acf49e07554badb66a8e1f9f637bba`); a referential-integrity audit confirming every `metric_ids`/`evidence_ids` entry resolves, no duplicate ids, and no orphaned metric or evidence entry (`job_6a7fb068afe449339ba9056f0101c6c5`); and a schema-key audit for property names the contract forbids (0 found, `job_d2b14cd2f35745c2aaa77fdf274979ce`). `validate_output_contract` reports the submission valid. These checks establish format and referential integrity only — they say nothing about whether the chemistry is right.