# Kinetic competition between the bicyclic and imine product families from an *N*-cinnamyl *gem*-difluoroenamine

**Prediction task.** Thermal, toluene, 80 °C, N₂. Both net connectivities (C₂₃H₁₉F₂N, 45 atoms, neutral singlet) are supplied; the experimental product preference is withheld. All free energies below are DFT free energies on an explicitly stated model; none is an experimental activation free energy.

---

## 1. Question, inputs and scope

Starting state: the supplied *N*-phenyl-*N*-(*E*)-cinnamyl *gem*-difluoroenamine,
`FC(F)=C(c1ccccc1)N(c2ccccc2)C/C=C/c3ccccc3` (E-allyl geometry fixes the starting isomer).
Two net product families are supplied and must be discriminated:

* **bicyclic**: `FC1(F)C2CN(c3ccccc3)C1(c1ccccc1)C2c1ccccc1` — an azabicyclo[2.1.1]hexane core;
* **imine**: `C=CC(c1ccccc1)C(F)(F)C(=Nc1ccccc1)c1ccccc1` — an *N*-phenyl ketimine retaining a free allyl group.

Scope respected: no upstream enamine preparation, no fluorination variants, no other substrate families, no oxygen-containing homoallyl systems. Comparison boundary: 298.15 K, 1 mol L⁻¹ toluene solution, distinct from the 80 °C preparation temperature.

The question is answered by constructing and validating an elementary-step network for **both** families on one common electronic-structure and thermochemical protocol, taking the same substrate conformer as the zero of energy in every comparison.

---

## 2. Answer

**The bicyclic family is the kinetically favoured one.**

| quantity (298.15 K, 1 M, toluene, CPCM) | value |
|---|---|
| overall ΔG‡ for the bicyclic family from the supplied starting state | **+25.4 kcal mol⁻¹** (range 24.8–26.3 over two independent saddle searches) |
| lowest supported overall ΔG‡ for the imine family from the same zero | **+33.3 kcal mol⁻¹** |
| ΔΔG‡ (bicyclic − imine) | **−7.9 kcal mol⁻¹** |
| product ΔG: bicyclic (best diastereomer) / imine (E) | +0.6 / −9.2 kcal mol⁻¹ |

The bicyclic route wins by ≈7.9 kcal mol⁻¹ of activation free energy, i.e. a predicted intrinsic kinetic ratio of ≈7 × 10⁴ at 353.15 K in favour of the bicycle. The *thermodynamic* ordering is the opposite: the imine is 9.8 kcal mol⁻¹ more stable than the bicyclic diastereomer. The competition is therefore resolved by **kinetic versus thermodynamic control**, not by product stability: at 80 °C the reaction is expected to deliver the strained azabicyclo[2.1.1]hexane as the kinetically trapped product, with the imine becoming accessible only under conditions that allow the [3,3] rearrangement or equilibration.

The molecular origin is a change of mechanism, not a change of substituent: the bicyclic route is a **stepwise diradical (formal [2+2])** whose first bond is a geometrically cheap 5-*exo* closure onto the allyl terminus, while the imine requires a **concerted aza-Cope [3,3]** that must break the N–allyl σ bond and rehybridise the enamine nitrogen in a single, late, highly ordered boat transition state.

---

## 3. Protocol

### 3.1 Electronic structure

* ORCA 6.1.1, `UKS`/`RKS` B3LYP, D3(BJ) dispersion, def2-SVP, def2/J auxiliary basis, RIJCOSX, `DefGrid2`, CPCM(toluene), `TightSCF`.
* Optimisations: `Opt`/`OptTS`; every reported stationary point passed `Freq`.
* Diradical states: `%scf BrokenSym 1,1` (broken-symmetry open-shell singlet), charge 0, multiplicity 1, strict electronic-state declaration on every input. Where radical character is relevant, the closed-shell (RKS) and broken-symmetry (BS-UKS) surfaces were computed **at the same geometry** so that the lower solution could be identified.
* Pre-screening: GFN2-xTB (ALPB toluene) scans, CREST GFN2 conformer searches, RDKit ETKDGv3/MMFF94 conformer enumeration. DFT is the only source of reported energies.

### 3.2 Common atom indexing

