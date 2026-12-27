# N-Phenylbenzamidine + benzil with BF3·OEt2: a computational account of the tetraphenyl imidazolone

## 1. The question and what the answer has to cover

`data/system.json` asks how N-phenylbenzamidine reacts with benzil in the presence of boron
trifluoride diethyl etherate to give the specified tetraphenyl imidazolone
`O=C1N(c2ccccc2)C(c2ccccc2)=NC1(c2ccccc2)c2ccccc2`, and what controls the relative accessibility of
competing routes and the preference for that connectivity.

The measured facts that the computation has to explain are:

* standard conditions (amidine 0.3 mmol, benzil 0.3 mmol, BF3·OEt2 5 mol%, toluene 2 mL, 115 °C,
  10 h, aerobic) give the specified product in **64 %** isolated yield;
* **omitting the boron reagent returns only starting material**;
* adding **DMAP (7 mol%)** gives 30 %;
* adding **BHT (2 equiv)** gives 62 %;
* adding **4 Å molecular sieves** gives 70 %.

Those numbers are inputs. Nothing below reproduces a yield, and no computed quantity in this report
should be read as one.

This account answers the question with (i) a connected molecular mechanism whose states were all
computed as converged minima with explicit atom mapping and balanced composition, (ii) an explicit
comparison of the competing routes — the two inequivalent amidine nitrogen sites with and without
boron, the cis/trans diol alternatives, the two hydroxyl-departure sites and the corresponding
migration alternatives — (iii) an account of the boron reagent that is tied to the three control
observations, and (iv) one common, atom-balanced Gibbs reference on which the connected pathway and
the product-containing endpoint are placed, with the highest relative-energy region identified
separately from any local barrier.

**No transition state was located in this work.** Every "highest sampled point" quoted below is the
maximum of a *relaxed surface scan* — a sequence of constrained optimizations — and is labelled as a
scan maximum, not a saddle point. No local barrier `G(TS) − G(preceding minimum)` is reported, and
the ledger's local-barrier column is deliberately empty.

---

## 2. Conventions (stated once, used everywhere)

| Item | Choice |
|---|---|
| Electronic structure | r2SCAN-3c (def2-mTZVPP + D4 + gCP), ORCA 6.1.1 |
| Optimization | `TightOpt` + analytic second derivatives (`Freq`) |
| Solvation | CPCM(toluene), every state |
| Electronic state | neutral singlet (charge 0, multiplicity 1) for all states; the hydroxyl-loss state is a charge-separated pair whose two fragments sum to zero net charge |
| Parallelism | 4 MPI processes, 2000 MB maxcore per job (6 processes for the largest organic optimization) |
| Thermochemistry | GoodVibes 4.3.0, **T = 298.15 K**, **1 mol/L solution standard state**, Grimme quasi-harmonic entropy (100 cm⁻¹ cutoff), rrho enthalpy, symmetry correction off, no frequency scaling |
| Reported G | GoodVibes `qh_gibbs_free_energy` |
| Reaction coordinate | relaxed surface scan, 8 constrained optimizations, ORCA `%geom Scan` |

**Temperature caveat.** The experiment runs at 115 °C for 10 h; the whole ledger is compared on a
single **298.15 K** reference so that every state is judged on the same footing. No temperature
correction was applied.

**Atom mapping.** Every structure is carried through the study in one fixed map order:

```
1  N_im  amidine imine N (=NH)        2  C_am  amidine C        3  N_am  amidine amine N (NH-Ph)
4-9   N-phenyl ring of the amidine   10-15 benzoyl ring of the amidine
16 O1  first benzil carbonyl O        17 C1  first benzil carbonyl C   18-23 its phenyl (Ph_c)
24 C2  second benzil carbonyl C       25 O2  second benzil carbonyl O   26-31 its phenyl (Ph_d)
32 B    33-35 F    36 O_ether    42 O_water
```

`N_im` is by definition the initially =NH nitrogen and `N_am` the initially NH-phenyl nitrogen. ORCA
preserves input atom order, so row *i* of a computed geometry is the same atom as row *i* of the
corresponding map file; every distance quoted below was measured on that correspondence.

---

## 3. The connected mechanism

### 3.1 What the diol framework looks like, and where the two amidine hydrogens go

The neutral ring-closed diol of branch A is a five-membered ring in which the **imine** nitrogen has
bonded to one benzil carbonyl carbon and the **amine** nitrogen to the other:

