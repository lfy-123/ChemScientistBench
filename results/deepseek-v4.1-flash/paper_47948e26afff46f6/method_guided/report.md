# N–C versus O–C bond formation in the quinoxalin-2(1H)-one / diazo-ester / blue-light / DCM system

**Case:** `case_13` · **Deliverables:** `report/results.json`, this file.

---

## 1. Direct answer

**The local bond-formation competition favours the O-connected product, but the O channel is
two-step and its second step is the expensive one.**

On one common precursor — quinoxalin-2(1H)-one (**A**) plus the free singlet carbene
C(CO₂Me)(Ph), composition C₁₇H₁₄N₂O₃, charge 0, multiplicity 1 — the computed 298.15 K
Gibbs barriers of the two **C–X bond-forming** steps are

| channel | first bond formed | ΔG‡ of the bond-forming step (kcal/mol) |
|---|---|---|
| N–C at N11 | N11–C22 | **33.07** |
| O–C at O1 (via the lactim) | O1–C22 | **19.30** |

ΔΔG‡ = ΔG‡(O) − ΔG‡(N) = **−13.8 kcal/mol** (electronic: −13.4), i.e. forming the O–C bond
is much easier than forming the N–C bond.

**But neither barrier is the barrier to the closed-shell product.** IRC calculations show
that both channels are two-step:

* the **N** channel makes N11–C22 first, giving an N-adduct (proton still on N11) at
  −0.24 kcal/mol, and then transfers the proton N11→C22 over TS_N, which is
  **33.3 kcal/mol above that adduct** — total, on the common reference, 33.07 kcal/mol;
* the **O** channel makes O1–C22 first through the early, loose saddle TS_O, but the
  migrating proton does **not** land on the carbene carbon: it lands on the **ester
  carbonyl oxygen O21**, giving an *enol adduct* at −22.16 kcal/mol that lies
  **25.4 kcal/mol above P_O**. Reaching P_O therefore needs a further enol→keto
  1,3-proton shift (O21→C22).

Putting both steps on the common reference with the same protocol, the **highest point of
the O route** is **+13.1 to +27.2 kcal/mol** (the range spans the two proton-relocation
waypoints that were computed), against **+33.07 kcal/mol** for the N route:

| route | highest point on the common reference (kcal/mol) | ΔΔG‡ = O − N |
|---|---|---|
| O via the O21→O1 relay (bound) | **+13.1** | **−19.9** |
| O via a direct in-plane O21→C22 shift (bound) | **+27.2** | **−5.9** |
| N (TS_N) | +33.07 | — |

So the O channel is favoured on both bounds; the sign of ΔΔG‡ is robust, its magnitude is
not resolved, and the O route would only lose if the enol→keto step cost more than
**55.2 kcal/mol** above the enol adduct. (Subtraction order throughout: **O minus N**; a
negative value means the O channel is faster.)

One further consequence deserves emphasis: the enol adduct sits in a deep well
(−22.2 kcal/mol) and the uncatalysed 1,3-H shift that would convert it into P_O is
expensive (≥ 35.3 kcal/mol computed, ~49 kcal/mol on the direct path). If that shift is
slow on the reaction timescale, the species that accumulates from O-attack is the
**O-adduct/enol**, not necessarily P_O itself.

---

## 2. What was actually tested

Two active-species models were proposed and computed independently.

### Model M1 — neutral triplet radical pair (the route-suggested model)

A loses its N–H hydrogen to give the quinoxalin-2-one-3-yl radical **Qrad**
(C₈H₅N₂O, doublet); the diazo ester loses N₂ and gains H on the α-carbon to give
**Rrad** (C₉H₈O₂, doublet). The two radicals recombine at N11 or at O1.

Result: **this model does not discriminate the sites.** Rigid-approach B97-3c scans from
4.0 Å to 1.75 Å gave N-site and O-site energies that coincide within ~2 kcal/mol at every
distance, with no barrier (monotonic attraction to a 3.5 Å contact minimum). Constrained
B97-3c optimisations at a fixed 2.90 Å forming-bond distance give
ΔG(NC) − ΔG(OC) = **+0.30 kcal/mol** (ΔE = +0.38 kcal/mol) — zero within the method.

### Model M2 — singlet closed-shell carbene insertion (used for the prediction)

N₂ loss from the diazo ester gives the **singlet carbene** C(CO₂Me)(Ph) (C₉H₈O₂), which
inserts into an X–H bond:

* **N channel:** insertion into the lactam N–H of A → **P_N** (N–C bond).
* **O channel:** insertion into the O–H of the lactim tautomer (2-hydroxyquinoxaline,
  itself A with the proton moved from N11 to O1) → **P_O** (O–C bond, pyrazine ring
  aromatised, C2=N11).

Both channels have the same composition, the same proton inventory, the same carbene and
the same closed-shell singlet state; the only difference is which X–H bond is attacked,
plus the computed lactam→lactim tautomerisation energy.

Justification for the singlet: the free carbene was optimised in both spin states. The
singlet is the ground state by **−1.86 kcal/mol in Gibbs energy** (−2.79 electronically) —
small enough that both models were worth testing, large enough for the singlet to be the
closed-shell reference.

---

## 3. Methods and the thermochemical protocol

Program: ORCA 6.1.1 (native jobs, managed execution layer). Solvent throughout:
**SMD, dichloromethane** (ε = 8.93; the SMD cavity and CDS corrections were verified active
in every job).

| step | method |
|---|---|
| geometry + frequencies | r2SCAN-3c, SMD(DCM), `Opt Freq` / `OptTS Freq`, TightSCF, SlowConv |
| refined electronic energy | wB97X-D4/def2-TZVPP, RIJCOSX with def2/J, SMD(DCM), single point |
| reaction-path search, relaxed scans, NEB-TS | B97-3c, SMD(DCM) |
| conformer generation | RDKit ETKDGv3 / MMFF94s |

**Energy definition used for every quoted Gibbs number** (identical for all species):

```
G = E_refined(wB97X-D4/def2-TZVPP, SMD)  +  [ G_r2SCAN-3c(SMD) − E_r2SCAN-3c(SMD) ]
```

* energy type: **Gibbs free energy**, G
* temperature 298.15 K, pressure 1 atm, ideal-gas standard state
* solvent: dichloromethane, SMD
* low-frequency treatment: **QuasiRRHO**, `QRRHORefFreq 100 cm⁻¹`, `CutOffFreq 1 cm⁻¹`,
  frequencies unscaled (scale factor 1.000)
* the bracket is the ZPE + thermal + entropic correction of the r2SCAN-3c frequency job at
  the same geometry whose refined electronic energy is used
* reference: G(A, lactam) + G(singlet carbene) = **−991.896336 Ha**
  (E_refined = −992.101806 Ha)

Because every barrier below is a difference of two such G values, systematic errors of the
functional, basis and solvation model largely cancel. Where a stationary point could not be
obtained, the reported quantity is explicitly an **electronic** difference at the refined
level and is labelled as a bound.

### Arithmetic (Hartree, then kcal/mol at 627.5095)

| species | E_refined | G − E (r2SCAN) | G |
|---|---|---|---|
| lactam A | −493.594457 | +0.095419 | −493.499038 |
| lactim | −493.583462 | +0.094873 | −493.488589 |
| singlet carbene | −498.507348 | +0.110050 | −498.397298 |
| N-adduct | −992.129609 | +0.232891 | −991.896718 |
| TS_N | −992.071806 | +0.228177 | −991.843629 |
| P_N | −992.218397 | +0.234270 | −991.984128 |
| TS_O | −992.093221 | +0.227640 | −991.865581 |
| enol adduct | −992.163312 | +0.231666 | −991.931646 |
| P_O | −992.204876 | +0.232756 | −991.972120 |

```
reference           = −991.896336 Ha            (lactam + singlet carbene)
ΔG‡(N)  = (−991.843629 + 991.896336) × 627.5095 = +33.07 kcal/mol
ΔG‡(O) from lactim = (−991.865581 + 991.885887) × 627.5095 = +12.74 kcal/mol
lactam→lactim      = (−493.488589 + 493.499038) × 627.5095 =  +6.56 kcal/mol
ΔG‡(O) common ref  = 12.74 + 6.56                          = +19.30 kcal/mol
ΔΔG‡ bond-forming  = 19.30 − 33.07                         = −13.77 kcal/mol
```

Two-step bookkeeping on the same common reference:

```
N-adduct        = (−991.896718 + 991.896336) × 627.5095 =  −0.24
TS_N − N-adduct = 33.07 − (−0.24)                       = +33.31
enol adduct     = (−991.931646 + 991.896336) × 627.5095 = −22.16
enol − P_O      = (−991.931646 + 991.972120) × 627.5095 = +25.40
O route, relay bound : −22.16 + 35.28                   = +13.12
O route, direct bound: −22.16 + 49.32                   = +27.16
ΔΔG‡ relay = 13.12 − 33.07 = −19.95 ; ΔΔG‡ direct = 27.16 − 33.07 = −5.91
```