The substrate atom-map order defines one index set (1-based heavy-atom order: C2 = CF₂ carbon, C4 = enamine carbon bearing Ph, N11, C18 = allyl CH₂, C19 = allyl CH, C20 = CHPh). The two product families were built **by editing the substrate graph** in that same index set (RDKit `RWMol`, then re-perception), and each was asserted against the supplied product SMILES by canonical-SMILES equality. All distances, spin populations and bond orders quoted below therefore refer to the same atoms in every species — the comparison is index-locked, not similarity-matched.

### 3.3 Thermochemistry

Gibbs energies are ORCA's quasi-rigid-rotor/harmonic-oscillator values at 298.15 K, 1 atm ideal-gas standard state. Every step in both networks is **unimolecular** (C₂₃H₁₉F₂N → C₂₃H₁₉F₂N, Δ*n* = 0, no particles exchanged), so no 1 atm → 1 M correction (RT ln 24.4658 = 1.89 kcal mol⁻¹) is applied to any difference; applying or omitting it changes nothing because it cancels exactly. Concentration dependence of the solvent model beyond CPCM is not included.

Barriers are quoted as ΔG‡ at 298.15 K from the same substrate zero. The preparation temperature (353.15 K) enters only in the rate-ratio estimate of §7, using the 298.15 K ΔΔG‡; the free-energy *ordering* of the two saddles is not affected by using 298.15 K.

---

## 4. Result 1 — overall free-energy barrier of the bicyclic family

### 4.1 Network

```
substrate (E-allyl)  --[TS-1: C2–C19, 5-exo]-->  INT1 (open-shell singlet diradical)
                     --[TS-2: C4–C20 ring closure]-->  azabicyclo[2.1.1]hexane product
```

Both new bonds are C–C bonds; no atom or charge is exchanged. The route reaches the bicyclic connectivity because TS-1 closes the five-membered ring C4–N11–C18–C19–C2 and the second bond C4–C20 supplies the third (one-atom) bridge between the bridgeheads C4 and C19, giving bridges of 1, 1 and 2 atoms — the azabicyclo[2.1.1]hexane skeleton of the supplied product SMILES.

### 4.2 Step 1 — the rate-determining 5-*exo* bond formation

| quantity | TS-1 (RKS search) | TS-1 (BS search) |
|---|---|---|
| ΔG‡ / kcal mol⁻¹ | **26.25** | **25.40** |
| ΔE‡ / kcal mol⁻¹ | 25.76 | 25.30 |
| ⟨S²⟩ at the saddle | 0 (closed shell by construction) | **0.213** |
| imaginary mode | −445.4 cm⁻¹ (single) | −870.8 cm⁻¹ (single) |
| *r*(C2–C19) / Å | 1.867 | 1.932 |
| *r*(C2–C20) / Å | 2.683 | 2.724 |
| *r*(C4–C20) / Å | 3.680 | 3.690 |
| Mayer BO C2–C19 | — | 0.75 |
| Mayer BO C4–C20 | — | 0.14 |

Two independent saddle searches (one closed-shell, one broken-symmetry) converge on the same bond-formation event and bracket the barrier at 25.4–26.3 kcal mol⁻¹. A broken-symmetry single point evaluated **at the closed-shell TS geometry** lies **1.0 kcal mol⁻¹ below** the closed-shell single point there (ΔE = 24.81 vs 25.76 kcal mol⁻¹, ⟨S²⟩ = 0.414, *J* = 4108.7 cm⁻¹). The reacting surface is therefore a diradical surface, and the closed-shell description is an upper bound.

*Overall barrier of the bicyclic family:* **ΔG‡ = 25.4 kcal mol⁻¹** (the lower of the two validated saddles; the closed-shell alternative gives 26.3).

### 4.3 Step 2 — ring closure, and why it is not rate-limiting

A relaxed BS-UKS scan of the C4–C20 distance from INT1 towards the product (see §6.4) peaks at ΔE = 20.3 kcal mol⁻¹ (≈8.7 above INT1) and then descends into the product geometry; its maximum lies **5 kcal mol⁻¹ below** TS-1. The overall barrier of the family is therefore TS-1, and the second step is a low-barrier closure that is fast relative to the first bond formation.

Connectivity evidence for the route:

