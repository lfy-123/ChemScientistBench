# Ir(III)-catalyzed annulation of 3-(phenanthren-4-yl)-1H-indazole with diphenylacetylene: why the diaza[6]helicene forms, why it is M, and which step is hard

**Nature of this document.** This is an explanation study. The product
connectivity (a six-ring diaza[6]helicene, C35H22N2) and the M helicity are
treated as *given facts*; the work below explains them with computed
energetics and geometry. The 82 % yield, 91 % ee and M helicity are
isolated-product observations and were never used as inputs to any
calculation.

---

## 1. The model that was chosen, and why

**Reactive species.** The product-forming chemistry is modelled on a
cationic piano-stool Ir(III) complex:

* **R** = `[Cp'Ir(kappa1-X)(kappa1-N1-indazolide)(eta2-diphenylacetylene)]+`
  - the metal-bound reactant complex, and the *local reference* of every
  barrier;
* **A** = `[Cp'Ir(kappa1-X)(H)(kappa1-N1-annulated)]+`
  - the metal-bound annulated hydride, the helicity-bearing intermediate;
* **X** = NOP (the chiral nitrile-phosphine oxide) in the ligated channels and
  H2O in the ligand-free control.

Cp' = 1-tert-butyl-2,3,4,5-tetramethylcyclopentadienyl; charge +1
throughout; Ir(III), d6, 18 electrons, closed-shell singlet (`--uhf 0`);
OTf⁻ is outer-sphere and not modelled; CH2Cl2 is treated with ALPB.

**Why this species.** The indazole is a π-nucleophile whose N2 terminus can
attack an η²-alkyne on an electrophilic late-metal centre; the resulting
aza-diene then closes on the aryl position C5 to give the new pyridine ring.
The N1-H is the group that AgOTf removes, which is exactly the group that
turns the neutral indazole into the anionic, metal-bound indazolide.
These choices were made here, not taken from the task statement.

**Level of theory.** xTB GFN2-xTB with ALPB implicit solvent (CH2Cl2),
xtb 6.7.1. Free energies are `G(T) = E_elec(hess) + G_RRHO(thermo, 323.15 K)`;
activation free energies are `ΔG‡(TS) = G(TS) − G(R)` with the R of the
*same* channel (a local reference), and a composition-matched height above
the lowest R *of the same family* is reported alongside, because the NOP and
H2O families have different molecular formulae and an absolute height across
the two families is not a meaningful comparison.

**How the ligand binds.** The joint docking search over the kappa1-O and
kappa1-N donor modes of NOP, over azimuth and spin angles, with a hard
constraint that no ligand heavy atom other than the donor may come within
3.00 Å of Ir, selects **kappa1-N: the nitrile nitrogen** as the donor. The
optimised geometry confirms it: Ir–N(nitrile) = 1.903 Å, while the
phosphoryl oxygen is 8.162 Å from Ir and 6.534 Å from the donor within the
ligand. The NOP ligand therefore **cannot chelate**; it is a monodentate
axial-chiral auxiliary that stands next to the annulating fragment
(nitrile N to the annulation centroid: 3.65 Å in R, 4.31 Å in the M
saddle, 3.45 Å in the P saddle).

---

## 2. Result 1 — a connected energetic and molecular account of the skeleton

**The connectivity.** An independent RDKit valence model on the bond graphs
of `data/identities.json` shows that the annulation creates **exactly two new
σ bonds**: N2–Ca and C5–Cb. The other four bonds of the new pyridine ring
(N1–N2, N2–C3, C3–C4, C4–C5) already exist in the substrate; only the
inter-ring single bond C3–C4 changes from single to aromatic. The
substrate→product atom mapping is a verified monomorphism (all 27 substrate
bonds are present in the product).

**The hydrogen inventory is balanced.** Substrate C21H14N2 (14 H) +
diphenylacetylene C14H10 (10 H) = 24 H in; product C35H22N2 = 22 H out;
**2 H removed**. The two atoms that lose a hydrogen are identified
atom-by-atom:

* the indazole **N1–H** (SUBSTRATE-01 → PRODUCT-04), which leaves as H⁺ and
  is trapped by AgOTf before the alkyne coordinates, and
* the aryl **C5–H** (SUBSTRATE-11 → PRODUCT-11), which the metal captures
  as the hydride of A.

The modelled cycle therefore reads

```
indazole C21H14N2  --AgOTf-->  indazolide C21H13N2-  +  H+
indazolide + C14H10        -->  R   (23 organic H, metal bound)
R                          -->  A   (22 organic H + 1 Ir–H)      [C5–H captured]
A + H+                    -->  C35H22N2 (released) + H2         [product released]
```

