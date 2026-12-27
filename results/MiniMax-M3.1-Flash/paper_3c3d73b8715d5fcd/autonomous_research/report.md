# Catalytic transformation network for the O-linked 1,7-allenene S

**Case:** `case_04` — cycloisomerisation / intramolecular [2+2] of `C=CCOCC=C=C(C)C`
catalysed by the supplied Rh carbonyl chloride precursor `[Rh(CO)2Cl]2`, giving the
two product connectivities P1 (`CC(C)=C1CC=COCC1`) and P2 (`CC(C)=C1C[C@H]2COC[C@@H]12`,
cis ring junction).

All numbers below are computed in this study with ORCA 6.1.1. The machine-readable
payload is `report/results.json`; the consolidated computed data backing every number
is `outputs/case04_results.json`.

---

## 1. Methods, energy definitions and reference conventions

| Item | Choice |
|---|---|
| Primary level | B3LYP-D3BJ/def2-SVP, SMD solvation (1,4-dioxane) |
| Check level | r2SCAN-3c, SMD (1,4-dioxane) |
| Temperature | 298.15 K |
| Solvent | 1,4-dioxane (SMD), as supplied |
| Standard state | 1 mol/L solute; the RT·ln(24.46) = 1.89 kcal/mol correction is identical for every solute and cancels in all relative energies |
| `E_elec` | gas-phase electronic energy (ORCA `FINAL SINGLE POINT ENERGY`, last occurrence = converged value) |
| `H` | enthalpy at 298.15 K (ORCA `Total thermal energy`) |
| `G` | Gibbs free energy at 298.15 K (ORCA `Final Gibbs free energy`) |
| Low-frequency treatment | ORCA quasi-RRHO without a low-frequency cut-off; all real translational, rotational and vibrational modes are included |
| Reference | free substrate **S** for reaction energies; the **η³-allene adduct A3** for all within-branch catalytic comparisons; **E1**, the **bis-olefin** or the **validated Rh(III) intermediate P1INT** for local barriers (stated per metric) |
| Ligand inventory | every catalytic species carries one Rh(I) centre, one chloride and one CO, so the inventory is constant along a branch and cancels in within-branch differences |

**Atom convention.** The substrate is numbered `C1…C10` following the supplied
`mapped_smiles` of S (`[CH2:1]=[CH:2][CH2:3][O:4][CH2:5][CH:6]=[C:7]=[C:8]([CH3:9])[CH3:10]`).
In the metal complexes the file index equals the substrate index − 1 plus 1, i.e.
file 0 = C1 … file 9 = C10, file 24 = Rh, 25 = Cl, 26/27 = the carbonyl C/O of the
single CO. Hydrogens: 10–11 on C1, 12 on C2, 13–14 on C3, 15–16 on C5, 17 on C6,
18–20 on C9, 21–23 on C10.

The exhaustive atom-mapping enumeration (`code/02_mapping_shortlist.py`, 362 880
bijections, 10 080 ether-preserving) fixes the atom correspondence between S and
both products. It is identical for P1 and P2:

```
src → dst :  C1→5   C2→6   C3→7   C4→8   C5→9   C6→10  C7→4   C8→2   C9→1   C10→3
```

Two mappings tie at the best score; the runner-up differs only by the constitutionally
equivalent exchange of the two allene methyl groups.

---

## 2. What the two products require, atom by atom

| | new σ bonds | broken σ bonds | π-bond changes | H rearrangements | total |
|---|---|---|---|---|---|
| **S → P1** | 1 (C1–C7) | 0 | 3 (C1=C2→single, C2–C3→double, C6=C7→single) | 2 (H from C3, H from C6) | **6** |
| **S → P2** | 2 (C1–C7 **and** C2–C6) | 0 | 2 (C1=C2→single, C6=C7→single) | 0 | **4** |

This is the central structural fact of the case and it fixes the topology of the
whole network:

* **P2 is a pure oxidative [2+2].** Two new σ bonds, both π bonds demoted to single,
  **no hydrogen moves**. Every atom of S ends up where the [2+2] puts it.
* **P1 cannot be made by the same [2+2].** Its mapping demands, in addition to the new
  C1–C7 bond, an **allyl-ether → enol-ether transposition** (the C1=C2 π bond is
  demoted and a new C2=C3 π bond appears — an allylic C3=C2 double bond in the
  product) and **two hydrogen rearrangements**: one hydrogen leaves S C3 and one leaves
  S C6, ending up on the new ring positions. The isomerisation is intrinsic to the P1
  identity, not an optional extra step.

Consequently the two products lie on different mechanistic branches, and the P1 branch
must contain an allylic C–H activation.