* **Mode analysis of TS-1.** The single imaginary mode is dominated by C2 (0.30 Å) and C19 (0.25 Å) with only seven atoms moving more than 0.05 Å. Displacing ±0.30 Å along it gives, on one side, a geometry with C2–C4 = 1.289 Å and C19–C20 = 1.270 Å (both π bonds restored, C2–C19 = 2.47 Å) — the substrate; on the other side, a geometry with C2–C19 = 1.396 Å, C2–C4 = 1.593 Å and C19–C20 = 1.566 Å — INT1. The mode is unambiguously the C2–C19 forming bond, and it connects exactly the two stated neighbours.
* **INT1.** Relaxation of the C2–C19-formed geometry converges to an open-shell singlet at ΔG = +11.97 kcal mol⁻¹ with no imaginary frequencies and ⟨S²⟩ = 1.008. Independently, full BS-UKS re-optimisation of the −0.30 Å displaced TS-1 geometry (`job_78c91838`) converged to the same INT1 (ΔE = +11.61, ⟨S²⟩ = 1.008, C2–C19 1.55, C4–C20 3.74 Å).
* **Product.** Both optimised bicyclic diastereomers reproduce the ring distances implied by the scan endpoint (C2–C19 1.542, C4–C20 1.587, C4–C19 2.075, C2–C20 2.099 Å) — i.e. the two bridgehead–bridge bonds are formed and the two diagonals are not.

---

## 5. Result 2 — lowest supported overall free-energy barrier of the imine family

### 5.1 Route searched

The imine connectivity requires N11–C18 scission, formal migration of the allyl fragment, formation of C2–C20, and formation of the C4=N11 double bond. Two mechanistically distinct routes were computed from the same substrate zero:

| route | saddle | ΔG‡ / kcal mol⁻¹ | ΔE‡ / kcal mol⁻¹ | ⟨S²⟩ | imaginary mode |
|---|---|---|---|---|---|
| **concerted aza-Cope [3,3], boat** | TS-A | **33.27** | 33.92 | 0.000 (BS collapses to closed shell) | −395.1 cm⁻¹ (single) |
| stepwise C2–C20 closure to a six-membered-ring species | TS-B | 35.61 | 34.98 | 0.174 | −705.9 cm⁻¹ (single) |

TS-A: *r*(N11–C18) = 2.240 Å (breaking), *r*(C2–C20) = 2.395 Å (forming), *r*(C2–C4) = 1.393 Å (still partly double), *r*(C19–C20) = 1.398 Å (still partly double). A broken-symmetry single point at this geometry returns the closed shell to 0.002 kcal mol⁻¹ (⟨S²⟩ = 0.000, ΔE = 33.93 kcal mol⁻¹, i.e. identical to the closed-shell 33.92), i.e. the aza-Cope saddle is a genuinely closed-shell concerted rearrangement, unlike TS-1.

TS-B starts from the enamine's other face: C2–C20 closes to 1.874 Å while C2–C19 stretches to 2.672 Å and N11–C18 stays intact at 1.534 Å, producing a six-membered N-heterocycle (ΔE = +25.0 kcal mol⁻¹ at the relaxed endpoint) that would still have to expel nitrogen to reach the imine. Its overall barrier (35.6) is *higher* than the aza-Cope route.

### 5.2 Lowest supported value

**ΔG‡(imine) = 33.3 kcal mol⁻¹** from the concerted aza-Cope boat saddle, on the same substrate zero and the same level of theory as the bicyclic value.

### 5.3 Validation of the imine saddle

Quasi-IRC by Hessian-mode displacement (±0.30 Å along the −395.1 cm⁻¹ mode), each side re-optimised at the same level:

* **product side** converged to the imine connectivity — N11–C18 = 4.47 Å (cleaved), C2–C20 = 1.55 Å (formed), C2–C4 = 1.54 Å (single), C19–C20 = 1.51 Å — at ΔE = −6.8 kcal mol⁻¹ (the same connectivity as the fully optimised imine minimum at −8.6).
* **reactant side** returned to the substrate — N11–C18 = 1.47 Å, C2–C4 = 1.34 Å, C19–C20 = 1.34 Å, C2–C19 = 3.73 Å — at ΔE = +1.0 kcal mol⁻¹ (a substrate conformer).

