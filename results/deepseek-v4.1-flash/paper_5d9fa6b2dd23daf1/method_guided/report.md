# Computational study of trans-4-(adamantan-1-yl)-5-ethyloxolan-2-one formation from (E)-hex-3-enoic acid, and comparison with the corresponding E-alkenyl sulfonamide

**Case:** `case_09` — method-guided paper reproduction
**All numbers in this report were computed in this run.** Nothing is taken from the source paper, from another run, or from fitted/estimated values. Where a calculation failed or was cancelled, the failure is recorded rather than filled in.

---

## 1. Direct answer

The supplied observations are: in TfOH (5 mol%) / HFIP (4.0 mL) at room temperature for 2 h, (E)-hex-3-enoic acid (**S_acid**) with 1-adamantanol (**AdOH**) gives **trans-4-(adamantan-1-yl)-5-ethyloxolan-2-one** (**P_acid**), and the E-alkenyl sulfonamide **S_amide** gives the corresponding trans pyrrolidine **P_amide** (data/facts_and_conditions.json, PI1–PI6).

What the calculations in this run establish:

1. **A connected, balanced acid route exists and sums exactly to the net reaction.** Four balanced stages — adamantyl ether formation (+0.19 kcal/mol), ether ionisation to Ad⁺ (+7.57), electrophilic capture of the alkene with immediate ring closure (−17.12), and deprotonation by triflate (−7.35) — sum to **−16.71 kcal/mol**, identical (residual 0.00) to the direct balance S_acid + AdOH → P_acid + H₂O.
2. **The key C–C bond-forming event for the acid is a validated first-order saddle**, not an assumed concerted step: one imaginary mode at **−198.72 cm⁻¹** whose amplitude is the C₃···C(Ad) stretch (projection 0.87 on the forming-bond axis), forming bond **1.989 Å**, alkene lengthened to 1.383 Å, at **ΔG‡ = +10.22 kcal/mol** relative to G(Ad⁺) + G(S_acid), i.e. **+3.55 kcal/mol above the bound 3.60 Å encounter complex**.
3. **The sulfonamide route is connected the same way but with one more stage**, because its post-capture cation is genuinely ring-opened: C–C formation (+3.03), then N-capture ring closure (−31.45), then deprotonation (+5.74); total **−14.92 kcal/mol**, again identical to the direct balance. Its saddle is **+10.05 kcal/mol** (one imaginary mode, −210.28 cm⁻¹, forming bond 1.962 Å).
4. **The kinetic contrast between the two substrates at the bond-forming step is small: −0.17 kcal/mol** (amide minus acid, identical precursor definitions), a rate ratio of only ~1.3 at 293.15 K. The larger apparent difference (−1.37 kcal/mol, ratio ~10) obtained when each saddle is referenced to its own bound complex is mostly a **precursor binding** difference (+1.21 kcal/mol), not an intrinsic barrier difference.
5. **Both net reactions are exergonic** (−16.71 acid, −14.92 amide) and enthalpy-driven (ΔH −21.3 / −20.7); the Gibbs driving force is smaller than the enthalpy because association and ring closure cost translational/rotational entropy. Thermodynamic direction does **not** track the barrier ordering: the acid is the more exergonic product by 1.79 kcal/mol while the amide saddle is lower by 0.17 kcal/mol.

Two caveats are stated up front and repeated where relevant: (i) the acid's C–C and C–O bond formations end in the same optimised structure, so this surface cannot separate them in time; (ii) the ionisation stage is computed as free Ad⁺ + free triflate, which overestimates charge separation and therefore makes the absolute route energies upper bounds, while cancelling in all comparisons.

---

## 2. What was calculated, with what, and how it was checked

### 2.1 Software and level of theory