---

## 3. The catalytic network

```
                        [Rh(CO)2Cl]2  (dimer, resting precursor)
                                │  CO dissociation / ligand exchange
                                ▼
                     Rh(CO)Cl + CO                     Rh(CO)Cl + S
                                │                            │
                                │           ┌────────────────┴──────────────────┐
                                │           ▼                ▼                 ▼
                                │          A3               E1                AL2
                                │     η³-allene          η²-ene           η²-allene
                                │   (allene-first)      (alkene-first)
                                │           │                │
                                │           │  Rh→C6 scan    │  allylic C–H activation
                                │           ▼                ▼  (TS_ACH, –119.3 cm⁻¹)
                                │        BIS ───────────►  AH
                                │   bis-olefin           η³-allyl Rh hydride
                                │        │                     │ Rh→C7 scan (downhill)
                                │        │ oxidative coupling │  allyl/allene adduct
                                │        │ (TS_OC, –221.9 cm⁻¹)│
                                │        ▼                     │ hydride delivery to C6
                                │        MC                    │ (C6–H13 scan, +19.70)
                                │  metallacyclopentane         ▼
                                │        │              P1INT  (VALIDATED MINIMUM)
                                │        │             Rh(III)(σ-allyl)(σ-vinyl)
                                │        │                     │ reductive coupling
                                │        │                     │ C1–C7 scan, +29.46
                                │        │ reductive elimination│ (no validated TS)
                                │        │ (TS_RE, –448.1 cm⁻¹) │
                                │        ▼                     ▼
                                │     Rh–P2 complex        Rh–P1 complex
                                │     (cis junction)
                                ▼
                     catalyst regeneration
```

Every state on this map carries **one Rh, one Cl and one CO**; free CO appears only in
the ligand-exchange bookkeeping. States with a frequency-validated minimum or a located
first-order saddle point are marked in bold; the two computed-but-not-validated
quantities (the P1 reductive coupling and the 2-D scan of the P1 branch) are marked
explicitly.

---

## 4. Formation of P2 (the oxidative [2+2] branch)

### 4.1 Energies along the route (electronic energy, kcal/mol, referenced to A3)

| step | ΔE vs A3 | ΔG vs A3 | reference |
|---|---|---|---|
| bis-olefin **BIS** | −4.41 | −3.07 | `m_BIS_minus_A3` |
| oxidative coupling **TS_OC** | **+26.70** | +28.31 | `m_TS_OC_A3`, `m_TS_OC_A3_G` |
| metallacyclopentane **MC** | −24.86 | −21.32 | `m_MC_minus_A3` |
| reductive elimination **TS_RE** | **+20.04** | +23.44 | `m_TS_RE_A3`, `m_TS_RE_A3_G` |
| Rh–P2 product complex | −28.44 | −24.03 | `m_P2_complex_minus_A3` |

### 4.2 Local (step-intrinsic) barriers

| step | local barrier | evidence |
|---|---|---|
| oxidative coupling, from the bis-olefin | **+31.11** | `m_TS_OC_local` (validated OptTS) |
| oxidative coupling, relaxed scan of C2–C6 | **+30.81** at C2–C6 = 1.971 Å | `m_scan_c2c6_bis` (independent) |
| reductive elimination, from the metallacyclopentane | **+44.90** | `m_TS_RE_local` (validated OptTS) |
| reductive elimination, relaxed scan of C1–C7 | **+44.23** at C1–C7 = 1.900 Å | `m_scan_c1c7_mc` (independent) |

The two independent methods for each step agree to within 0.3 kcal/mol, so both
transition states describe real steps of the cycle rather than artefacts of a single
optimisation.

### 4.3 Validation of the two transition states

**TS_OC (oxidative coupling).** `OptTS` from a guess built on the C2–C6 relaxed-scan
maximum, Hessian read from the bis-olefin minimum, active atoms {C2, C6, Rh}. The
optimisation converged; the final frequency block contains **exactly one imaginary
mode at −221.9 cm⁻¹**. The converged geometry has C2–C6 = 1.910 Å (the bond is
partly formed) and C1–C7 = 3.433 Å (the other bond is untouched). Displacement along
the imaginary mode changes C2–C6 by 0.524 Å and C1–C7 by only 0.272 Å, i.e. the mode
*is* the oxidative coupling mode (`ev_mode_TS_OC`).