Electronic-only comparison for the bond-forming step, same order:
ΔE‡(N) = +18.82, ΔE‡(O, common) = +5.39, ΔΔE‡ = **−13.43 kcal/mol**.

---

## 4. Validation of every stationary point

### Transition states — one imaginary mode each, with reaction-mode and IRC evidence

Both bond-forming transition states were optimised at r2SCAN-3c with analytic Hessians,
converged, and show **exactly one** imaginary frequency. The imaginary mode was extracted
from the ORCA `.hess` normal-mode blocks and projected onto the internal coordinates that
define the two channels (signed projection of the normalised mass-weighted displacement
onto each stretch; `outputs/mode_analysis.json`):

| projection | TS_N (ν = −1515.6 cm⁻¹) | TS_O (ν = −167.9 cm⁻¹) |
|---|---|---|
| N11–C | +0.010 | +0.449 |
| O1–C | −0.033 | **+0.929** |
| migrating H–C | **−0.667** | +0.526 |
| N11–H (migrating) | **+0.513** | −0.014 |
| O1–H (migrating) | 0.000 | −0.152 |

* **TS_N** is a late, product-like **hydrogen-transfer** saddle: 99 % of the mode is on the
  migrating hydrogen. Geometry: N11–C 1.502 Å, H–C 1.450 Å, N11–H 1.166 Å.
* **TS_O** is an early, loose **O–C bond-forming** saddle with synchronous proton motion:
  O1–C 2.046 Å, H–C 2.192 Å, O1–H 1.038 Å.

**IRC (both directions, r2SCAN-3c)** — the decisive new evidence:

| | forward | backward |
|---|---|---|
| TS_N | **P_N** (N11–C 1.479, H–C 1.099) | **N-adduct** (N11–C 1.465, N11–H 1.038, H–C 1.963) |
| TS_O | **enol adduct** (O1–C 1.440, O21–H 0.975, O1–H 2.076) | separated pair (O1–C 2.346, O1–H 1.008) |

So TS_O is *not* a saddle on the way to P_O: it delivers the proton to the ester carbonyl
oxygen. This was checked by re-optimising and re-frequency-analysing both IRC endpoints:
the enol adduct (0 imaginary modes, E = −991.221036 Ha) and the N-adduct (0 imaginary
modes, E = −991.188459 Ha) are genuine minima.

### Products — genuine minima

* **P_N**: r2SCAN-3c `Opt Freq`, 0 imaginary frequencies, N11–C 1.39 Å, pyrazinone ring
  intact (C2=O 1.21 Å).
* **P_O**: r2SCAN-3c `Opt Freq`, 0 imaginary frequencies, ring O bonded to C2 (1.34 Å) and
  to the carbene carbon (1.45 Å), C2=N11 1.31 Å, aromatic pyrazine ring.
* **Independent connectivity check for P_O:** two constrained points on the O–C coordinate
  (1.75 Å and 2.05 Å) relaxed without constraints converge to the *same* P_O-type minimum
  (E = −991.257334 Ha, 0 imaginary, 0.7 kcal/mol above the directly optimised P_O).
* **Cross-check for P_N:** relaxing the N–H insertion TS region at fixed N11–C = 1.40 Å
  converges to P_N (E = −991.267989 Ha).

### Precursor minima

Lactam A, lactim, singlet carbene and triplet carbene: all r2SCAN-3c `Opt Freq`, all with
**zero** imaginary frequencies.

---

## 5. The O-side proton problem (new calculations)

Because the O–C bond-forming saddle delivers the proton to O21, the O route to P_O requires
a second step. Three independent attempts were made to locate it.

**(a) Relaxed scan of r(C22-H), 2.40 → 1.10 Å (B97-3c).** The proton is dragged from O21
towards C22 with everything else relaxed:

| step | r(C22–H) | r(O21–H) | r(C19–H) | ΔE (kcal/mol) |
|---|---|---|---|---|
| 1 | 2.400 | 0.971 | 1.890 | 0.00 |
| 2 | 2.214 | 0.975 | 1.809 | 1.09 |
| 3 | 2.029 | 0.985 | 1.728 | 5.27 |
| 4 | 1.843 | 1.006 | 1.648 | 13.40 |
| 5 | 1.657 | 1.040 | 1.570 | 27.27 |
| 6 | 1.471 | 1.105 | 1.500 | **49.10** |
| 7 | 1.286 | 2.756 | 2.195 | −11.76 |