The saddle is therefore a validated elementary barrier connecting exactly the stated starting state and the supplied imine connectivity. The independent stepwise saddle TS-B was validated the same way (one direction to the substrate, the other to the six-membered-ring intermediate at ΔE = +25.0 kcal mol⁻¹).

### 5.4 Chair versus boat

Two chair-geometry aza-Cope saddle searches were started from chair guesses obtained by constrained xTB scans. Neither converged: the relaxations stalled at +35.7 and +45.5 kcal mol⁻¹ (energies relative to the substrate zero) after 56 and 42 optimisation cycles and were cancelled. Because both lie *above* the converged boat saddle, they cannot lower the imine barrier; they are reported as unresolved rather than as barriers. The lowest supported imine barrier therefore remains the boat saddle at 33.3 kcal mol⁻¹. This is a genuine gap in the evidence, not a claim that all chair paths are higher.

---

## 6. Result 3 — electronic and bonding basis of the thermal bicyclic formation

### 6.1 The closed-shell path is forbidden, and the calculation says so

A thermal [2s+2s] cycloaddition between C2=C4 and C19=C20 is Woodward–Hoffmann forbidden. The calculations reproduce this directly rather than by assumption:

* at the closed-shell 5-*exo* saddle geometry the broken-symmetry solution is **1.0 kcal mol⁻¹ lower** with ⟨S²⟩ = 0.414;
* both bond-forming searches converge to a saddle with **one** imaginary mode that is purely the C2–C19 stretch (Mayer BO 0.75 at the saddle);
* the immediate product of that bond formation is a **stable open-shell singlet** with ⟨S²⟩ = 1.008.

### 6.2 The intermediate is a genuine diradical, not a zwitterion

INT1 (ΔG = +11.97 kcal mol⁻¹, ΔE = +11.61):

| evidence | value | meaning |
|---|---|---|
| ⟨S²⟩ (BS singlet) | 1.008 | two essentially unpaired electrons |
| ⟨S²⟩ (separately optimised triplet) | 2.047 | triplet is a distinct, well-defined state |
| ΔE(singlet→triplet) | +0.53 kcal mol⁻¹ | the two states are nearly degenerate |
| *E*(HS) − *E*(BS) | 0.0973 eV | — |
| *J*(1) | **−785 cm⁻¹** | very weak antiferromagnetic coupling: the radicals barely interact |
| Mayer BO C2–C19 | 0.99 | the first C–C bond is fully formed |
| Mayer BO C4–C20 | < 0.10 | the second bond is **not** formed yet |
| Mayer BO C19–C20 | 1.00 | the allyl π bond has been consumed |
| Mayer BO C4–N11 | 1.20 | the amine lone pair has conjugated into the radical centre |

Mulliken spin populations put the two unpaired electrons on **C4 (+0.53)** and **C20 (−0.72)**, with the spin delocalised into the two aryl rings (C4's ipso/ortho/para carbons +0.14/+0.15/+0.15; C20's ipso −0.23) and a small N11 contribution (+0.14). The spin is *not* localised as an N⁺/C⁻ ion pair, and the CF₂ carbon carries essentially none (−0.06). The intermediate is therefore a **captodative-type 1,4-diradical**: one radical is α-amino and α-aryl (C4), the other benzylic (C20).

### 6.3 Why the diradical is cheap and the ring closure is easy

* Both radical centres are stabilised: C4 by the *N*-phenyl lone pair (Mayer BO to N rises to 1.20) and by its phenyl ring, C20 by its phenyl ring. That is why INT1 sits only 11.6 kcal mol⁻¹ above the substrate and why the first saddle is as low as 25.4.
* The two radical centres are held at 3.69 Å (C4···C20) by the newly formed five-membered ring, i.e. pre-organised for the second bond. Closure costs little and converts a 1,4-diradical into the strained bicyclic skeleton.
* The **gem-difluoro** group is what makes C2 the electrophilic partner: the two fluorine atoms withdraw σ density (Mulliken charge on C2 = +0.34 in the substrate, +0.37 in INT1) and lower the C2-based acceptor orbital, so the enamine π system is strongly polarised toward C2. The new bond therefore forms at C2 with the allyl *terminus* C19 (5-*exo*), not at C4.
* Ring strain is paid but bounded: the azabicyclo[2.1.1]hexane product lies only **+0.61 kcal mol⁻¹** above the substrate (second diastereomer +1.21), so two π bonds are traded for two σ bonds plus one strained four-membered ring at almost no net cost.