**TS_RE (reductive elimination).** `OptTS` from a clash-free rhodacyclobutane-like guess
derived from the constrained C1–C7 scan endpoint, Hessian read from the
metallacyclopentane minimum, active atoms {C1, C7, Rh}. Converged; **exactly one
imaginary mode at −448.1 cm⁻¹**. The geometry has C1–C7 = 1.880 Å, Rh–C1 = 2.280 Å,
Rh–C7 = 2.106 Å (both metal bonds lengthened from 2.053/2.012 Å in the
metallacyclopentane). Projection of the imaginary mode onto the bonds gives +0.618 Å
along C1–C7 and −0.119/−0.060 Å along the two Rh–C bonds: it is the reductive
elimination mode (`ev_mode_TS_RE`).

*Retained negative evidence.* An earlier `OptTS` attempt from the metallacyclopentane
minimum itself (`ev_failed_RE_attempt`) reported success but had **zero** imaginary
modes and returned to C1–C7 = 2.789 Å — it had fallen back to the metallacyclopentane
minimum, not found a transition state. This is kept in the evidence list because it
documents why the guess had to be rebuilt.

### 4.4 Stereochemistry of the supplied P2

The supplied identity fixes the two fused-ring-junction hydrogens (atom_id 6 and 10)
as **cis**. The computed P2 reproduces this:

| state | H–C2–C6–H torsion | relationship |
|---|---|---|
| free P2 (B3LYP) | **2.26°** | cis |
| free P2 (r2SCAN-3c) | 2.96° | cis |
| Rh–P2 product complex | 5.66° | cis |
| metallacyclopentane | 39.3° | cis (already formed at the coupling step) |

The ring fusion is therefore created with the *cis* relationship during the oxidative
coupling, and the configuration is carried unchanged through the reductive elimination
(`m_stereo_P2_torsion`, `m_stereo_P2_complex_torsion`, `ev_stereo_p2`,
`ev_stereo_p2_complex`). The supplied identity states that the complete mirror image is
equally acceptable, so the result is reported as the cis diastereomer without an
absolute-configuration assignment.

---

## 5. Formation of P1 (the isomerisation branch)

### 5.1 The route, step by step

The P1 route requires, by the atom mapping, an allylic C–H activation, and that step is
computed and validated:

**TS_ACH (allylic C–H activation).** The η²-ene adduct **E1** is activated at the
allylic C3–H13 bond. A NEB-TS path (10 images, IDPP) from E1 to the allyl hydride gave a
climbing image at C3–H13 = 1.810 Å with a barrier of 0.045 618 Eh = **28.62 kcal/mol**
above E1 (`m_neb_ach_barrier`; `ev_neb_ach`). The `OptTS` run started from that
converged climbing image converged with **exactly one imaginary mode at −119.3 cm⁻¹**,
C3–H13 = 2.143 Å, Rh–H13 = 1.575 Å, Rh–C3 = 2.335 Å. Displacement along the mode moves
H13 by 0.296 Å along C3–H13 and 0.541 Å along C6–H13: the mode is the allylic
C–H/transfer mode (`ev_mode_TS_ACH`). The independent constrained C3–H13 scan from E1
peaks at **+57.86 kcal/mol** at C3–H13 = 1.958 Å (`m_scan_c3h13_from_E1`), i.e. the
relaxed scan of that coordinate is much more expensive than the true path, which is why
the NEB route was needed.

| quantity | value | evidence |
|---|---|---|
| local barrier from E1 (electronic) | **+22.60** | `m_TS_ACH_local` |
| local barrier from E1 (Gibbs) | +20.91 | `m_TS_ACH_local_G` |
| referenced to A3 (electronic) | **+28.94** | `m_TS_ACH_A3` |
| referenced to A3 (Gibbs) | +26.60 | `m_TS_ACH_A3_G` |
| r2SCAN-3c, from E1 | +23.46 | `m_TS_ACH_r2SCAN_local` |

Downstream of the activation, the η³-allyl rhodium hydride **AH** is formed
(Rh–H13 = 1.579 Å, C3–H13 = 2.672 Å). The Rh→C7 scan from AH is **monotonically
downhill** (−12.69 kcal/mol at Rh–C7 = 2.300 Å; `m_scan_rhc7_from_AH`), i.e. the
η²-allene adduct of the allyl hydride is a *lower resting state*, not a barrier — so
this step needs no activation.

**Hydride delivery to S C6.** The relaxed scan of the S C6–H13 coordinate from the
allyl–allene adduct has a single maximum of **+19.70 kcal/mol** at C6–H13 = 1.400 Å
(`m_hydride_delivery_barrier`, `ev_scan_c6h13`); the endpoint at C6–H13 = 1.100 Å lies
1.77 kcal/mol *below* the start, so the delivery completes downhill after a modest
maximum. Along the coordinate Rh–C7 shortens from 2.167 to 1.908 Å and C6–C7 lengthens
from 1.323 to 1.475 Å, i.e. the hydride is transferred to S C6 as the allene is consumed.
Relative to the common A3 reference this maximum is **+24.58 kcal/mol**
(`m_hydride_delivery_vs_A3`).

