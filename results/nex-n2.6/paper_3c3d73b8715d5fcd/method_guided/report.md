# Rh(CO)2Cl-catalyzed cycloisomerization vs intramolecular [2+2] of an O-linked 1,7-allenene

**Case:** `case_04` · **Mode:** paper reproduction (method-guided) · **Date:** 2026-12-05

## 1. Question and scope

Substrate **S** (`C=CCOCC=C=C(C)C`, O-linked 1,7-allenene) reacts under the Rh carbonyl
chloride precursor **[Rh(CO)2Cl]2** in 1,4-dioxane to give two connectivities:

* **P1** `CC(C)=C1CC=COCC1` — cycloisomerization product (7-membered enol-ether ring);
* **P2** `CC(C)=C1C[C@H]2COC[C@@H]12` — intramolecular [2+2] product
  (bicyclo[3.2.0] framework, *cis* junction hydrogens at atom_ids 6 and 10; the
  mirror image is equally acceptable).

This work explains both connectivities from one computed catalytic network, identifies
the kinetically demanding step, compares the two product branches, and tests the
proposed initial event (oxidative cyclometalation, OCM) against C–H oxidative addition
and intramolecular nucleophilic attack. Carbonylation products and quantitative yields
are out of scope.

## 2. Models and conventions

| Layer | Setting |
|---|---|
| Geometry + thermochemistry (low) | B3LYP-D3(BJ)/def2-SVP (def2-ECP on Rh), RIJCOSX, TightSCF, gas phase, Opt+Freq (ORCA 6.1.1) |
| Electronic refinement (high) | B3LYP-D3(BJ)/def2-TZVP single points, gas phase, same geometries |
| Solvation | SMD(1,4-dioxane) single points at the low level, same geometries |
| Thermochemistry | ORCA quasi-RRHO (Grimme), T = 298.15 K, gas-phase reference p° = 1 atm |
| Standard state | RT·ln(C·RT/p°): +1.89 kcal/mol per solute (1 M); −0.93 kcal/mol for free CO (0.0085 M) |
| Energy formula | G_i = E_high,gas + (E_low,SMD − E_low,gas) + Gcorr_low(T) + RT·ln(C_i·RT/p°) |
| Common reference | ½[Rh(CO)2Cl]2 + S (each term with its own standard-state correction) |

All stationary points are neutral singlets. Minima have no imaginary frequency with
|ν| > 20 cm⁻¹; the validated transition state has exactly one. Every complex in the
computed network retains **two CO ligands** (verified from the geometries), so the
reported relative energies need no free-CO bookkeeping; the free-CO standard-state
term (−0.93 kcal/mol at 0.0085 M) is applied wherever a free CO enters the inventory
(only the CO-loss side branch).

**Label convention** (substrate carbons): C1=C2–C3–O4–C5–C6=C7=C8(–C9)(–C10); the
alkene is C1=C2, the allene is C6=C7=C8.

## 3. Stationary points (ΔG in kcal/mol vs ½[Rh(CO)2Cl]2 + S)

| State | Identity | ΔG | ΔH | key evidence |
|---|---|---|---|---|
| cplx_allene | η²(allene) π-complex, extended | −28.91 | −36.65 | Rh–C6 2.09, Rh–C7 2.17 Å |
| cplx_alkene | η²(alkene) π-complex | −25.01 | −32.81 | |
| **int1** | rhodacyclopentane (OCM product) | **−36.11** | −48.85 | C1–C7 1.537 Å (new σ bond); C6–C7 1.465 / C7–C8 1.396 Å (η³-allyl); resting state |
| int1_1co | CO-dissociated rhodacyclopentane | −29.03 | −30.18 | ΔG(CO loss) = +7.09 incl. free-CO standard state |
| int2 | Rh–H hydride (higher conformer) | −24.32 | −34.70 | |
| int2_low | Rh–H hydride (lowest conformer) | −29.86 | −40.75 | Rh–H 1.553 Å; C2=C3 1.343 Å |
| ts_rech | C–H reductive elimination TS | −23.38 | −34.36 | 1 imag mode (−729 cm⁻¹); IRC connects int2_low ↔ p1_cplx |
| ts_ocm | OCM TS (scan maximum) | −4.19 | — | C1–C7 = 2.10 Å |
| ts_recc | C–C reductive elimination TS (→P2, scan maximum) | −15.44 | — | C2–C6 = 2.20 Å |
| ts_betah | β-H elimination TS (→int2, scan maximum) | +1.48 | — | Rh–H = 1.99 Å (transferring C3–H); 2 CO retained |
| p1_cplx | P1·Rh(CO)2Cl product complex | −26.91 | −37.03 | C2=C3 1.341 Å; C6–C7 1.516 Å; C7=C8 1.358 Å |
| p2_cplx | P2·Rh(CO)2Cl product complex | −36.40 | −46.69 | C2–C6 1.592 Å (new bond); C1–C7 1.516 Å |