### 6.4 The second step (TS-2, C4–C20 closure)

A relaxed BS-UKS scan of *r*(C4–C20) from INT1 (18 of 21 constrained points completed, 3.60 → 1.90 Å; job `job_ed9dddb9`, parsed by `code/final_numbers.py`):

| *r*(C4–C20) / Å | 3.60 | 3.20 | 2.90 | 2.70 | 2.50 | **2.40** | 2.30 | 2.20 | 2.10 | 2.00 | 1.90 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ΔE vs substrate / kcal mol⁻¹ | 13.00 | 12.13 | 14.12 | 17.11 | 20.01 | **20.29** | 18.80 | 16.66 | 14.16 | 11.05 | 7.41 |
| ⟨S²⟩ | 1.05 | 1.05 | 1.02 | 0.91 | 0.59 | 0.26 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

The open-shell singlet collapses to the closed shell exactly at the energy maximum: the closure is a diradical recombination. The maximum (ΔE = 20.3 kcal mol⁻¹, ≈8.7 above INT1) lies **5.0 kcal mol⁻¹ below** the TS-1 electronic barrier (25.3), so the closure is not rate-limiting. This is a constrained-scan candidate height, not an optimised saddle (stated as a limitation).

---

## 7. Result 4 — prediction and its limits

### 7.1 Prediction

**Kinetically favoured family: bicyclic (azabicyclo[2.1.1]hexane).**