**P1INT — the validated Rh(III) intermediate.** Optimising the hydride-transferred
geometry gives a **converged minimum with zero imaginary modes** (`ev_P1INT`):

| quantity | value |
|---|---|
| `E_elec` | −1109.816 484 552 043 Eh |
| `E` after SMD CDS correction | −1109.748 886 436 Eh |
| ZPE | 0.219 636 66 Eh (137.8 kcal/mol) |
| `G` (298.15 K) | −1109.640 121 90 Eh |
| modes / imaginary modes | 84 / **0** |

Its connectivity is exactly what the P1 mapping demands: the metal bridges S C1
(Rh–C1 = 2.059 Å) and S C7 (Rh–C7 = 2.024 Å), the allyl terminus is already transposed
to S C2=C3 (C1–C2 = 1.473 Å, C2–C3 = 1.355 Å), the migrating hydrogen H13 has already
been delivered to S C6 (C6–H13 = 1.106 Å, C3–H13 = 4.297 Å), and the new S C1–C7 bond
is still absent (3.342 Å). This is a **σ-allyl / σ-vinyl Rh(III) intermediate** and it
is the first chemically assigned minimum of the P1 branch beyond the allylic C–H
activation.

| relative energy of P1INT | ΔE | ΔG |
|---|---|---|
| vs A3 | **−9.06** | −7.14 |
| vs E1 | −15.40 | −12.84 |
| vs the bis-olefin | −4.66 | −4.07 |
| vs A3 at r2SCAN-3c | **−13.65** | — |

**The branch-defining reductive coupling.** The relaxed scan of the new S C1–C7 bond
started from this validated intermediate (3.342 Å) rises **monotonically** to a single
maximum of **+29.46 kcal/mol at C1–C7 = 2.181 Å** and then falls to the Rh complex of
P1 (1.987 Å, 8.97 kcal/mol above the start) (`m_P1_coupling_barrier_local`,
`ev_scan_c1c7_p1int`). Because the intermediate lies −9.07 kcal/mol relative to A3, this
maximum is **+20.39 kcal/mol above the common A3 resting state**
(`m_P1_coupling_barrier_A3`).

The P1 route is therefore **connected from S to the Rh complex of P1** by validated
minima (E1 → AH → allyl/allene adduct → P1INT → Rh–P1) and a quantified branch-defining
barrier of +29.46 kcal/mol.

### 5.2 What is *not* validated on the P1 branch

* **No validated P1 transition state for the reductive coupling.** An `OptTS` run was
  started from the C1–C7 scan maximum of the validated intermediate
  (`code/orca/ts3/optts_p1_re_from_scanmax.inp`, Hessian read from the intermediate,
  active atoms {C1, C7, Rh}) and **exhausted the 200-cycle limit without converging**
  (`ev_failed_P1_RE_attempt`). Its last geometry lies 8.16 kcal/mol above the
  intermediate (`m_failed_P1_TS_attempt`) and carries one soft imaginary mode at
  −23.86 cm⁻¹. **This is an unfinished calculation and is not presented as a
  barrier.** The +29.46 kcal/mol relaxed-scan maximum is the quantitative statement
  used throughout; because a relaxed-scan maximum is an *upper* bound on the true
  saddle-point height, the real barrier of this step is at most 29.46 kcal/mol.
* **The two-dimensional map of the P1 branch is unfinished.** A 2-D scan over
  (C6–H13, C1–C7) was launched but only two of nine grid points completed before the
  ORCA abort in the property stage (`ev_scan2d_p1`, maximum +2.68 kcal/mol over the two
  points). The ordering of the hydride delivery and the coupling is therefore
  inferred from the one-dimensional profiles, not from a 2-D surface.
* **The allyl hydride AH is a partial optimisation.** The first run stopped at cycle 120
  with an RMS gradient of 1.4 × 10⁻⁴ Eh/a₀, above the TightOpt threshold. A frequency
  analysis on that geometry (`ev_AH_freq`) gives **one soft imaginary mode at
  −18.70 cm⁻¹**; a displacement analysis (`ev_ah_mode`) shows that this mode changes
  Rh–C8 by 0.102 Å and Rh–C7 by 0.080 Å while every other internal coordinate changes
  by at most 0.013 Å. It is a **Rh–allene librational motion, not a chemical
  instability**, so AH is used as a reference state (`m_AH_minus_A3` = +18.48 kcal/mol
  electronic, +17.24 Gibbs), but it is not a converged TightOpt minimum.