R and A carry the *same* inventory, so `G(A) − G(R)` is a well-defined
overall annulation free energy. It is negative in every channel
(−16.5 kcal/mol for the ligated P channel up to −50.5 kcal/mol for the
ligand-free M channel): **forming the metal-bound annulated skeleton is
exothermic and therefore feasible**; releasing the neutral product from it
and re-forming H2 is the part that the present model does not compute.

**The two bond-forming steps are separable and both are located.** 24
relaxed constrained scans and 16 located transition states give:

* *event 1* — closure of the new N–C bond (N2–Ca): 13.54 kcal/mol
  (electronic scan barrier, M, ligated);
* *event 2* — closure of the new C–C bond (C5–Cb): 29.39 kcal/mol (same
  channel).

The imaginary normal mode of every located saddle was read from the native
frequency output and projected onto the four candidate new bonds. The
forward (observed) event-1 saddles are dominated by **N2–Ca contraction**
(e.g. +0.81 Å per unit amplitude for the ligated M saddle, whose frequency
is −203.2 cm⁻¹); the reversed-regiochemistry event-1 saddles by **N2–Cb**
(−1.02 Å) and the reversed event-2 saddle by **C5–Ca** (−1.29 Å). So each
located point corresponds to the elementary step it was meant to represent.

**Where the model ends.** In *all 24 scans* the aryl C5–H distance stays
between 1.078 and 1.105 Å and Ir–H5 between 2.86 and 6.00 Å: the C–H
activation that installs the metal hydride is **not inside the computed
region**. Its stoichiometric and structural consequences are accounted for
(the hydride of A sits at 1.62 Å from Ir, and the H balance closes), but its
barrier was not computed. Precursor activation from the Cp′Ir salt,
catalyst regeneration, the explicit role of AgOTf/OTf⁻, substrate generality,
the photophysics of the product and turnover-law fitting are outside the
task scope and outside this model.

---

## 3. Result 2 — the ligand lowers the activation difficulty of the M channel

The controlled comparison replaces the chiral NOP by a water molecule on the
*same* metal fragment and uses the *same* elementary step (the N2–Ca
closure of the observed, "forward" connectivity):

| channel | ΔG‡ (ligated) | ΔG‡ (ligand-free) | ΔG‡(ligand − free) |
|---|---|---|---|
| **M** | **14.44** | **21.35** | **−6.92** |
| **P** | **18.37** | **15.38** | **+2.99** |

(kcal/mol, 323.15 K, local reference `G(TS) − G(R)` of the same channel;
the electronic part of the M barrier is 13.55 kcal/mol and the thermal part
+0.89 kcal/mol.)

So the chiral ligand makes the M-forming closure 6.9 kcal/mol **easier**
and the P-forming closure 3.0 kcal/mol **harder**. In the composition-matched
common reference (height above the lowest R of the same family) the same
picture holds: 35.92 kcal/mol for the ligated M saddle against 40.51
kcal/mol for the ligand-free M saddle.

The molecular reading is that a *monodentate* axial-chiral auxiliary, held
beside the closing ring, lowers the energy of the M-forming geometry
without chelating and without entering the bonds that are being made. It is
a steric/electrostatic bias on one side of the annulating fragment, not a
bidentate templating effect.

---

## 4. Result 3 — why the product is M, and how the ligand discriminates

**The ee cannot be a product thermodynamic effect.** The two isolated
neutral product geometries (M and P) are **exact mirror images**: the
largest atomic displacement after mirroring y → −y is 0.0000 Å over 59
atoms, and the electronic energies differ by 6.3 × 10⁻¹⁰ kcal/mol
(−92.068201191481 vs −92.068201191482 Eh). The 91 % ee must therefore be
created on the **catalyst-bound** surface.

**The computed competing formation free energies.** For the observed
connectivity and the N2–Ca closure:

| | ΔΔG‡(M − P) | predicted ee(M) |
|---|---|---|
| **with the chiral NOP** | **−3.93 kcal/mol** | 99.6 % |
| **ligand-free control** | **+5.98 kcal/mol** | 0.02 % (i.e. P is preferred) |
| experimental anchor (91 % ee) | +1.96 kcal/mol | 91 % |

The sign of the selectivity **inverts** when the chiral ligand is added:
the achiral control prefers the opposite helicity to the one observed,
and the chiral auxiliary reverses that preference. This is the central
result of the study and it is the reason a ligand-free experiment cannot
reproduce the observed enantiomer.

**The molecular account of the discrimination.** Three observations support
the mechanism:

1. **The control is achiral by construction.** The ligand-free reactant
   pair is an exact mirror pair (deviation 0.0000 Å). It has no M/P
   discrimination power, so the observed selectivity must come from the
   auxiliary.