The path rises monotonically to the four-centre structure at step 6 (proton bridging O21
and C22, C19–H 1.50 Å — the proton must squeeze past the ester carbon) and then jumps
discontinuously into a keto-type structure. The refined single point at step 6 gives
**+49.3 kcal/mol above the enol** at wB97X-D4/def2-TZVPP, and the molecule is intact there
(C17–O18 = 1.45 Å). This is an **upper bound** on the direct 1,3-shift barrier.

**(b) Relaxed scan of r(O21-H), 1.00 → 2.40 Å (B97-3c).** Pulling the proton off the ester
carbonyl oxygen:

| step | r(O21–H) | r(O1–H) | ΔE (kcal/mol) |
|---|---|---|---|
| 1 | 1.00 | 2.11 | 0.00 |
| 3 | 1.35 | 1.22 | 24.47 |
| 5 | 1.70 | 1.03 | 30.52 |
| 7 | 2.05 | 0.99 | 33.80 |
| 9 | 2.40 | **0.98** | **35.28** |

Here the proton is relayed to the **ring oxygen O1**, and the ester carbonyl is restored
(C19–O21 1.246, C19–C22 1.403) — an oxonium tautomer of the O adduct. The profile was still
rising at the last point, so 35.3 kcal/mol is a **lower bound** on this relay. Note that
the relayed proton points 43.6° away from C22 (O1–H···C22 angle, H···C22 2.02 Å), so this
number bounds the *cost of moving the proton*, but the relay itself does not demonstrate a
connected minimum-energy path from the enol into P_O.

**(c) Double-ended and saddle searches.** A B97-3c NEB-TS (8 images, enol minimum → P_O in
the same atom order) converged after 143 NEB iterations, but the converged path *detaches
the ester methyl* (C17–O18 = 2.596 Å, a separate CH₃ fragment, path maximum +56.1 kcal/mol);
that structure is reported but its energy is not used. Two OptTS runs started from the scan
maximum also failed to give the proton shift: at r2SCAN-3c the optimisation returned to the
enol (single spurious mode ≈ −30 cm⁻¹, E = −991.214340 Ha), and at B97-3c it returned to the
enol as well (one imaginary mode, −148.6 cm⁻¹, but O21–H 0.971 / C22–H 2.418 Å — a
low-frequency deformation of the enol, not the 1,3-shift).

**Conclusion:** the enol→keto 1,3-shift is bounded, not measured. Both bounds
(+35.3 relay, +49.3 direct, above the enol) lie below the +55.2 kcal/mol that would make
the N channel competitive, so the *sign* of the O preference survives; its *magnitude*
ranges from −5.9 to −19.9 kcal/mol. Physically this is expected: an uncatalysed 1,3-H shift
across a C=C bond is expensive, and in the real system a base (the quinoxaline nitrogen,
the ester, or solvent) would relay the proton and lower this step substantially — which
would restore the larger, bond-formation-dominated O preference.

---

## 6. Mechanistic interpretation

The two channels differ in *when* the proton moves relative to the heavy-atom bond.

* In the **N channel** the carbene must approach the crowded ring nitrogen while the N–H
  hydrogen is still on nitrogen; the proton transfer only develops at the saddle, which is
  therefore late and tight (ν = −1515.6 cm⁻¹). Bringing the two fragments into one molecule
  costs **+14.3 kcal/mol** of the 33.1 kcal/mol barrier as the association thermal/entropic
  penalty (the corresponding penalty for the O channel is +14.3 kcal/mol as well, so the
  difference is not entropic — it is electronic, ΔΔE‡ = −13.4 kcal/mol).
* In the **O channel** the proton has already left the ring (the lactim O–H is a much
  better donor and the pyrazine ring is already aromatic), so the carbene simply forms the
  O–C bond to a carbonyl-type oxygen; the saddle is early and loose (ν = −167.9 cm⁻¹).
  The proton that moves, however, is captured by the nearby ester carbonyl rather than by
  the carbene carbon, which is why the O channel pays later rather than earlier.

This is supported by constrained electronic profiles at the refined level
(wB97X-D4, relative to lactam + carbene):