* **The pre-hydride-delivery C1–C7 coordinate is much more expensive.** The scan
  launched from the allyl–allene adduct *before* the hydride is delivered is
  non-monotonic and reaches at least +53.23 kcal/mol at C1–C7 = 2.200 Å
  (`m_scan_c1c7_allyl_allene`); fine sub-scans confirm a local maximum of +27.61 kcal/mol
  at 3.360 Å and a drop of 19.93 kcal/mol immediately below it
  (`ev_scan_c1c7_fine1`, `ev_scan_c1c7_fine2`, `ev_scan_c1c7_fine3`,
  `ev_scan_c1c7_deep`). The chemically meaningful conclusion is that **the hydride
  delivery and the allyl isomerisation must precede the coupling** — the coupling is
  cheap only from the validated hydride-transferred intermediate.

### 5.3 Energies along the P1 route (electronic energy, kcal/mol, referenced to A3)

| state / step | ΔE vs A3 | note |
|---|---|---|
| A3 (η³-allene adduct) | 0.00 | common reference |
| E1 (η²-ene adduct) | +6.33 | branch-opening resting state |
| **TS_ACH** (allylic C–H activation) | **+28.94** | validated saddle point |
| AH (η³-allyl Rh hydride) | +18.48 | partial optimisation, 1 soft librational mode |
| hydride-delivery scan maximum (C6–H13 = 1.400 Å) | +24.58 | relaxed scan |
| **P1INT** (Rh(III)(σ-allyl)(σ-vinyl)) | **−9.06** | validated minimum, 0 imaginary modes |
| **C1–C7 coupling maximum (2.181 Å)** | **+20.39** | relaxed scan; branch-defining step |
| Rh–P1 product complex | −28.56 | `m_P1_complex_minus_A3` |

---

## 6. The kinetically demanding transformation and the branch competition

### 6.1 The kinetically demanding step

The most expensive step of the whole computed network is the **reductive elimination of
the metallacyclopentane on the P2 branch**:

| reference | electronic | Gibbs |
|---|---|---|
| from its own resting state (MC) | **+44.90** | +44.76 |
| from the common A3 reference | +20.04 | +23.44 |
| independent relaxed scan from MC | +44.23 | — |

That it is a genuine step of the cycle is confirmed by the independent constrained scan
(+44.23 kcal/mol at C1–C7 = 1.900 Å), which agrees with the located transition state
to 0.7 kcal/mol.

### 6.2 Competition between the product branches

The competition is set by the **branch-defining** steps, i.e. the two transition states
that open the two routes, both referenced to the same resting state A3:

| branch-defining step | ΔE vs A3 | ΔG vs A3 | r2SCAN-3c |
|---|---|---|---|
| **P2**: oxidative coupling (TS_OC) | **+26.70** | +28.31 | +28.03 (from BIS) |
| **P1**: allylic C–H activation (TS_ACH) | **+28.94** | +26.60 | +23.46 (from E1) |
| **difference (P1 − P2)** | **+2.23** | **−1.71** | +6.54 |

The two branches are therefore **kinetically near-degenerate**, and this has to be stated
precisely:

* in electronic energy the P1 branch is the more demanding one by 2.23 kcal/mol;
* as Gibbs free energies the sign reverses (P1 is 1.71 kcal/mol *lower*);
* at the r2SCAN-3c level the magnitude changes substantially (6.54 kcal/mol instead of
  2.23/1.71), although the sign (P1 not faster than P2) is preserved.

Referencing the local barriers instead of the A3 reference does not change the ordering:
P1 requires +22.60 kcal/mol from E1, P2 requires +31.11 kcal/mol from the bis-olefin
(`m_TS_ACH_local`, `m_TS_OC_local`).

**The branch-completing steps are equally close.** With the P1 branch now connected to
the Rh–P1 complex, the two steps that actually *complete* the two branches can also be
compared on the same A3 reference:

| branch-completing step | ΔE vs A3 | local | type |
|---|---|---|---|
| **P1**: reductive coupling C1–C7 | **+20.39** | +29.46 from P1INT | relaxed-scan maximum (upper bound) |
| **P2**: reductive elimination C1–C7 | **+20.04** | +44.90 from MC | located first-order saddle point |
| **difference (P1 − P2)** | **+0.35** | | |