Identity checks (managed RDKit analysis of the DFT geometries): the computed S, P1 and
P2 all reproduce the supplied canonical SMILES, and the computed P2 is
`CC(C)=C1C[C@H]2COC[C@@H]12` with CIP (R,R) at atom_ids 6 and 10 — identical to the
supplied relative configuration; junction H–C6–C10–H dihedral −5.6°, H···H 2.52 Å
(*cis*). Heavy-atom mappings S→P1 and S→P2 conserve elements and reproduce the target
bond graphs (P1 gains only the C1–C7 bond; P2 gains C1–C7 and C2–C6).

## 4. Initial event: oxidative cyclometalation

Substrate coordination favors the allene-bound π-complex **cplx_allene** (−28.91) over
the alkene-bound isomer cplx_alkene (−25.01). From cplx_allene, oxidative
cyclometalation couples the alkene terminus C1 with the allene central carbon C7 over
**ts_ocm** (forming C1–C7 = 2.10 Å):

* **ΔG‡(OCM, forward) = +24.71 kcal/mol** from cplx_allene;
* the TS lies at ΔG = −4.19, i.e. **+31.92 kcal/mol above the resting state int1** —
  this is the price of re-forming int1 in every turnover (energy-span relevant, §7);
* the product **int1** (−36.11) contains the new C1–C7 σ bond (1.537 Å), an η³-allyl
  unit (C6–C7 1.465, C7–C8 1.396 Å) and both CO ligands; it is the deepest
  catalyst-containing minimum on the network → **catalyst resting state** (p2_cplx is
  within 0.3 kcal/mol).

CO dissociation from int1 is endergonic by **+7.09 kcal/mol** (int1_1co = −29.03 with
free CO at 0.0085 M), so the bis-carbonyl rhodacycle dominates the resting manifold.

## 5. Branch to P1 (cycloisomerization)

P1 requires a formal 1,3-H shift (C3 → C6) that is mediated by Rh in two steps:

1. **β-H elimination** from C3 to Rh over **ts_betah** (Rh–H = 1.99 Å at the maximum;
   both CO retained): **ΔG‡ = +37.60 kcal/mol from int1**. The H-transfer completes
   between 1.99 and 1.84 Å, giving the Rh–H hydride **int2_low** (−29.86; Rh–H
   1.553 Å; the new C2=C3 double bond at 1.343 Å). A direct C3–H stretch scan rises
   monotonically to +70.6 kcal/mol with no saddle point — C–H cleavage is only viable
   with simultaneous Rh–H formation. The CO-loss variant (scan from int1_1co,
   +30.38) totals **+37.47** from int1 — statistically identical, so CO loss opens no
   lower channel.
2. **C–H reductive elimination** of the hydride to C6 over the Hessian-validated
   **ts_rech** (one imaginary mode, −729 cm⁻¹; IRC connects int2_low ↔ p1_cplx):
   **ΔG‡ = +6.47 kcal/mol local** (+12.73 from int1), giving **p1_cplx** (−26.91) and
   after ligand exchange free P1.

Bond bookkeeping: S gains only the C1–C7 bond; C6 becomes sp³ (C6–C7 1.516 Å), the
ring double bonds are C2=C3 (1.341 Å) and the exocyclic C7=C8(CH3)2 (1.358 Å) — the
7-membered enol-ether ring of P1. **Net S → P1: ΔG = −24.30 kcal/mol** (exergonic).

## 6. Branch to P2 (intramolecular [2+2])