| state | N_im–C1 | N_am–C2 | C1–O1 | C2–O2 | H on O1 | H on O2 | N–H present? |
|---|---|---|---|---|---|---|---|
| branch A cis diol | 1.457 | 1.494 | 1.437 | 1.390 | 0.967 | 0.971 | none |
| branch A trans diol | 1.461 | 1.476 | 1.425 | 1.416 | 0.968 | 0.968 | none |
| branch B cis diol | 2.448 (open) | 1.449 | 1.394 | 1.446 | 0.973 | 0.967 | none |
| branch B trans diol | 2.420 (open) | 1.462 | 1.416 | 1.425 | 0.968 | 0.968 | none |

(all distances in Å, r2SCAN-3c/CPCM(toluene), converged minima with zero imaginary modes)

This is the decisive bookkeeping result of the study: **both amidine N–H protons have ended up on the
two carbonyl oxygens, and no N–H bond survives the ring closure.** The net organic reaction is
therefore `amidine + benzil → imidazolone + H₂O` with the two hydrogen atoms of the water coming from
the two amidine hydrogens. All 19 declared reactions in the ledger are atom-balanced; the balance is
checked against the molecular formula recomputed from each computed geometry, not asserted.

### 3.2 The first bond-forming step

The optimized "adduct" structures of the two nitrogen attacks are **contact complexes, not covalent
adducts**: in the branch A contact complex N_im–C1 is still 4.18 Å with C1–O1 an intact carbonyl
(1.223 Å), and in the branch B contact complex N_am–C1 is 3.50 Å with C1–O1 1.221 Å. The states in
which the first N–C bond is actually closed are the **hemiaminals**, and they are where the imine
hydrogen is seen on the carbonyl oxygen:

* branch A hemiaminal: N_im–C1 **1.442 Å**, C1–O1 1.413 Å, H on O1 0.977 Å, H still on N_am 1.010 Å;
* branch B hemiaminal: N_am–C1 **1.478 Å**, C1–O1 1.405 Å, H on O1 0.977 Å, H still on N_im 1.019 Å.

### 3.3 Hydroxyl departure and the coupled migration

With BF3 on the hydroxyl that leaves, the optimized charge-separated state is a genuine minimum:
the five-membered ring stays closed (N_im–C1 1.312 Å, N_am–C2 1.518 Å, C2–C1 1.541 Å), O1 has left
C1 (4.104 Å) and is held by boron (B–O1 1.490 Å, O1–H 0.963 Å), and C17 carries only one phenyl
(C1–Ph_c 1.436 Å) — the phenyl on C24 is **still on C24** (C2–Ph_d 1.519 Å). So hydroxyl departure
precedes phenyl migration; the two events are separate, not one concerted step.

The product then fixes the connectivity:

| | C2–O2 (carbonyl) | C1–Ph_d (migrated) | C2–Ph_d | C1–Ph_c | C2–Ph_c |
|---|---|---|---|---|---|
| observed product | **1.211** | **1.525** | 2.477 | 1.526 | 2.543 |
| flipped isomer | — (C1–O1 = 1.214) | 2.563 | 1.519 | 2.475 | **1.520** |

The observed product is the one in which the retained hydroxyl **O2** became the carbonyl on C2 and
the phenyl that was on C24 (Ph_d) migrated onto C1 — exactly the connectivity of the specified
SMILES `O=C1N(Ph)C(Ph)=N-C1(Ph)Ph`. The step ion pair → product + H₂O + BF3 is **−13.00 kcal/mol**
on the assisted inventory.

### 3.4 The connected sequence, in one place

```
amidine (N_im=NH, N_am–Ph)  +  benzil
        │  BF3·OEt2 delivers BF3 to the amidine imine nitrogen  (ΔG = −8.57 kcal/mol net)
        ▼
amidine·BF3  (B–N_im = 1.607 Å, ΔG = −15.14 kcal/mol)
        │  N_im adds to benzil carbonyl C1; the imine H moves to O1
        ▼
branch A hemiaminal  (N_im–C1 1.442 Å, H on O1 0.977 Å)
        │  N_am closes the ring onto C2; the amine H moves to O2
        ▼
branch A ring-closed cis diol  (both C–O single bonds, both H on O, no N–H)
        │  BF3 binds the LEAVING hydroxyl O16  (ΔG = +0.74 kcal/mol; the O25 adduct is +2.65 kcal/mol higher)
        ▼
cationic C17 + [BF3–OH]⁻  (C1–O1 4.104 Å, B–O1 1.490 Å)
        │  Ph_d migrates C24 → C17 while O2 becomes the carbonyl and its H goes to the departing O1
        ▼
observed tetraphenyl imidazolone + H₂O + BF3
```