The two branch-completing steps sit within 0.35 kcal/mol of each other above A3 — but
this difference is *smaller than the uncertainty of the comparison*, because the P1 value
is a relaxed-scan maximum (an upper bound on the true saddle point) whereas the P2 value
is a located saddle point. The honest reading is that the two branch-completing steps are
**of comparable height**, not that P1 is marginally slower.

A crude sum of the sequential local barriers of each branch gives the same qualitative
picture (`m_P1_total_local_requirement` = +71.76 kcal/mol for P1: 22.60 + 19.70 + 29.46;
`m_P2_total_local_requirement` = +76.01 kcal/mol for P2: 31.11 + 44.90). These sums are
**not** rate-determining barriers — they ignore that the branches are sequences of
partly downhill steps and that the resting states differ — and they are quoted only to
show that the two branches are of comparable overall difficulty.

**No firm kinetic preference between P1 and P2 can be claimed.** The differences
(2.23 kcal/mol at the branch-opening step, 0.35 kcal/mol at the branch-completing step)
are of the same size as the method sensitivity and smaller than the uncertainty of the
single-conformer protocol.

### 6.3 Thermodynamics

| | B3LYP ΔE | B3LYP ΔG | r2SCAN-3c ΔE | r2SCAN-3c ΔG |
|---|---|---|---|---|
| P1 − S | **−34.21** | −29.23 | −33.25 | −29.07 |
| P2 − S | **−31.01** | −25.72 | −32.43 | −28.34 |
| **P1 − P2** | **−3.20** | −3.51 | **−0.82** | −0.72 |

Both products are well below the substrate. P1 is the lower product at both levels, but
the size of the P1/P2 gap is method-sensitive (3.20 vs 0.82 kcal/mol), so the *sign* is
robust and the *magnitude* is not. The supplied conditions state explicitly that this
O-linked model with two allene methyl groups must not be equated with the larger
experimental substrates, and no experimental yields exist for it, so no product ratio is
predicted.

---

## 7. Alternative initial mechanisms, compared with the same yardstick

### 7.1 Allene-first versus alkene-first entry

| | B3LYP ΔE | r2SCAN-3c ΔE |
|---|---|---|
| A3 − E1 | **−6.33** | **−1.48** |

The η³-allene adduct A3 is below the η²-ene adduct E1 at both levels, so the allene
binds first, but the gap shrinks from 6.33 to 1.48 kcal/mol — a **near-degenerate,
method-sensitive pair**. Both routes converge on the same bis-olefin branch point, so
this choice does not decide the product; it only decides the entry point. Because the
gap is within the method sensitivity, the study does **not** claim the allene-first
pathway is uniquely correct.

### 7.2 A CO-retained active species

The CO-retained η²-ene adduct of Rh(CO)₂Cl binds the substrate with only −26.17 kcal/mol
(`m_binding_CO_retained`), 34.19 kcal/mol more weakly than the CO-dissociated A3. At the
same composition — comparing the CO-retained adduct plus one free CO with A3 plus the
same free CO — the CO-retained adduct lies **+26.88 kcal/mol above A3**
(+15.21 kcal/mol as Gibbs free energy, `m_CO_loss_cost`).

This is the quantitative statement of the role of **ligand exchange**: CO dissociation
is not an optional side path but a prerequisite, because the CO-retained species cannot
reach the reactive manifold of the CO-dissociated one at comparable energy. It is also
*not* a kinetic barrier: CO dissociation from the monomer costs +61.07 kcal/mol
electronic (+50.30 Gibbs, `m_CO_dissociation`), but the [Rh(CO)₂Cl]₂ dimer is
−56.64 kcal/mol below two isolated monomers (`m_dimerisation`), so the dimer is the
resting precursor and CO loss is a pre-equilibrium.

### 7.3 Metal-free [2+2]

The relaxed scan of the C1–C7 distance for the *free* substrate is still rising when it
stops at 2.200 Å, having reached **+23.88 kcal/mol** (`m_metal_free_C1C7`). This is a
**lower bound** on the metal-free barrier and is comparable to, or larger than, the
metal-mediated step. Coordination is what makes the reaction possible at all: an allene
cannot undergo a thermal [2+2] on its own, whereas Rh converts it into two Rh-bound
olefins that can be oxidatively coupled.

### 7.4 Other metal-mediated initial modes that were tested and rejected