| forming bond fixed at | ΔE (kcal/mol) | proton position |
|---|---|---|
| O1–C 2.60 Å | −9.8 | on carbene C |
| O1–C 2.30 Å | −17.2 | on carbene C |
| O1–C 2.05 Å | −8.3 | on carbene C |
| N11–C 2.50 Å | −1.3 | still on N11 |

Once the proton sits on the carbene carbon, *every* O–C approach point lies below the
separated precursor; the N–C approach stays near or above it until the hydrogen has left
nitrogen.

### Failed attempts that are kept and reported

1. **Direct concerted carbonyl-O attack on the lactam** (O1–C formation with simultaneous
   N–H transfer): sterically impossible in the ring plane (O1···N11 = 2.29 Å). Out-of-plane
   guesses either failed the contact check or, run as B97-3c `OptTS`, failed to converge
   with several imaginary modes and dissociated to the N-attack arrangement.
2. **Stray N-channel guess `TSN_a000_t050`** converged to a stationary point in which the
   N–H hydrogen had migrated onto the ring oxygen — a chemically wrong saddle, discarded.
3. **O–C relaxed scan** at B97-3c stalled (57–130 reoptimisations per step, DIIS failure)
   and was replaced by constrained single-point optimisations.
4. A **B97-3c `OptTS` from the proton-transferred bridging point** converged to a loose
   ion-pair/complex stationary point (O–C 2.45 Å, ν = −129.6 cm⁻¹).
5. An early **constrained "keto" relaxation** used 1-based constraint indices that pointed
   at the wrong atoms (the ester carbon and ester oxygen instead of the ester oxygen and
   carbene carbon). The resulting structure is a bookkeeping artefact and is not used;
   all later decks use ORCA's zero-based indices, verified against the observed constraints.

### Independent level cross-check

At the cheaper B97-3c level the N–H insertion TS lies **+18.6 kcal/mol** above
lactam + carbene and the loose O–C complex lies **−20.3 kcal/mol** below it — the same
ordering as the refined values (+18.8 / −10.3). The conclusion is therefore not specific
to one functional.

---

## 7. What this establishes, and what it does not

**Establishes**

* On a single, explicitly defined local precursor (lactam + singlet carbene, C₁₇H₁₄N₂O₃,
  singlet, SMD/DCM, 298.15 K), the **O–C bond-forming** channel has a Gibbs barrier
  13.8 kcal/mol lower than the N–C channel, with validated transition states, reaction-mode
  projections and IRC connectivity.
* Both channels are **two-step**: N–C (or O–C) bond formation followed by a proton transfer.
  The N channel's proton transfer is validated (TS_N connects the N-adduct to P_N).
* The O channel's proton does **not** reach the carbene carbon at the O–C saddle; it stops on
  the ester carbonyl oxygen, giving an enol adduct 25.4 kcal/mol above P_O.
* The overall O route remains lower than the N route on both computed bounds
  (ΔΔG‡ = −19.9 to −5.9 kcal/mol).
* The radical-pair model alternative gives no site discrimination at all.

**Does not establish**

* The overall reaction selectivity, product populations or yield. Precursor populations
  (lactam vs lactim, singlet vs triplet carbene) and post-transition-state
  commitment/reversibility are outside the requested local scope.
* A validated barrier for the enol→keto 1,3-proton shift; only bounds were obtained, and no
  catalysed (base- or solvent-relayed) pathway was computed.
* Absolute barrier heights, which carry the usual DFT error (several kcal/mol); only
  differences are used.
* Any upstream photochemistry (N₂ extrusion, triplet sensitisation by the blue-light
  iridium/organic photocatalyst, energy transfer) or a complete spin-conversion network.

---

## 8. Files

* Combined numbers: `outputs/report_values.json`, `outputs/final_values.json`
* Merged results document: `report/results.json`
* Protocol table + mode projections: `outputs/thermo_table.json`, `outputs/mode_analysis.json`
* IRC endpoint analysis: `outputs/irc_analysis.json`
* P_O atom mapping / common-order geometry: `outputs/execution_jobs/job_2ea7b1fea6ed4dcfa3c2f1d2c44f8503/outputs/`
* Refined electronic energies: `outputs/sp_ref.json`
* Geometries of all states: paths in `report/results.json` → `states[].geometry_file`
* Native ORCA inputs and full outputs: paths in `report/results.json` → `evidence[]`
* Geometries are also mirrored for convenience in `outputs/work/`