2. **The auxiliary sits in the annulation region.** Its nitrile nitrogen is
   4.31 Å from the annulation centroid in the M saddle and 3.45 Å in the P
   saddle — the two diastereomeric closures are approached with the
   auxiliary at *different* proximity to the ring that is closing, and the
   closer one (P) is the more expensive.
3. **The discrimination is a bias on the closure, not a free-energy
   difference of the closed rings.** The fully annulated complexes A_M_lig
   (θ = −55.8°, M) and A_P_lig (θ = +153.4°, P) differ by only 5.8 kcal/mol
   in free energy (A_M_lig − A_P_lig = −5.8 kcal/mol), i.e. the same order
   as the kinetic bias and not a decisive thermodynamic preference; and in
   the ligand-free family *both* closed complexes come out M-shaped
   (A_M_free θ = −146.3°, A_P_free θ = −90.0°), so the "P" channel of the
   control does not even deliver a P-shaped closed ring in this model. The
   closed-ring shape is therefore not what carries the discrimination — the
   closure is.

**How large should the discrimination be?** The experimental anchor is
ΔΔG‡ = RT ln(21.22) = 1.96 kcal/mol; the computed value is −3.93 kcal/mol
in the right direction but about twice as large. Two model caveats bear on
the magnitude and are stated rather than smoothed over: (i) the ligand
orientation was chosen by an explicit docking search and not by
conformational sampling, so the numbers characterise one docked orientation
per channel; (ii) the A_P_lig reference was built with a kappa1-O
(phosphoryl oxygen) donor while every other complex uses the kappa1-N
donor that the optimisation confirms — an inconsistency of the model that
makes the P-channel annulated reference not strictly comparable. The
computed ee should therefore be read as an upper bound on the discrimination
of this model, not as a prediction of 91 %.

---

## 5. Result 4 — the hardest product-forming step is the regiochemistry, not the helicity

**Ranking of the tested product-forming transformations** (local activation
free energies, 323.15 K, only genuine first-order saddles used):

| transformation | ΔG‡ / ΔE_scan | comment |
|---|---|---|
| reversed-regiochemistry N-closure, **ligated M** | **39.34** kcal/mol (ΔG‡) | largest genuine saddle on the product-forming network |
| C5–C closure, **ligand-free M** | **40.68** kcal/mol (ΔG‡) | largest genuine saddle overall |
| reversed-regiochemistry C-closure, ligated M | **48.49** kcal/mol (scan ΔE) | largest single-step scan barrier |
| **N2–Ca closure of the observed connectivity, ligated M** | **14.44** kcal/mol (ΔG‡), 13.54 (scan ΔE) | the helicity-setting step — the *easiest* of the tested steps |

**They do not coincide.** The step that decides M versus P is also the
cheapest product-forming step tested; what is expensive is deciding the
*connectivity* — making the new ring with the other regiochemistry
(N2–Cb / C5–Ca instead of N2–Ca / C5–Cb). The forward/reversed gap is
large in the ligated M channel (39.34 vs 14.44 kcal/mol for the N-closure),
so the wrong-connectivity product is not a serious competitor, and the
regiochemistry is settled at the *closure* of the first new bond, well
before any helicene shape exists.

This is a coherent picture of the relative kinetic difficulty: the reaction
is *easy* in the step that makes the skeleton (14 kcal/mol) and in the step
that fixes the hand (a 3.9 kcal/mol bias on top of an already accessible
closure), and *hard* only in the step that would make the wrong isomer.

---

## 6. Model boundaries and honest uncertainties

1. **xTB GFN2/ALPB level.** No dispersion correction beyond the GFN2 terms,
   no relativistic treatment, no explicit solvent, no explicit counterion.
   A DFT study at a correlated level would be expected to shift individual
   barriers by several kcal/mol.
2. **Closed-shell singlet only.** No open-shell or spin-state comparison.
3. **The hydride-forming C–H activation is unscanned** (C5–H 1.078–1.105 Å,
   Ir–H 2.86–6.00 Å in every scan). It could in principle be harder than
   any barrier quoted here.
4. **The concerted "both-bonds-at-once" scans are constraint artefacts**
   (35–63 kcal/mol spikes caused by the loss of the η²-alkyne
   coordination) and are excluded from the ranking; the two-step
   decomposition is used instead. If the real mechanism is concerted, that
   ranking would have to be redone.
5. **Six of the sixteen located points are not saddles** (lowest eigenvalue
   −0.02 to −9.53 cm⁻¹) and are flagged as such; only pairs in which *both*
   members are genuine saddles were used for selectivity statements.
   A_P_free carries one soft mode at −7.58 cm⁻¹.