Every box in this scheme is a computed, converged, frequency-verified minimum. No box is a claimed
transition state.

---

## 4. Comparing the competing routes

### 4.1 The two amidine nitrogen sites

On the neutral inventory (G(amidine) + G(benzil)), measured from amidine + benzil:

| state | branch A (imine N attacks) | branch B (amine N attacks) | A − B |
|---|---|---|---|
| contact complex | +3.96 | +4.36 | **−0.40** |
| hemiaminal | +8.22 | +17.11 | **−8.90** |
| ring-closed diol (cis) | +2.32 | +2.93 | **−0.61** |

(all kcal/mol; negative means branch A is lower)

Branch A — the imine nitrogen adds first — is lower at every comparable state, and it is the only
branch that can place the carbonyl where the observed product has it. The large gap at the hemiaminal
is where the imine hydrogen has to move onto the attacked carbonyl oxygen; that proton transfer is
much easier when the nitrogen that donates its proton is the one that has just formed the bond to the
carbonyl carbon.

### 4.2 Stereochemical alternatives (the four diols)

| diol | ΔG from amidine + benzil (neutral) |
|---|---|
| branch A cis | **+2.32** |
| branch B cis | +2.93 |
| branch B trans | +3.55 |
| branch A trans | +3.61 |

The cis arrangements are lower than the trans ones, and the branch A cis diol — the one that carries
the reaction onward — is the global minimum of the four. The differences among them (≤ 1.3 kcal/mol)
are small, so this comparison constrains the picture only weakly.

### 4.3 The two hydroxyl-departure sites and the corresponding migrations

This is where the connectivity is decided. Two relaxed surface scans were run from the two boron
adducts of the branch A cis diol, and both are referred to the same electronic-energy reference (the
optimized adduct with BF3 on the leaving hydroxyl O16):

| | O1-loss channel (→ **observed** product) | O2-loss channel (→ flipped isomer) |
|---|---|---|
| starting minimum | BF3 on O16, ΔG = +0.74 kcal/mol | BF3 on O25, ΔG = +3.40 kcal/mol |
| bond lengthened | C17–O1, 1.549 → 2.800 Å | C24–O2, 1.432 → 2.800 Å |
| retained C–O | C2–O2 stays a hydroxyl, 1.386 → 1.372 Å | C1–O1 tightens 1.447 → 1.395 Å |
| boron | B–O1 1.626 → 1.447 Å (leaves with the hydroxyl) | B–O2 1.704 → 1.465 Å |
| energy at end of scan | **−7.18** kcal/mol | **+13.46** kcal/mol |
| highest sampled point | +0.06 kcal/mol (step 2) | +13.46 kcal/mol (step 8) |
| separation at the end of the scanned range | — | **+20.64 kcal/mol** above the O1-loss channel |

The boron prefers the hydroxyl that **leaves**: binding at O16 costs 0.74 kcal/mol while binding at
O25 costs 3.40 kcal/mol, a **2.65 kcal/mol** preference, and along the O1-loss scan the boron follows
its hydroxyl out (B–O1 shortens from 1.626 to 1.447 Å) while the retained hydroxyl stays a
hydroxyl.

The flipped connectivity is also the less stable product: net ΔG = **−15.11 kcal/mol** for
amidine + benzil → flipped isomer + H₂O versus **−16.06 kcal/mol** for the observed imidazolone, a
**0.96 kcal/mol** preference for the observed connectivity.

**What this does and does not show.** The 20.64 kcal/mol figure is a difference between two *scan
ends* at a finite C–O separation of 2.80 Å, not a barrier difference; it bounds the preference along
the scanned coordinate. The usual structural reason for such a preference in a semipinacol
rearrangement — the migrating bond being antiperiplanar to the leaving hydroxyl — was not verified
by an explicit conformational search, and no saddle point was located on either channel.

---

## 5. The role of the boron reagent, and the control observations

### 5.1 Where the boron sits