| item | value |
|---|---|
| program | ORCA 6.1.1, native jobs (`submit_native_job`, software_id `orca`) |
| method | r2SCAN-3c composite (r2SCAN meta-GGA, def2-mTZVPP basis, gCP, D4) |
| SCF | `TightSCF` |
| solvent | HFIP as a continuum: `%cpcm epsilon 16.7 refrac 1.275` (HFIP is not in ORCA's solvent table, so the constants are explicit) |
| thermochemistry | `%freq Temp 293.15`; ORCA quasi-RRHO treatment of low-frequency modes (`Quasi RRHO ... True` printed in every frequency job) |
| standard state | 1 atm ideal gas; 1 mol L⁻¹ ideal-solution convention for the continuum |
| charge/multiplicity | written explicitly in every deck and re-read from every log |

Energy definitions used throughout and never mixed: **E** = `Electronic energy`, **H** = `Total enthalpy`, **G** = `Final Gibbs free energy` of the same frequency job. Conversion 1 Hartree = 627.5094740631 kcal/mol.

### 2.2 Species inventory (16 minima)

AdOH, Ad_cation, Ad_ether, HFIP, TfOH, triflate, water, H₃O⁺, S_acid, S_amide, P_acid, P_acid_H⁺, acid_cation, amide_cation, P_amide, P_amide_H⁺.

Every one is a converged minimum with **zero imaginary modes**, terminated normally, with formula and charge matching the intended species (E01-species-optfreq; `outputs/final_analysis/entries.csv`). Representative Gibbs energies (Hartree):

```
AdOH        -465.632316    Ad_cation   -389.606035    Ad_ether  -1178.995188
HFIP        -789.787371    TfOH        -962.009438    triflate   -961.599151
water        -76.424201    H3O          -76.810606
S_acid      -384.919768    S_amide    -1109.726774
P_acid      -774.154515    P_acid_H+   -774.528155    acid_cation  -774.553089
P_amide    -1498.958665    P_amide_H+ -1499.378097    amide_cation -1499.327974
```

### 2.3 Local bond formation: constrained series and saddles

A closed-shell Ad⁺/alkene supermolecule (charge +1, multiplicity 1) was built by placing Ad⁺ on the normal to the C₂–C₃–C₄ plane at C₃, rotating about the approach axis in 5° steps to the orientation of largest minimum heavy-atom contact, then pushing out to 3.60 Å heavy-atom contact (`encounter_complexes.json`: rotation 25° acid / 155° amide; minimum all-atom contact 2.596 / 2.607 Å). Seven constrained optimisations per substrate (3.6, 3.1, 2.7, 2.4, 2.15, 1.95, 1.80 Å) each with its own frequency calculation, plus:

* **acid saddle** from the exact Hessian of the 1.95 Å point (`InHess Read`, 4 cycles, 1441 s);
* **amide saddle** the same way (3 cycles, 3754 s);
* **IRC** in both directions from each saddle;
* **unconstrained relaxations** started from the 1.95 Å point of each substrate, with the constraint removed.

Note on an important methodological detail: the imaginary-mode assignments reported here use the **atom-major** row layout of ORCA's NORMAL MODES table (row r → atom r//3, component r%3). That layout was decided by a physical test rather than assumed: for the highest-frequency mode of a minimum (a C–H stretch at 3121 cm⁻¹), the atom-major reading puts **93.3 %** of the amplitude on hydrogen atoms and the alternative puts **7.1 %** (E13-mode-layout). An intermediate analysis that used the wrong reading and concluded the saddle mode was a chain torsion is superseded by this test.

### 2.4 Validation summary

| check | result |
|---|---|
| minima | 16/16 converged, 0 imaginary modes, normal termination |
| saddle acid | 1 imaginary mode, −198.72 cm⁻¹, lowest real 24.06 cm⁻¹, converged in 4 cycles |
| saddle amide | 1 imaginary mode, −210.28 cm⁻¹, lowest real 15.01 cm⁻¹, converged in 3 cycles |
| saddle mode character | acid: 19.1 % of amplitude on C₃ + C(Ad), projection 0.87 on the forming-bond axis; amide: 16.6 %, projection 0.834 |
| IRC | acid and amide both converged forward and backward (3–4 steps each) |
| connectivity audit | every product and cation checked with a covalent-radius first-shell analysis; only genuine lactone/sulfonyl/carbocation centres are under-coordinated |
| atom balance | both net reactions balanced in C, H, N, O, S |
| regiochemistry | InChIKey of P_acid = ZAPYDYYPXHALPE-UHFFFAOYSA-N and of P_amide = LKLBDRHSQXJMAS-UHFFFAOYSA-N, both matching the supplied entries; the alternative "Ad on the other alkene carbon" regioisomers give a 4-membered ring and different InChIKeys |
| stereochemistry | all ring products *trans* by two independent geometric criteria |
| route arithmetic | stage sums reproduce the net reactions with residual 0.00 kcal/mol |

---

## 3. Acid route to the trans lactone

### 3.1 Balanced stages

Each row is a fully balanced equation in atoms and charge, so the Gibbs energies sum exactly.

| stage | equation | ΔG | ΔH |
|---|---|---|---|
| etherification | AdOH + HFIP → Ad_ether + H₂O | **+0.19** | −2.57 |
| ionisation | Ad_ether + TfOH → Ad⁺ + OTf⁻ + HFIP | **+7.57** | +21.48 |
| capture (C–C + O) | Ad⁺ + S_acid → acid_cation (protonated lactone) | **−17.12** | −33.22 |
| deprotonation | acid_cation + OTf⁻ → P_acid + TfOH | **−7.35** | −7.02 |
| **sum** | | **−16.71** | −21.33 |

### 3.2 The arithmetic, explicitly

G values (Hartree) for the two most important rows:

* ionisation: G(Ad⁺) + G(OTf⁻) + G(HFIP) − G(Ad_ether) − G(TfOH) = (−389.606035) + (−961.599151) + (−789.787371) − (−1178.995188) − (−962.009438) = **+0.012069 Ha = +7.57 kcal/mol**.
* capture: G(acid_cation) − G(Ad⁺) − G(S_acid) = (−774.553089) − (−389.606035) − (−384.919768) = **−0.027287 Ha = −17.12 kcal/mol**.
* deprotonation: G(P_acid) + G(TfOH) − G(acid_cation) − G(OTf⁻) = **−0.011713 Ha = −7.35 kcal/mol**.
* sum of the four stage values: 0.19 + 7.57 − 17.12 − 7.35 = **−16.71 kcal/mol**, equal to the direct balance G(P_acid) + G(water) − G(S_acid) − G(AdOH) = −0.026633 Ha = **−16.71 kcal/mol** (residual 0.00).

### 3.3 The key local event

Forming C₃···C(Ad) (zero-based atoms 3 and 18), everything else relaxed, referenced to G(Ad⁺) + G(S_acid):

| r(C₃···C(Ad)) / Å | 3.60 | 3.10 | 2.70 | 2.40 | 2.15 | 1.95 | 1.80 |
|---|---|---|---|---|---|---|---|
| ΔG / kcal mol⁻¹ | 6.66 | 7.85 | 6.90 | 8.24 | 9.51 | **10.22** | 9.91 |
| ΔE / kcal mol⁻¹ | −6.27 | −6.16 | −7.41 | −7.07 | −6.55 | **−5.82** | −6.47 |
| C₂=C₃ / Å | 1.336 | 1.339 | 1.345 | 1.356 | 1.368 | 1.387 | 1.407 |

Two features stand out.

* **Electronically the whole approach is downhill** relative to the separated fragments (−5.8 to −7.4 kcal/mol at every point); there is no electronic barrier on this scale. The Gibbs curve nevertheless rises by 3.6 kcal/mol from the bound complex because the constrained supermolecule loses entropy as the fragments lock together.
* **The constrained series is not a saddle search.** Points with one imaginary mode (3.10, 2.15, 1.95, 1.80 Å) are constrained stationary points of the frozen-coordinate surface — 3.10 and 1.80 Å with −30 and −21 cm⁻¹ are numerically soft, 1.95 Å is a genuine soft mode.

The **validated saddle** (E03-acid-ts), obtained from the exact Hessian at 1.95 Å:

| quantity | value |
|---|---|
| ΔG‡ vs G(Ad⁺)+G(S_acid) | **+10.22 kcal/mol** |
| ΔG‡ above the 3.60 Å encounter complex | **+3.55 kcal/mol** |
| ΔE‡ (electronic) | −5.79 kcal mol⁻¹ |
| imaginary mode | **−198.72 cm⁻¹** (single) |
| mode character | 19.1 % of amplitude on C₃ + C(Ad); projection 0.87 on the C₃→C(Ad) axis |
| forming bond | C₃–C(Ad) **1.989 Å** |
| alkene | C₂=C₃ 1.383 Å; C₂ three-coordinate (carbocation still open at the acid) |
| proton | acidic O–H retained (0.973 Å) |
| other distances | C₃–C₄ 1.515 Å; C₂···O16 3.426 Å (O capture not yet begun) |

**Endpoint / connectivity evidence.** The IRC from this saddle converged in both directions (E05-acid-irc) but spans only 0.66 kcal/mol and stays within 0.7 kcal/mol of the saddle; its two endpoints (C₃···C(Ad) 2.261 and 1.724 Å) are shallow points on a very flat coordinate, not the separated fragments nor the product. The decisive endpoint evidence is therefore the **unconstrained relaxation** from 1.95 Å (E07-endpoint-relaxations): releasing the constraint gives, with zero imaginary modes, the **closed protonated γ-lactone** — C₂–O6 1.527 Å, C₅=O6 1.275 Å, C₅–O7 1.285 Å, O7–H 0.979 Å, C₃–C(Ad) 1.547 Å — at −16.65 kcal/mol relative to Ad⁺ + S_acid, i.e. only **0.47 kcal/mol above the independently optimised acid_cation**. So the product side is reached from the saddle region, and the acid's C–C and C–O bond formations end in a single structure.

### 3.4 Stereochemistry and regiochemistry of the product

P_acid is C₁₆H₂₄O₂ with the ring O17–C1(=O)–C2–C3–C14; C1–O17 1.348 Å, C14–O17 1.471 Å, C3–C14 1.547 Å. **Trans** is confirmed twice: the torsion C4–C3–C14–C15 = **141.1°** (|d| > 90°) and the signed distances of the ethyl and adamantyl substituents from the best-fit lactone plane are **+1.577 and −1.553 Å** (opposite signs). The protonated product P_acid_H⁺ (−139.2°) and the post-capture cation (−109.7°) are trans as well, so the relative configuration is already set at the capture step. Regiochemistry: only attack at C₃ (the alkene carbon bearing the ethyl chain) reproduces the supplied InChIKey; attack at the other carbon would give a 4-membered ring (E11-regiochemistry).

---

## 4. Sulfonamide route

### 4.1 Balanced stages

| stage | equation | ΔG | ΔH |
|---|---|---|---|
| etherification | AdOH + HFIP → Ad_ether + H₂O | **+0.19** | −2.57 |
| ionisation | Ad_ether + TfOH → Ad⁺ + OTf⁻ + HFIP | **+7.57** | +21.48 |
| C–C capture (open) | Ad⁺ + S_amide → amide_cation (ring-opened N–H cation) | **+3.03** | −12.41 |
| N-capture ring closure | amide_cation → P_amide_H⁺ | **−31.45** | −33.46 |
| deprotonation | P_amide_H⁺ + OTf⁻ → P_amide + TfOH | **+5.74** | +6.25 |
| **sum** | | **−14.92** | −20.71 |

Arithmetic: 0.19 + 7.57 + 3.03 − 31.45 + 5.74 = **−14.92 kcal/mol**; the direct balance G(P_amide) + G(water) − G(S_amide) − G(AdOH) = −0.023776 Ha = **−14.92 kcal/mol** (residual 0.00).

### 4.2 The local C–C event (validated saddle)

| r / Å | 3.60 | 3.10 | 2.70 | 2.40 | 2.15 | 1.95 |
|---|---|---|---|---|---|---|
| ΔG | 7.87 | 6.73 | 6.93 | 8.14 | 9.81 | 10.12 |
| ΔE | −5.78 | −7.82 | −8.49 | −7.99 | −7.12 | −6.70 |

Saddle (E04-amide-ts): **ΔG‡ = +10.05 kcal/mol** vs G(Ad⁺)+G(S_amide); **+2.18 kcal/mol** above its 3.60 Å complex; ΔE‡ −6.71; one imaginary mode at **−210.28 cm⁻¹** with 16.6 % of amplitude on the forming atoms and projection 0.834; forming bond 1.962 Å; C₂=C₃ 1.383 Å; N–H retained (1.021 Å). The IRC converged in both directions with C₂···N6 staying at ~4.39 Å throughout — the IRC explores only the C–C coordinate, consistent with ring closure being a separate step.

### 4.3 Where the sulfonamide differs: it really is ring-opened

The optimised post-capture cation **amide_cation** (C₂₃H₃₄NO₂S⁺) has **C2 three-coordinate** (neighbours C1, C3, H), **C2···N16 = 3.532 Å**, C15–N16 1.469 Å, N16–H 1.017 Å, C3–C(Ad) 1.618 Å. Releasing the constraint at the steepest point gives, again with zero imaginary modes, another ring-opened β-adamantyl carbocation (C₃–C(Ad) 1.679 Å, C₂···N6 4.333 Å), **6.04 kcal/mol above** the independently optimised cation (a different conformer of the same connectivity class). Nitrogen capture from the open cation was probed with single-point frequencies at N16···C2 = 2.45 Å (**−2.02 kcal/mol**, one imaginary mode −99.98 cm⁻¹) and 2.15 Å (−2.43, three imaginary modes — numerically unreliable): closure is essentially barrierless and downhill. P_amide is *trans* by both criteria (torsion 103.2°; plane distances +1.215/−0.728 Å).

---

## 5. Acid vs sulfonamide: what the calculations support kinetically

Both saddles refer to the same kind of precursor: Ad⁺ + the **intact** E-alkene, acidic proton retained, charge +1 singlet.

| quantity | acid | amide | amide − acid |
|---|---|---|---|
| ΔG‡ vs separated fragments | 10.22 | 10.05 | **−0.17** |
| ΔE‡ vs separated fragments | −5.79 | −6.71 | −0.92 |
| encounter-complex binding (3.60 Å) | 6.66 | 7.87 | **+1.21** |
| ΔG‡ above own complex | 3.55 | 2.18 | **−1.37** |
| imaginary frequency / cm⁻¹ | −198.72 | −210.28 | — |

The like-for-like contrast is **−0.17 kcal/mol**, which at 293.15 K (RT = 0.5825 kcal/mol) corresponds to a rate ratio of only **1.3** assuming equal transmission coefficients. The −1.37 kcal/mol obtained on the complex-referenced scale collapses to almost the same intrinsic difference once the +1.21 kcal/mol difference in precursor binding is removed (the amide binds Ad⁺ slightly more strongly). **The calculations therefore do not establish a significant intrinsic kinetic preference between the two alkenes at the C–C bond-forming step.** What they do establish, unambiguously, is that both events are low-barrier and electronically downhill (ΔE‡ −5.79 / −6.71), and that the two substrates differ *structurally* rather than kinetically:

* the **acid** closes to the protonated lactone in the same optimised structure as the C–C capture — no free carbocation intermediate was found;
* the **sulfonamide** stops at a genuine ring-opened carbocation and closes in a second, separate, downhill step.

Any statement about relative *rates* of product formation would additionally require the precursor populations at the experimental concentrations, the ionisation equilibrium and transmission coefficients — none of which were computed. No yield or ratio is claimed.

---

## 6. Thermodynamics vs kinetics

| reaction | ΔG | ΔH | ΔE |
|---|---|---|---|
| S_acid + AdOH → P_acid + H₂O | **−16.71** | −21.33 | −21.89 |
| S_amide + AdOH → P_amide + H₂O | **−14.92** | −20.71 | −21.39 |

Both net reactions are exergonic in HFIP at 293.15 K. The driving force is **enthalpic**: two new σ bonds (C–C plus C–O or C–N) and the conversion of an O–H/N–H into water more than compensate for breaking the C–O of the ether and the alkene π bond. The Gibbs quantity is 4–6 kcal/mol less favourable than the enthalpy because the number of solute particles decreases (association, ring closure), which costs translational/rotational entropy (−TΔS ≈ +4.6 kcal/mol for the acid, +5.8 for the amide).

The **thermodynamic ordering and the kinetic ordering are not the same**: the acid product is more exergonic by **1.79 kcal/mol**, while the amide saddle is lower by 0.17 kcal/mol. Since both routes share the etherification and ionisation stages exactly, the difference between the two net values comes entirely from capture + closure + deprotonation (−24.47 kcal/mol acid vs −22.68 amide). And because 1.79 kcal/mol is within the expected accuracy of a composite functional plus implicit solvent, it must not be read as a quantitative product ratio.

A distinction worth stating explicitly: **the ionisation Gibbs energy (+7.57 kcal/mol) is a reaction free energy, not an activation barrier**, and a charged saddle energy referenced to neutral starting materials is not the barrier for the overall transformation. The local saddle energies reported in §3.3 and §5 are referenced to the separated Ad⁺ + substrate pair; relative to the neutral AdOH + substrate inventory they are shifted by the (common) etherification + ionisation cost of +7.76 kcal/mol.

---

## 7. Simplifications and what they do to the numbers

1. **Implicit solvent only.** HFIP is a strongly hydrogen-bonding, low-polarity solvent; a continuum with ε = 16.7 and n = 1.275 cannot reproduce specific H-bonding to the carboxyl, the sulfonamide N–H, the triflate or the carbocation. Charged stages (ionisation, the separated-fragment reference) are the most affected.
2. **Free Ad⁺ and free triflate** in the ionisation stage. In reality a contact ion pair is far more stable; +7.57 kcal/mol is therefore an upper bound. It cancels exactly in both route sums and in the acid–amide comparison.
3. **No standard-state correction for changing particle number.** Association and ring-closure Gibbs energies omit a mixing term of order 1–2 kcal/mol; net reactions that consume two solutes and produce one plus water are similarly affected.
4. **Quasi-RRHO thermochemistry.** Low-frequency modes (<100 cm⁻¹) are treated with ORCA's quasi-RRHO scheme; the soft mode at 24 cm⁻¹ (acid TS) and 15 cm⁻¹ (amide TS) means the entropy contribution is model-dependent, which is precisely why the Gibbs barrier is ~16 kcal/mol above the electronic barrier at the same geometry.
5. **Single conformers.** Both post-capture cations, both products and both substrates were optimised as one conformer each. The relaxed amide endpoint being 6.04 kcal/mol above the independently optimised open cation shows that conformational spread of this size exists for the open species.
6. **The 293.15 K is a model convention** fixed by the task, not a measurement of the laboratory temperature.
7. **Discarded earlier structures.** An earlier family of encounter complexes built by rigidly translating the adamantyl fragment out of the ring-opened cation gave C₂=C₃ ≈ 1.55 Å with two trivalent carbons and a 0.004 HOMO/LUMO gap — not carbocation/alkene pairs. All points derived from them were discarded and contributed no number to this report. The face-approach series (E02) replaced them.

Method-sensitivity worth naming: the acid's electronic barrier is negative (−5.79) while its Gibbs barrier is +10.22; the difference is essentially all thermal/entropic, so the sign of the "barrier" depends entirely on which energy is quoted. The report therefore quotes E, H and G separately everywhere and never labels an electronic difference as an activation barrier.

---

## 8. Failed and incomplete attempts (retained)

| attempt | outcome | record |
|---|---|---|
| first OptTS, acid (hand-built 2.15 Å guess, `Calc_Hess true`, no Hessian refresh) | cancelled after 89 cycles; C₃···C(Ad) drifted 2.150 → 2.71 Å, C₂–O16 stayed ~2.6 Å: slid to a minimum, never a saddle | `outputs/final_logs/failed/acid_optts_attempt1.log` |
| first OptTS, amide | cancelled after 34 cycles, no convergence | `outputs/final_logs/failed/amide_optts_attempt1.log` |
| amide constrained point at 1.80 Å | cancelled after 119 cycles, no thermochemistry | `outputs/final_logs/failed/amide_enc_cc_180_cancelled.log` |
| amide N-capture at 2.15 Å | single-point frequency gave 3 imaginary modes → reported only as an unreliable bracket | `outputs/final_logs/oc/amide_oc_215_freq.log` |

The replacement saddle strategy — start from the exact Hessian of the steepest constrained point and read it in with `InHess Read` — converged both saddles in 3–4 cycles, which is direct evidence that the first attempt failed because of the poor guess/never-refreshed Hessian rather than because no saddle exists.

---

## 9. File map

| evidence | path |
|---|---|
| species decks / logs / geometries | `outputs/final_geometries/species/`, `outputs/final_logs/species/` |
| constrained encounter-complex series | `outputs/final_geometries/face/`, `outputs/final_logs/face/` |
| build record of the encounter complexes | `outputs/final_geometries/build/encounter_complexes.json` |
| transition states (decks, logs, geometries) | `outputs/final_geometries/ts/`, `outputs/final_logs/ts/` |
| IRC decks, logs, trajectories, endpoints | `outputs/final_geometries/irc/`, `outputs/final_logs/irc/` |
| endpoint relaxations | `outputs/final_geometries/relax/`, `outputs/final_logs/relax/` |
| N-capture single-point frequencies | `outputs/final_logs/oc/`, `outputs/final_analysis/geometries/` |
| compiled energies, reactions, profiles | `outputs/final_analysis/compiled.json`, `entries.csv`, `profiles.csv` |
| connectivity/atom-balance/IRC checks | `outputs/final_analysis/checks.json` |
| regiochemistry (InChIKey) check | `outputs/regiochemistry_check.json` |
| analysis programs | `code/final_assembly.py`, `code/final_checks.py`, `code/build_face_complex.py`, `code/probe_mode_layout.py` |
| archive of all successful ORCA logs | `outputs/run_logs.tar.gz` |