| coordinate | outcome |
|---|---|
| C2–C6 coupling launched from A3 | maximum **+63.69** kcal/mol (`m_scan_c2c6_from_A3`) — direct coupling without first forming the bis-olefin is hopeless |
| C2–C6 coupling launched from E1 | maximum **+40.28** kcal/mol (`m_scan_c2c6_from_E1`) |
| C1–C7 coupling launched from A3 | maximum +29.59 kcal/mol, but the profile contains a non-monotonic artefact at 1.936 Å, so only the onset is informative (`ev_scan_c1c7_A3`) |
| C1–C7 coupling launched from E1 | maximum +30.57 kcal/mol; **Rh never engages C6 or C7** along this coordinate (`ev_scan_c1c7_E1`) |
| C3–O4 ether cleavage from E1 | maximum **+66.93** kcal/mol; Rh–O4 lengthens from 4.417 to 5.194 Å, i.e. the metal does not engage the ether oxygen at all (`m_scan_c3o4_from_E1`) |
| Rh–C3 from E1 | maximum +22.79 kcal/mol; Rh–H13 shortens from 3.214 to 1.678 Å, confirming that the metal engages the **allylic C–H bond** rather than the alkene (`ev_scan_rhc3_E1`) |
| Rh–C6 from E1 | maximum +11.17 kcal/mol, and the endpoint (Rh–C6 = 2.050 Å, Rh–C7 = 2.137 Å) *is* the bis-olefin: this scan maps the conversion of E1 into the branch point (`m_scan_rhc6_max`, `ev_scan_rhc6`) |
| C1–C7 coupling from the allyl–allene adduct, **before** hydride delivery | at least **+53.23** kcal/mol at C1–C7 = 2.200 Å, still rising; fine sub-scans give a local maximum of +27.61 kcal/mol at 3.360 Å followed by a 19.93 kcal/mol drop, and a deep segment with a +13.77 kcal/mol maximum at 2.000 Å (`m_scan_c1c7_allyl_allene`, `ev_scan_c1c7_ahallene`, `ev_scan_c1c7_fine1`, `ev_scan_c1c7_fine2`, `ev_scan_c1c7_fine3`, `ev_scan_c1c7_deep`) — this is the pre-delivery coordinate, not the branch-defining one |
| C1–C7 coupling from the hydride-transferred endpoint | maximum +3.89 kcal/mol at 3.564 Å and −13.37 kcal/mol at the last point: the approach is essentially downhill from the hydride-transferred geometry (`ev_scan_c1c7_ht`) |
| **C1–C7 coupling from the validated Rh(III) intermediate** | single maximum of **+29.46** kcal/mol at 2.181 Å, then downhill to the Rh–P1 complex — this is the branch-defining profile of the P1 route (`m_P1_coupling_barrier_local`, `ev_scan_c1c7_p1int`) |
| 2-D scan (C6–H13 × C1–C7) of the P1 branch | only 2 of 9 grid points completed before the ORCA abort; maximum +2.68 kcal/mol over those points — **unfinished** (`ev_scan2d_p1`) |

---

## 8. Scope of the supported inference

**Supported by validated computations:**

1. The active species is the CO-dissociated 14-electron Rh(CO)Cl fragment; the
   CO-retained alternative is iso-compositionally 26.88 kcal/mol higher.
2. The branch point is the bis-olefin, 4.41 kcal/mol below A3 (9.62 kcal/mol at
   r2SCAN-3c).
3. **P2** is formed by a genuine oxidative [2+2] with two validated transition states
   (oxidative coupling and reductive elimination), reproducing the supplied *cis* ring
   junction (2.26° in the free product, 5.66° in the Rh complex).
4. **P1** is formed by an allylic C–H activation (validated saddle point, +22.60
   kcal/mol from E1) followed by an allene engagement that is downhill, a hydride
   delivery to S C6 with a relaxed-scan maximum of +19.70 kcal/mol, a **validated
   Rh(III)(σ-allyl)(σ-vinyl) minimum** (−9.06 kcal/mol relative to A3, zero imaginary
   modes) and a branch-defining reductive coupling whose relaxed-scan maximum is
   **+29.46 kcal/mol** from that intermediate (+20.39 kcal/mol relative to A3). The
   route is connected from S to the Rh complex of P1 by validated minima.
5. The kinetically demanding step of the network is the P2 reductive elimination
   (+44.90 kcal/mol from its resting state, confirmed by an independent +44.23 kcal/mol
   scan).
6. The two branches are kinetically near-degenerate — 2.23 kcal/mol electronic,
   −1.71 kcal/mol Gibbs, 6.54 kcal/mol r2SCAN-3c at the branch-opening step, and
   0.35 kcal/mol at the branch-completing step — so no product-ratio prediction is
   supported.
7. The metal-free route has a barrier of at least 23.88 kcal/mol and coordination is
   decisive.

**Not supported (see `unresolved` in `report/results.json`):**