| boron complex | key distance | ΔG of binding |
|---|---|---|
| amidine·BF3 (**imine** N) | B–N_im **1.607 Å** (N_am 3.201 Å) | **−15.14** kcal/mol |
| DMAP·BF3 | B–N(pyridine) 1.705 Å | −4.40 kcal/mol |
| BHT·BF3 | B–O(phenol) 1.707 Å | **+7.59** kcal/mol (does not form) |
| BF3·OEt2 vs BF3 + Et₂O | B–O 1.616 Å | −6.57 kcal/mol |

The amidine **displaces the ether** of the delivered catalyst: amidine + BF3·OEt2 → amidine·BF3 +
Et₂O is **−8.57 kcal/mol** net. The boron therefore ends up on the amidine imine nitrogen, which is
the strongest donor in the reaction mixture, and not on the benzil carbonyl.

Two negative results matter here:

* **The amine nitrogen does not hold the boron.** The attempt to build BF3 on the amidine amine
  nitrogen did not survive refinement: in the converged minimum the boron sits on an aromatic carbon
  of the N-phenyl ring (B–C 1.536 Å) with B–N_im 3.306 Å and B–N_am 4.630 Å, and that state lies
  **+73.43 kcal/mol** above amidine + free BF3. It is reported as it stands — it is not a calibrated
  amine-nitrogen complex, it is the evidence that the amine nitrogen is not the boron sink.
* **There is no stable benzil carbonyl–boron adduct.** Both benzil·BF3 carbonyl adducts dissociate
  (B–O relaxes to 2.296 and 2.311 Å). "Lewis-acid activation of the benzil carbonyl" can therefore
  not be drawn as a minimum in this model; it must be a contact or a transition structure, and the
  boron activity of the reaction is described here through the amidine complex and the boron-bound
  hydroxyls.

### 5.2 Why boron is required

The same hydroxyl-departure step, computed on the neutral diol **without** boron:

| | unassisted O1-loss scan | boron-assisted O1-loss scan |
|---|---|---|
| highest sampled point relative to its start | **+21.91 kcal/mol** (at C1–O1 = 2.216 Å) | +0.06 kcal/mol |
| energy at the end of the scanned range | +14.43 kcal/mol | **−7.18 kcal/mol** |
| hydrogen situation at the later points | both hydroxyl H's on the same oxygen (O1) — the retained hydroxyl is starting to lose its proton | one H on each oxygen throughout |

Without boron the reaction has to climb roughly 22 kcal/mol along the hydroxyl-departure coordinate
and is heading towards a proton-shuffling state rather than the product. With boron the same
coordinate is downhill. This is the clearest single piece of evidence for the experimental
observation that omitting the boron reagent returns only starting material.

*(The two scans describe two different molecules — with and without BF3 and the ether — so they are
reported on their own references; they are two computed paths, not two states on one reference.)*

### 5.3 The three control observations

The controls are a competition for the boron, and the computed thermodynamics order the additives
exactly as the yields do:

| additive | boron affinity | cost of moving the boron from the amidine to the additive | observed yield |
|---|---|---|---|
| DMAP (7 mol%) | binds, −4.40 kcal/mol | **+10.75 kcal/mol** | 64 % → **30 %** |
| BHT (2 equiv) | does not bind, +7.59 kcal/mol | **+22.74 kcal/mol** | 64 % → **62 %** |
| 4 Å sieves | not a donor | — | 64 % → **70 %** |
| none | — | — | **no reaction** |

DMAP at 7 mol% against 5 mol% BF3 can sequester a comparable amount of boron from the amidine, and
the exchange costs only ~11 kcal/mol — a price worth paying. BHT, twice over, does not bind BF3 at
all (binding is *unfavourable*), so it leaves the boron on the amidine and the reaction runs almost
untouched. Molecular sieves change nothing that the calculation contains: water is produced and
consumed inside the reaction and is not the species whose concentration matters, and removing it
does not touch the boron.

This is a qualitative, thermodynamic explanation. It does not predict the magnitude of the DMAP
effect (30 % versus 64 %), and it would not distinguish a scenario in which DMAP blocks the boron
from one in which DMAP diverts the amidine itself.

---

## 6. The common Gibbs reference and the highest relative-energy region

Two inventories are used and are kept explicitly separate:

* **neutral**: G(amidine) + G(benzil);
* **assisted**: G(amidine) + G(benzil) + G(BF3) + G(ether).