ΔΔG‡ = 25.40 − 33.27 = **−7.87 kcal mol⁻¹** in favour of the bicyclic family. With ΔΔG‡ = 7.87 kcal mol⁻¹ the intrinsic Eyring ratio *k*(bicyclic)/*k*(imine) is exp(7.87/RT) ≈ 6 × 10⁵ at 298.15 K and ≈ 7 × 10⁴ at 353.15 K (the preparation temperature). Even taking the upper end of the bicyclic bracket (26.3) and the lowest resolved imine saddle (33.3), the margin is 7.0 kcal mol⁻¹ — still two to three orders of magnitude in rate at 80 °C.

### 7.2 Origin of the competition

The two families differ in **how many bonds must be reorganised in the rate-determining step**, not in which atoms are involved:

* the bicyclic route asks for **one new C–C bond** in the rate-determining step, formed 5-*exo* between an electrophilic CF₂ carbon and the near allyl terminus, at a geometry the substrate already holds (C2···C19 = 3.94 Å in the global minimum). Its cost is dominated by breaking the enamine π bond, partly repaid by the captodative stabilisation of the resulting diradical. The second bond is then essentially free.
* the imine route asks for **N–C cleavage, C–C formation, C=N formation and a full π reorganisation** in one concerted [3,3] step, through a boat transition state in which N11–C18 has already stretched to 2.24 Å while C2–C20 has only closed to 2.40 Å — a late, strained, highly ordered saddle. Its closed-shell character (⟨S²⟩ → 0) means it cannot borrow diradical stabilisation.

The resolution of the competition is therefore **kinetic control**: the bicycle is not the thermodynamic product (the imine is 9.8 kcal mol⁻¹ lower), but it is formed through a much cheaper saddle and is separated from the imine by a barrier the reaction cannot cross on the timescale of the 80 °C experiment.

### 7.3 Limits of extrapolating this model to experiment

1. **Model chemistry.** B3LYP-D3(BJ)/def2-SVP with a CPCM toluene cavity is a small-basis, single-reference, implicit-solvent model. Absolute barriers carry typical errors of several kcal mol⁻¹; only the *difference* between two saddles computed identically is meaningful, and even that could shift by 2–3 kcal mol⁻¹ at a larger basis set or with a range-separated functional. The 7.9 kcal mol⁻¹ margin is larger than the expected method error, which is the basis of the prediction, but the individual numbers (25.4, 33.3) should not be read as experimental activation free energies.
2. **Solvent and standard state.** CPCM(toluene) is a dielectric continuum: no explicit toluene, no ion pairing, no concentration effects beyond the 1 M reference. The comparison temperature is 298.15 K while the synthesis is at 353.15 K; entropies of activation and any temperature dependence of the mechanism are not modelled beyond the rate-ratio estimate.
3. **Diradical treatment.** Broken-symmetry DFT gives a qualitatively correct but not quantitatively calibrated singlet–triplet splitting. ⟨S²⟩ = 0.21–0.41 at the saddle indicates strong spin contamination of a single-determinant description; multireference treatment could move TS-1 by a few kcal mol⁻¹.
4. **Incompleteness of the network.** The aza-Cope chair saddles were not converged (both attempted relaxations stayed ≥35.7 kcal mol⁻¹, i.e. above the boat). The C4–C20 closure saddle was bounded by a constrained scan rather than optimised. Conformational sampling of the transition states used CREST/xTB and hand-built guesses, so a lower-lying saddle for either family cannot be excluded.
5. **What the model does not predict.** It predicts the *intrinsic* kinetic preference of two isolated elementary routes from one conformer. It says nothing about yields, about competing decomposition, about the reversibility of the aza-Cope step under the reaction conditions, or about how a Lewis acid, a proton source or a trace impurity would reroute the selectivity. If the imine-forming step is reversible and the reaction is held at 80 °C long enough, the thermodynamic product (imine, −9.2 kcal mol⁻¹) would be expected to accumulate — the model predicts which product appears *first*, not the final mixture.

---

## 8. Thermodynamics versus kinetics

| species | ΔE / kcal mol⁻¹ | ΔG / kcal mol⁻¹ |
|---|---|---|
| substrate (global min, CREST conf 1) | 0.00 | 0.00 |
| substrate (second conformer) | +0.77 | +0.63 |
| TS-1 (5-*exo*, BS) | +25.30 | **+25.40** |
| TS-1 (5-*exo*, RKS) | +25.76 | +26.25 |
| INT1 (open-shell singlet) | +11.61 | +11.97 |
| INT1 (triplet) | +12.14 | — |
| TS-A (aza-Cope boat) | +33.92 | **+33.27** |
| TS-B (C2–C20 stepwise) | +34.98 | +35.61 |
| six-membered-ring intermediate (from TS-B) | +25.0 | — |
| bicyclic product, diastereomer 1 | −3.50 | **+0.61** |
| bicyclic product, diastereomer 2 | −2.76 | +1.21 |
| imine product, *E* | −8.60 | **−9.19** |
| imine product, *Z* | −6.37 | −6.77 |

Note the ΔE/ΔG inversion for the bicyclic products: the electronic energy is *below* the substrate while the free energy is slightly above, because the rigid bicyclic framework loses less entropy than the flexible substrate — a direct consequence of the strain/entropy trade in a [2.1.1] system. This is a further reason the observed outcome must be kinetic.

---

## 9. Stoichiometry and bookkeeping

* Every object in the network is C₂₃H₁₉F₂N, 45 atoms with hydrogens, charge 0, multiplicity 1: the substrate, both products, every intermediate and every transition state. The reaction is a set of **unimolecular isomerisations**; no reagent, catalyst, oxidant, base or leaving group is consumed or released (Δ*n* = 0 for every step).
* No electrons are added or removed at any point (`electron_reservoir`: none). The only "particle" that changes is the electronic state: the bicyclic route passes through an open-shell singlet (two unpaired electrons, ⟨S²⟩ ≈ 1.0), which returns to a closed-shell singlet in the product.
* Energy zero: the substrate global minimum, *E* = −1140.8942968617 Eh, *G* = −1140.5845775 Eh. Every ΔE and ΔG in this report is a difference from that single value at 298.15 K, computed as Δ*X* = (*X* − *X*₀) × 627.5094740631 kcal mol⁻¹ Eh⁻¹.
* Standard state: unimolecular steps, so no 1 atm → 1 M correction is required (it cancels exactly).

---

## 10. Execution and failure record

| what | job | outcome |
|---|---|---|
| RDKit structure build, common indexing, SMILES assertions | `job_c2630d6a` | success (first attempt `job_9a140db4` failed on an RDKit `Bad Conformer Id`; fixed with `useRandomCoords`) |
| CREST GFN2 conformer search, substrate / imine | `job_5088f328`, `job_5ca409cb` | success |
| DFT `Opt Freq` of six substrate conformers (eight jobs) | `job_eb788f4f`, `job_7f8ecf25`, `job_0635655d`, `job_2ec3504b`, `job_58f6fc7b`, `job_5b47ba50`, `job_a42d3262`, `job_f08371ee` | success; global min = CREST conf 1 |
| xTB scans (C2–C19, C2–C20, N–C cleavage) | `job_0b9da84f`, `job_968acb5d`, `job_49118f1b`, `job_a64dbb1d`, `job_b3c0178b`, `job_cdfa96d0`, `job_facdfb17` | success (used only to build guesses) |
| DFT RKS `OptTS` 5-*exo* | `job_0831859b` | converged, 1 imaginary (−445.4 cm⁻¹) |
| DFT BS-UKS `OptTS` 5-*exo* (first seed) | `job_4dff4651` | **failed** — wandered upward (+35 kcal, ⟨S²⟩ 0.67), cancelled |
| DFT BS-UKS relaxed scans of C2–C19 | `job_8df43554` | success, used to re-seed |
| DFT BS-UKS `OptTS` 5-*exo* (re-seeded) | `job_ace8d18f` | converged, 1 imaginary (−870.8 cm⁻¹) |
| BS/UKS stability single points at both 5-*exo* geometries | `job_7bf55622`, `job_84e54886` | success |
| BS-UKS `Opt Freq` INT1 / triplet | `job_51a2b5de`, `job_9c9daf77` | success |
| ORCA `%irc` on the aza-Cope saddle | `job_9d200810` | **abandoned** — ≈6 min per SCF, 4 IRC points in ≈3 h; replaced by Hessian-mode displacement |
| Hessian-mode displacement + quasi-IRC | `job_1177ee2f`, `job_857f7bdf`, `job_aeae1650`, `job_ca55443c`, `job_d64a7672` | success; connectivity validated both directions |
| DFT RKS `OptTS` aza-Cope [3,3] boat | `job_ef6efdd8` | converged, 1 imaginary (−395.1 cm⁻¹) |
| DFT BS-UKS `OptTS` C2–C20 stepwise | `job_c47802a3` | converged, 1 imaginary (−705.9 cm⁻¹) |
| DFT RKS `OptTS` chair [3,3] A / B | `job_ffc327b6`, `job_9afedd1e` | **not converged** (+35.7 / +45.5 kcal mol⁻¹ after ≥20 / ≥34 cycles), cancelled |
| GFN2 restricted scan of the C4–C20 closure | `job_16c82dae` | **failed to represent the diradical** (monotonic +33 kcal, no product) — superseded by the BS-UKS DFT scan |
| DFT BS-UKS relaxed scan C4–C20 closure | `job_ed9dddb9` | 18/21 points completed (to 1.90 Å), maximum passed, then cancelled; see §6.4 |
| Mode characterisation of the BS 5-*exo* saddle | `job_16b2b735` | success |
| Quasi-IRC re-optimisation, BS 5-*exo* minus side | `job_78c91838` | Opt converged to INT1; Freq stage cancelled (INT1 Freq already in `job_51a2b5de`) |
| Thermochemistry assembly / final numbers | `job_38a3f124`, `job_ff956126` | success (`outputs/execution_jobs/job_ff956126…/outputs/final_numbers.json`) |

Resource envelope (evaluator-controlled, per task): 48 CPU cores, 204 800 MiB, 0 GPU. Peak concurrent reservation during the runs was 40 cores / 132 GB (four simultaneous ORCA jobs); all jobs were run as managed jobs through the chemistry toolbox, none through a shell.

---

## 11. Limitations (summary)

Confirmed claims: TS-1 and TS-A are validated elementary saddles with single imaginary modes, correct connectivity to their stated neighbours, and electronic-state character consistent with the stated mechanism. INT1 is a characterised open-shell singlet minimum. The products are characterised minima whose connectivity matches the supplied SMILES.

Not established: the aza-Cope chair saddle (searches did not converge), an optimised saddle for the C4–C20 closure (estimated at ΔE ≈ 20.3 kcal mol⁻¹ from a constrained scan instead), larger-basis or multireference energetics, and any quantitative yield or selectivity outside the two-route kinetic model. The barrier values are DFT model free energies at 298.15 K in CPCM(toluene); they are not experimental activation free energies, and the extrapolation to the 80 °C preparative outcome assumes the two routes are the only productive channels and that the first irreversible step controls the product ratio.