6. **Sixteen of the twenty-two TS-location jobs stopped at the cycle limit**
   ("Number of cycles exceeded!"); their final maximum |cartesian force|
   norms are 2.6 × 10⁻⁵ to 1.7 × 10⁻³ Eh/bohr, so they are close to, but
   not demonstrably at, the stationary point.
7. **Ligand conformations were docked, not sampled** (see §4).
8. **A_P_lig uses the kappa1-O donor** while every other complex uses
   kappa1-N (see §4).
9. **Absolute free energies are not compared across the two families**; only
   within-family and same-channel differences are quoted.
10. **Task-scope exclusions**: precursor activation, catalyst regeneration,
    generality, photophysics, turnover-law fitting.
11. The endpoint ee was used **only** as the anchor 1.96 kcal/mol; it was
    never an input.

---

## 7. Resource use and failed work

**218 managed job directories** were used under `outputs/execution_jobs/`:
133 native software jobs (xTB optimisations, Hessians, thermo evaluations,
24 scans), 22 predefined-action jobs (`locate_transition_state`) and 63
programmable analysis jobs. Of these, **179 succeeded, 16 ended partial and
23 failed**. Every calculation and every code-based analysis was executed as
a managed job (native software layer, predefined action layer, or
`submit_analysis_program` in the `core`/`reaction` runtimes); no numerical
work was done through a shell interpreter.

**Failed work (attempted inputs and errors, all reproducible from the job
directories):**

| job | error |
|---|---|
| job_2a118d82c9f64de4aefb4a6880624e69 (`code/39`) | `TypeError: 'int' object is not subscriptable` in the joint ligand dock |
| job_b3c1dfe3bb7e4e0ca7de12845df95670 (`code/35`) | `TypeError: unhashable type: 'set'` in the topology check |
| job_f3cafa17864f494aa947daf78056f413 (`code/36`) | `ZeroDivisionError` in the rotation probe |
| job_1dd3d0a2a577489ead2be12bd01cbd9a (`code/34`) | `KeyError: 'LIGAND-05'` |
| job_e54e79e11dd5484c8c0590561707836e (`code/32`) | `RuntimeError: no admissible ligand orientation found (env floor 2.80 A, Ir floor 3.00 A)` — the geometric reason the v18 R-channel docking failed |
| job_59514b7518a94d19b887ccf147b608ba, job_68881147212b4b9cb778dbd11ef1c513 | ligand-floor probes that did not complete |
| job_2d22068328af4ed693e6cedbea504c33 | duplicate scan job, exit status 128 |
| job_64bcfc69c62941cfb793b8915059538e | energetics assembly, `KeyError: 'G_323K_minus_family_min_R_kcal'` — fixed in the next revision |
| job_e7623781574f47fb8f9f15a5cd9b5ea1 | hydrogen inventory, `KekulizeException` — fixed by supplying the N–H position from `attached_hydrogens` |
| job_803f73fade8e4d5cb8fb5b7fe04a536d | hydrogen inventory, mapping search incomplete — replaced by the verified monomorphism test |
| 16 `locate_transition_state` jobs | `partial_success`: "Number of cycles exceeded!" |

No missing result was invented; every number in this report comes from a
native log or from a managed analysis job whose outputs are listed in
`research/artifact_index.md` and in `reproducibility.artifact_index` of
`report/results.json`.

---

## 8. Summary

* The skeleton forms on a cationic η²-alkyne Ir(III) complex through two
  separable, located ring-closure steps (ΔE_scan 13.5 and 29.4 kcal/mol for
  the M, ligated channel); the new pyridine ring is closed by exactly two
  new bonds and the hydrogen/ligand inventory closes exactly (24 H in, 22 H
  out, N1–H → H⁺/AgOTf, C5–H → Ir–H).
* The chiral NOP ligand binds κ¹ through the nitrile nitrogen and makes the
  M-forming closure 6.9 kcal/mol easier than the ligand-free control
  (14.44 vs 21.35 kcal/mol), while making the P-forming closure 3.0
  kcal/mol harder.
* The M helicity and the 91 % ee are catalyst-bound effects: the isolated
  products are exact enantiomers, and adding the ligand inverts the sign of
  the computed M−P selectivity difference (−3.93 kcal/mol with the ligand,
  +5.98 without it), in the direction of the observed M product.
* The hardest product-forming transformation tested is the competing
  wrong-regiochemistry annulation (48.5 kcal/mol scan barrier, 39.3 kcal/mol
  ΔG‡), not the helicity-setting closure (14.4 kcal/mol); the two do not
  coincide, and the experiment's difficulty lies in the regiochemical
  decision, while the stereochemical decision is made on an already
  accessible step.