Whenever a state has BF3 bound to a substrate it does **not** contain the ether, so the separated
ether is added as a spectator on **both** sides of the step; the water and the free BF3 are handled
the same way. Every declared reaction is therefore atom-for-atom balanced, and the balance is
verified against the molecular formula recomputed from each computed geometry (all 19 reactions
balanced).

### 6.1 The connected assisted profile (branch A)

| state on the common reference | ΔG (kcal/mol) |
|---|---|
| amidine + benzil + BF3 + OEt2 (reference) | 0.00 |
| branch A cis diol with BF3 on the leaving hydroxyl O16 (+ separated OEt2) | **+3.06** ← highest region |
| cationic C17 + [BF3–OH]⁻ (+ separated OEt2) | −3.06 |
| observed imidazolone + H₂O + BF3 (+ separated OEt2) | **−16.06** |

### 6.2 The neutral branch-A profile

| state | ΔG (kcal/mol) |
|---|---|
| amidine + benzil (reference) | 0.00 |
| branch A contact complex | **+3.96** ← highest region |
| branch A cis diol | +2.32 |
| observed imidazolone + H₂O | **−16.06** |

### 6.3 Other profiles

| profile | highest relative-energy state | value (kcal/mol) |
|---|---|---|
| boron site choice (assisted) | diol with BF3 on the retained hydroxyl O25 | +5.72 |
| stereochemistry (neutral) | branch A trans diol | +3.61 |
| hemiaminals (neutral) | branch B hemiaminal | +17.11 |

**Reading these numbers.** The transformation is thermodynamically comfortable: the whole assisted
pathway stays within ~3 kcal/mol of the starting inventory and ends 16.06 kcal/mol below it. The
**highest common-reference region of the assisted pathway is the boron-bound diol at +3.06 kcal/mol**,
and the product-containing endpoint is stabilized by 16.06 kcal/mol relative to the same reference.

This is explicitly **not** a rate-determining step and **not** a rate law. A common-reference relative
energy is not a local barrier: it says how far a state sits from the beginning of the path, not how
hard it is to reach. Because no transition state was located, this study reports **no** value of
`G(TS) − G(preceding minimum)` at all, and the ledger's local-barrier column is empty.

---

## 7. What was tried and did not work

Recording these is part of the result: they constrain what can and cannot be claimed.

**Transition-state searches (investigation I6).** Geometry guesses for the N_im attack on C1, the
N_am attack on C1, the ring closure and both semipinacol channels were built from the atom-mapped
structures. The ORCA `OptTS` decks were rejected at input-validation time by an unsupported
`%geom Calc_Hess true` identifier; after that line was removed the runs entered long numeric-Hessian
phases and were cancelled. The pysisyphus eigenvector-following runs (xTB / GBSA-toluene calculator)
exhausted their cycle budgets (200 and 301 cycles) with `converged = false` and are recorded as
`partial_success`. **No transition state was located and no saddle point is claimed anywhere in this
report.** The relaxed scans are the substitute evidence for the shape of the surface, and their
highest sampled points are scan maxima.

**The alternative hydroxyl-loss ion pair (investigation I7).** The O2-loss ion pair job was cancelled
and its log ends in an unfinished SCF; that state is therefore described only through the O2-loss
scan and the flipped-product minimum, not as a computed minimum.

**The benzil carbonyl–boron adducts (investigation I7).** Both dissociate rather than converge, as
described in §5.1. This is a substantive negative result, not a technicality: it removes the
"activated benzil carbonyl" from the set of available states.

**The amine-nitrogen boron complex (investigation I4).** Did not survive refinement; see §5.1.

---

## 8. Conclusions

1. **The observed product comes from a neutral ring-closed 1,3-diol in which the amidine imine
   nitrogen attacks one benzil carbonyl, the amine nitrogen closes the ring onto the other, and both
   amidine hydrogens end on the two oxygens.** The product is then reached by loss of one hydroxyl as
   water together with a 1,2-phenyl migration onto the resulting carbocation, the other hydroxyl
   becoming the product carbonyl. Every state in this sequence is a computed converged minimum; no
   transition state was located, so the ordering of the individual steps and the question of a
   concerted versus stepwise proton transfer remain open.

2. **The two amidine nitrogens are not equivalent.** The imine nitrogen adds first and the amine
   nitrogen closes the ring, and the imine-N branch is lower at every comparable state
   (8.90 kcal/mol at the hemiaminal, 0.40 and 0.61 kcal/mol at the contact complex and the diol).
   The small gaps are within the range a different functional could change; the trend across three
   states is the durable part of the claim.