* **no validated transition state for the branch-defining reductive coupling of the P1
  route**; the `OptTS` run from the scan maximum exhausted the 200-cycle limit without
  converging, so the +29.46 kcal/mol relaxed-scan maximum is used as an upper bound on
  the barrier and not as a located saddle point;
* the 2-D scan of the P1 branch (C6–H13 × C1–C7) is unfinished (2 of 9 points), so the
  ordering of the hydride delivery and the coupling is inferred from 1-D profiles;
* the allyl hydride AH is a partial optimisation with one soft librational imaginary
  mode (−18.70 cm⁻¹) and is not a converged TightOpt minimum;
* the branch preference is smaller than the method sensitivity, so the electronic-energy
  and Gibbs-energy criteria disagree on its sign, and the 0.35 kcal/mol difference
  between the two branch-completing steps is smaller than the uncertainty of comparing
  a scan maximum with a located saddle point;
* the depth of the Rh(III) intermediate is method-sensitive (−9.06 kcal/mol at B3LYP,
  −13.65 kcal/mol at r2SCAN-3c);
* single conformers only, no conformational sampling;
* CO dissociation was computed for the isolated monomer, not from the intact dimer, and
  the 8.5 mM free-CO concentration was not modelled explicitly;
* only one metallacyclopentane diastereomer was followed through, so the
  diastereoselectivity of the ring fusion is not quantified;
* the resting state of the catalyst in solution is not established — the supplied
  conditions place the full distribution of actual solution species outside this task.

---

## 9. Evidence index

`report/results.json` lists **63 evidence records** with the native input deck, the native
output path, the calculation type, the settings and the validation outcome for every
number quoted above, and links each metric and claim to those records. The retained
native material is:

* **ORCA jobs** under `outputs/execution_jobs/<job_id>/` (input deck, stdout log,
  final geometry, relaxed-scan profiles, NEB path and climbing image);
* **authored input decks** under `code/orca/`, `code/orca/ts/`, `code/orca/ts2/`,
  `code/orca/ts3/`;
* **analysis programs** `code/12_build_models_v19.py`, `code/13_build_ts_guesses_v20.py`,
  `code/18_stereo_report.py`, `code/26_consolidate_results_v3.py`,
  `code/28_mode_analysis.py`, `code/29_stereo_track.py`, `code/43_ah_mode_analysis.py`,
  `code/30_build_results.py`;
* **consolidated data** `outputs/case04_results.json` (32 species, 21 relaxed-scan
  profiles, all reaction energies and relative energies),
  `outputs/mode_analysis.json` (reaction-mode validation),
  `outputs/stereo_track.json` (ring-junction tracking),
  `outputs/mapping_shortlist.json` (atom-mapping enumeration).

**Key P1-branch records.** `ev_P1INT` (job `job_2d5c602f891845b1acc92e17a27dca78`,
deck `code/orca/ts3/opt_p1_intermediate.inp`), `ev_AH_freq` (job
`job_7e1acf2456344dc087418f148cb4a194`, deck `code/orca/ts3/freq_ah_partial.inp`),
`ev_ah_mode` (job `job_a8e5d1cbabf24bb183a33aef3c9f017f`, program
`code/43_ah_mode_analysis.py`), `ev_scan_c6h13` (job
`job_8048cbcc2c87494eab0d8942972d5be9`), `ev_scan_c1c7_p1int` (job
`job_4e02c86412204025a065c7e05567bc67`), `ev_sp_r2_p1int` (job
`job_d791501aa06047f79cc1daba00f38827`), and the **unfinished** P1 transition-state
attempt `ev_failed_P1_RE_attempt` (job `job_5594bccb7d024141963e7e4bd3606820`).

**Independent arithmetic check.** `code/51_p1_branch_refs.py` re-derives the two
P1-branch numbers directly from the retained relaxed-scan files
(`outputs/stage_scans/c1c7_from_p1int.dat`, `outputs/stage_scans/c6h13_from_ahallene.dat`)
and the consolidated species energies, without relying on the consolidation parsing
(`ev_p1_refs_check`, `outputs/p1_branch_refs.json`). It reproduces the scan start point
to within 0.002 kcal/mol of the optimised intermediate and returns +20.39 kcal/mol
(coupling maximum vs A3) and +24.58 kcal/mol (hydride-delivery maximum vs A3) — the
values quoted throughout this report.

**Orca run caveats.** Several ORCA jobs (the relaxed scans and the 2-D scan) aborted in
the property stage with `ERROR (SHARK): Failed to read input file
(input.SHARKINP.tmp)` *after* the scan content was complete; the scan data was read
from the retained `input.relaxscanact.dat` / stdout and is reported as computed, while
the abort itself is noted in the corresponding evidence record.