From int1, direct **C–C reductive elimination** between the two Rh-bound carbons C2
and C6 over **ts_recc** (forming C2–C6 = 2.20 Å): **ΔG‡ = +20.67 kcal/mol from
int1**. The scan endpoint relaxes onto the product complex **p2_cplx** (−36.40;
electronic endpoint check agrees within 3.6 kcal/mol), which after ligand exchange
releases P2.

Together with the OCM bond, the new bonds are exactly **C1–C7 and C2–C6** — the two
bonds of an intramolecular [2+2] cycloaddition, locked as the bicyclo[3.2.0] framework.
The suprafacial C–C reductive elimination places the newly formed junction hydrogens
(C2 and C6, atom_ids 6 and 10) on the same face: computed P2 is the supplied relative
isomer with CIP (R,R), junction H···H 2.52 Å, dihedral −5.6° (*cis*). **Net S → P2:
ΔG = −17.99 kcal/mol** (exergonic).

## 7. Kinetic comparison and rate-limiting step

Both branches diverge at the shared resting state int1, so the branching ratio is set
by the two local barriers (Curtin–Hammett-type):

| quantity | P1 branch | P2 branch |
|---|---|---|
| product-forming barrier from int1 | β-H elimination **+37.60** | C–C reductive elimination **+20.67** |
| energy-span turnover barrier of the full cycle | **+37.60** (TTS = ts_betah, TDI = int1) | **+32.21** (TTS = ts_ocm, TDI = p2_cplx/int1) |
| net reaction ΔG | −24.30 | −17.99 |

* **ΔΔG‡(P1 − P2) = +16.92 kcal/mol** → P2 is the kinetically favored product by
  ~10¹²:1 at 298 K. P1 remains a viable but kinetically demanding minority route.
* The single most kinetically demanding step of the entire network is the **β-H
  elimination (+37.60 kcal/mol)** — turnover-limiting for the P1 cycle.
* For the dominant P2 cycle, turnover is limited by the **re-formation of int1 via
  OCM** (energy span +32.21 kcal/mol from the resting manifold), since every turnover
  must climb back through ts_ocm.

## 8. Alternative initial mechanisms

* **C–H oxidative addition**: stretching the C3–H bond in the Rh complex gives a
  monotonically rising profile with no saddle point (+64.2 kcal/mol at the GFN2-xTB
  screening level; +70.6 kcal/mol in the DFT low-level scan), and a DFT OptTS search
  started from the C–H OA guess collapses back to the π-complex. Oxidative addition of
  a substrate C–H bond to Rh(I) is therefore inaccessible here.
* **Nucleophilic attack / metal-free cyclization**: scanning the intramolecular
  C1···C8 attack distance (8.2 → 2.2 Å) at the GFN2-xTB level rises monotonically to
  +15.6 kcal/mol with no saddle point (still rising at the shortest distance). Direct
  cyclization without prior Rh–C bond formation is not viable.

**OCM is the only viable initial C–C bond-forming event**, with a barrier (+24.71 from
the π-complex) comparable to the downstream product-forming steps and far below the
excluded alternatives.

## 9. Limitations and unresolved items

* ts_ocm, ts_recc and ts_betah are **relaxed-scan maxima** (bracketed at 0.14–0.20 Å
  coordinate resolution), not Hessian-validated saddle points; their barriers carry an
  estimated ±1–2 kcal/mol uncertainty. Hessian-based OptTS+Freq attempts for ts_ocm
  and ts_recc failed to converge (both slid into the int1′ regioisomer basin,
  +24.5 kcal/mol) and were discarded; the failed attempts are preserved as evidence.
  The one Hessian-validated TS (ts_rech) is IRC-connected to int2_low and p1_cplx.
* Substrate association, product release and dimer dissociation were not modeled with
  explicit barriers (assumed diffusion-controlled/barrierless).
* Only the lowest conformer of each intermediate was carried forward; conformational
  sampling beyond the lowest Rh–H and π-complex forms was not exhaustive.
* The computed selectivity (ΔΔG‡ = +16.9 favoring P2) refers to kinetic branching from
  the common resting state under the modeled conditions; experimental product ratios
  may be modified by reversible product release, catalyst speciation, or
  counterion/ligand effects outside the [Rh(CO)2Cl]2 model.
* Only one enantiomeric channel of the P2 branch was computed; the mirror image is
  degenerate (no chiral induction modeled).