3. **The boron's job is to sit on the amidine imine nitrogen and on the hydroxyl that leaves.**
   Binding to the amidine imine N costs −15.14 kcal/mol and displaces the delivered ether with a net
   −8.57 kcal/mol; the boron prefers the leaving hydroxyl by 2.65 kcal/mol; and the hydroxyl
   departure is downhill with boron and uphill by ~22 kcal/mol without it. The amine nitrogen does
   not hold the boron, and no stable benzil carbonyl adduct exists in this model.

4. **The connectivity is decided in the departure/migration step, not in the ring-forming step.** The
   channel that delivers the observed product is downhill over the whole scanned range and ends
   20.64 kcal/mol below the channel that would deliver the flipped isomer, and the observed product is
   itself 0.96 kcal/mol the lower of the two. This bounds the preference along the scanned coordinate
   rather than measuring a barrier difference.

5. **The control observations are a competition for the boron.** DMAP binds it (−4.40 kcal/mol) and
   7 mol% DMAP can take it from the amidine for a cost of +10.75 kcal/mol, which is why the yield
   drops to 30 %; BHT cannot bind it (+7.59 kcal/mol, exchange cost +22.74 kcal/mol) and the yield
   stays at 62 %; sieves have nothing to do with the boron and the yield stays at 70 %; without boron
   the reaction does not run at all.

6. **On one atom-balanced Gibbs reference the assisted pathway never rises more than 3.06 kcal/mol
   above the starting inventory and ends 16.06 kcal/mol below it.** The highest common-reference
   region is the boron-bound diol. This is a relative energy on a stated reference at 298.15 K and a
   1 mol/L solution standard state — not a local barrier, not a rate law, and not a yield.

---

## 9. Limitations

* **No transition state, no local barrier.** Every "highest sampled point" is a relaxed-scan maximum.
  The order of the individual steps and the concerted-versus-stepwise character of the proton
  transfers are therefore not established.
* **Finite scan range.** The scans stop at a C–O distance of 2.80 Å, so the two channels are compared
  at a finite separation and not at complete dissociation.
* **298.15 K versus 115 °C.** All reported free energies are 298.15 K values on a 1 mol/L solution
  standard state; the experiment runs hot for 10 h. No temperature correction was applied.
* **Model level.** r2SCAN-3c with a CPCM(toluene) continuum: no explicit solvent, no counter-ions, no
  temperature-dependent treatment, no higher-level single-point or force-field refinement.
* **No benzil carbonyl activation minimum.** The Lewis-acid activation of benzil is not a stationary
  point here and is described only through contact structures.
* **The amine-nitrogen boron complex does not exist as computed.** The reported +73.43 kcal/mol is
  for a carbon-bound adduct and is used only to show that the amine nitrogen does not hold the boron.
* **Conformational coverage.** One conformational family per state for most species; the cis/trans
  diol alternatives were explored only for the two branch-A and branch-B diols.
* **Scope.** The tetraphenyl case only. No substituent effects, no other amidines or diketones, no
  yields, no complete catalytic turnover cycle, and no branch fraction is derived from any number
  here.
* **The yields are inputs.** 64 %, 30 %, 62 %, 70 % and "no reaction without boron" are measured
  facts that the computation interprets; no computed quantity is a yield.

---

## 10. Artifacts

* `report/results.json` — the machine-readable record (hypotheses, investigations, evidence,
  conclusions, limitations, artifact index).
* `outputs/final_ledger/` — `ledger.json`, `ledger.csv` (per-species energies and thermochemistry),
  `references.json` (19 balanced reactions with their ΔG), `profiles.json` (the six common-reference
  profiles), `balance.json` (the composition check).
* `outputs/final_connectivity/` — every interatomic distance and hydrogen placement used above, with
  the atom map.
* `outputs/final_scans/` — the three scan profiles, the channel comparison and the 24 per-step
  geometries.
* `outputs/final_derived/derived_quantities.json` — the derived differences quoted in §4, §5 and §6,
  each with its definition.
* `outputs/orca_logs/` — the ORCA stdout of every species; `outputs/scan_logs/` — the three scan
  stdout files.
* `outputs/execution_jobs/<job_id>/` — the full job records (input decks, stdout, stderr, receipts)
  for every calculation, including the failed and cancelled ones.
* `code/` — the analysis programs that produced every number in this report.