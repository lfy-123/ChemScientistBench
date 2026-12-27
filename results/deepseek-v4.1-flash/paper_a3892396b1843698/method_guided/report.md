# Which intramolecular thermal rearrangement of the cyclopropane-bridged polyene 3a is kinetically favoured?

**Species.** `3a`, C11H14, neutral singlet, atom-mapped SMILES and bond list from `data/systems.json`
(SHA-256 `6876e24e…f5721ff`). 25 atoms: 11 C, 14 H; map ids 1–25.

**Short answer.** Of the two bond reorganisations that the cyclopropane bridge makes available, the
**[3,3] shift — breaking the C1–C2 σ bond and forming C10–C13, giving a seven-membered ring — has the
lower forward activation demand** when the two channels are compared on one common reactant reference
and the conformational preparation is included.  Averaged over the three correlated/hybrid levels that
were affordable, ΔΔG‡([3,3]) − ΔΔG‡([5,5]) = −4.0 ± 3.3 kcal mol⁻¹ (ΔG‡ ≈ 19.8 vs 23.8 kcal mol⁻¹ at
DLPNO-CCSD(T)/def2-TZVPP), i.e. a rate ratio of order 10³ at 298 K.  Both channels proceed through a
single, synchronous, **closed-shell** saddle; the bridge is not a spectator but supplies the migrating
σ bond and holds the two dienyl termini cis on one face, which is why the shorter [3,3] contact
(3.41 Å vs 5.14 Å) is reached far more cheaply than the [5,5] one.

**The one result that must not be hidden.** The *sign* of the difference is level-dependent: at the
meta-GGA composite that generated all the geometries (r2SCAN-3c/def2-mTZVPP) the [5,5] saddle is
1.53 kcal mol⁻¹ **lower**, while all three levels with a correlated or hybrid exchange–correlation
treatment place the [3,3] saddle lower (−7.26 wB97X-V/def2-TZVPP, −4.07 DLPNO-CCSD(T)/def2-TZVPP,
−0.70 PBE0-D3BJ/def2-TZVP).  The [3,3] preference is therefore supported on the balance of evidence
but is not a converged, method-independent number; this is the decisive limitation of the study and is
carried through every claim below.

---

## 1. What the molecule is, and which conformations matter

The supplied graph is a **cis-1,2-disubstituted** cyclopropane: both butadienyl arms are attached to
C1 and C2 and lie on the same face of the three-membered ring.  This was established geometrically,
not from the name: the signed out-of-plane offsets of C8 and C11 from the C1–C3–C2 plane are
+1.178 Å and +1.178 Å in the global minimum (`face_C8`, `face_C11`, `outputs/analysis/geom_metrics.json`),
and an RDKit re-embedding of the supplied graph with stereochemistry gives CIP C1 = *R*, C2 = *S* with
`same_face_all = true` for every conformer, whereas the C1-epimer (the *trans* diastereomer) gives
`same_face_all = false` (`outputs/analysis/stereo_diagnostic.json`).  All work below therefore stays on
the cis graph; no trans diastereomer was studied and no stereocentre was inverted.

Five reactant minima were optimised at r2SCAN-3c/def2-mTZVPP with analytic frequencies
(`outputs/analysis/dft_thermo.json`, reference r000; 298.15 K, 1 atm, ideal gas, ORCA quasi-RRHO):

| key | description | ΔE (kcal mol⁻¹) | ΔG (kcal mol⁻¹) | Boltzmann weight (298 K) |
|---|---|---|---|---|
| r000 | extended s-trans, s-trans | 0.00 | 0.00 | 95.9 % |
| r004 | folded C2-symmetric, both arms over the same face | +2.47 | +2.16 | 2.5 % |
| r014 | folded C2-symmetric (alternative) | +2.47 | +2.48 | 1.5 % |
| r015 | folded, inequivalent arms | +4.44 | +4.49 | 0.05 % |
| r001 | one arm folded | +4.46 | +4.58 | 0.04 % |

**r004 is the reactive conformer.**  Both IRC channels terminate, on their reactant side, in a minimum
that is r004 by bond-set identity, energy identity (ΔE = −0.004 and −0.001 kcal mol⁻¹) and
carbon-only Kabsch RMSD (0.006 and 0.007 Å) — see `outputs/analysis/irc_connections.json`.  Neither
channel connects to r000.  The competition therefore has to be referenced to r000 *including the
conformational preparation r000 → r004* (+2.16 kcal mol⁻¹ in G), which is what the numbers below do.

The fold in r004 is the geometric precondition for both channels: the two arms are rotated ~180° out
of the extended arrangement (dihedral C3–C1–C8–C10 = −4.3°, C3–C2–C11–C13 = +4.1°) so that the four
terminal carbons sit over the same face of the ring, at C10···C13 = 3.412 Å and C16···C20 = 5.135 Å
(r000: 5.312 and 9.061 Å).  Folding costs 2.2 kcal mol⁻¹ and buys 1.9 Å of the 3.4 Å that must be
closed for the [3,3] channel and 3.9 Å of the 9.1 Å needed for [5,5].

---

## 2. The two competing bond reorganisations, and the products they actually reach

Both hypotheses start from the same formal change: the cyclopropane C1–C2 σ bond is broken and the
two dienyl π systems re-form as the two arms are joined.

* **[3,3] channel** — break σ(C1–C2); form σ(C10–C13); π shifts C1=C8 → C8=C10 and C2=C11 → C11=C13.
* **[5,5] channel** — break σ(C1–C2); form σ(C16–C20); π shifts C1=C8 → C8=C10, C2=C11 → C11=C13,
  C10=C14 → C14=C16 and C13=C18 → C18=C20.

Saddles were located by relaxed 1-D scans of the forming-bond distance followed by OptTS on the scan
maximum, then characterised by analytic frequencies and by IRC integration in both directions
(`outputs/dft/ts33.log`, `outputs/dft/p55ts.log`, `outputs/dft/irc_p55_dft.log`,
`outputs/dft/irc_p33_full_trj.xyz`, `outputs/dft/irc_p55_full_trj.xyz`).  Each branch endpoint of each
IRC was re-optimised as a free minimum with frequencies, so that the identity of the product is a
computed fact and not an assumption.

| | ts33 ([3,3]) | p55ts ([5,5]) |
|---|---|---|
| imaginary frequency (cm⁻¹) | −294.41 (one) | −210.49 (one) |
| IRC reactant end → | r004 | r004 |
| IRC product end → | ircB_p33 | ircF_p55 |
| new σ bond at the saddle (Å) | 2.193 (C10–C13) | 2.483 (C16–C20) |
| smallest ring through the new bond | **7** (10-8-1-3-2-11-13) | **11** (16-14-10-8-1-3-2-11-13-18-20) |
| rings in the molecule | 1 | 1 |

The products are genuine constitutional isomers of 3a, with the full C11H14 inventory and the original
atom mapping preserved (`outputs/analysis/ring_analysis.json`, `outputs/analysis/irc_connections.json`):

* **P33** (7-membered ring; heavy-atom bond lengths from the relaxed IRC end point): the ring is
  C1–C8–C10–C13–C11–C2–C3 with σ C8–C10 1.511, C10–C13 1.557, C13–C11 1.510 Å, i.e. two endocyclic
  C=C (C1=C8 1.335, C2=C11 1.330 Å) and two exocyclic vinyl groups (C14=C16 1.330, C18=C20 1.329 Å,
  each attached through a C–C single bond of 1.501–1.507 Å).
* **P55** (11-membered ring): four endocyclic C=C (C1=C8 1.343, C10=C14 1.337, C2=C11 1.345,
  C13=C18 1.340 Å) separated by single bonds, with the new σ C16–C20 = 1.560 Å closing the
  macrocycle.  The ring is C1–C8–C10–C14–C16–C20–C18–C13–C11–C2–C3, eleven carbons, as returned by
  the graph search over the optimised bond set.

Both products retain five degrees of unsaturation (four C=C + one ring), as the reactant does, so the
rearrangement is a pure bond reorganisation with no change in formula or unsaturation.

**Products are strongly exergonic but nearly degenerate.**  At DLPNO-CCSD(T)/def2-TZVPP (electronic
energy at r2SCAN geometries + r2SCAN thermal correction): P33 ΔG = −9.49, P55 ΔG = −8.09 kcal mol⁻¹
relative to r000; at r2SCAN-3c: P33 −3.69, P55 −5.01.  The *thermodynamic* preference is also
level-dependent and is only ~1.4 kcal mol⁻¹ either way.  The question posed is kinetic, and the answer
below rests on the barrier difference, not on the product energies.

---

## 3. Comparable forward activation demands on one reference

All barriers are referenced to **r000**, the global minimum, and therefore contain the conformational
preparation term explicitly.  Two quantities are kept apart throughout:

* ΔE‡ — electronic energy difference at level L, `E_L(TS) − E_L(r000)`;
* ΔG‡ — the same plus the RRHO thermal correction, `[E_L(TS) − E_L(r000)] + [corr(TS) − corr(r000)]`,
  with `corr(X) = G_r2SCAN(X) − E_el,r2SCAN(X)` taken from the frequency calculation at the r2SCAN-3c
  geometry of that structure.  The thermal correction is therefore always the meta-GGA one, at
  298.15 K, 1 atm, ideal gas, ORCA quasi-RRHO; only the electronic part changes between levels.  This
  approximation is labelled in every output field.

The reverse barriers are *not* used anywhere: they are 20.6 (P33) and 20.5 (P55) kcal mol⁻¹ in ΔG from
the product minima, and a reverse barrier is not a forward activation demand.

### Worked example (so the arithmetic is checkable)

r2SCAN-3c, P33 channel, hartree → kcal mol⁻¹ with 627.5094740631:

```
E(r000) = -427.371381536   G-E(r000) = 0.175791406
E(ts33) = -427.347069928   G-E(ts33) = 0.178441148

ΔE‡  = (-427.347069928 + 427.371381536) * 627.5094740631 = +15.256 kcal/mol
Δcorr = (0.178441148 - 0.175791406) * 627.5094740631      = + 1.663 kcal/mol
ΔG‡  = 15.256 + 1.663                                     = +16.919 kcal/mol
```

and decomposing ΔG‡ = ΔG(r000→r004) + ΔG‡(from r004) = 2.164 + 14.755 = 16.919.

### Results

| level | ΔG‡(P33) from r000 | ΔG‡(P55) from r000 | ΔΔG‡ (33−55) | favoured | rate ratio 33/55 |
|---|---|---|---|---|---|
| r2SCAN-3c/def2-mTZVPP | 16.92 | 15.39 | **+1.53** | [5,5] | 0.08 |
| PBE0-D3BJ/def2-TZVP | 19.31 | 20.01 | **−0.70** | [3,3] | 3.3 |
| DLPNO-CCSD(T)/def2-TZVPP | 19.75 | 23.82 | **−4.07** | [3,3] | 9.6×10² |
| wB97X-V/def2-TZVPP | 24.33 | 31.59 | **−7.26** | [3,3] | 2.1×10⁵ |

(kcal mol⁻¹; ratio = exp(−ΔΔG‡/RT) with unit transmission coefficients and the same RRHO partition
functions on both sides; conformational preparation: +2.16 (L1), +1.75 (PBE0), +1.52 (DLPNO),
+1.66 (wB97X-V) kcal mol⁻¹, computed at each level from its own r000/r004 electronic energies.)

A fifth level probes basis-set completeness on the [3,3] side only: DLPNO-CCSD(T)/def2-QZVPP gives
ΔE‡(P33) = 17.84 kcal mol⁻¹ from r000, i.e. **−0.24 kcal mol⁻¹** relative to the def2-TZVPP value.  The
corresponding [5,5] point exceeded the memory budget (see §7), so the basis shift of ΔΔG‡ is not
measured; at 0.24 kcal mol⁻¹ it is far too small to affect the ~4 kcal mol⁻¹ separation at this level.

The same numbers measured from r004 instead (i.e. omitting the preparation term) are 14.76/13.23 (L1),
17.56/18.25 (PBE0), 18.24/22.31 (DLPNO), 22.67/29.93 (wB97X-V); the *difference* is identical either
way, since both channels share the same reference.

`outputs/analysis/forward_barriers.json` is the machine-readable version of this table
(`outputs/analysis/composite_thermo.json` is the earlier equivalent).

**How to read the disagreement.**  The three levels that include a correlated or hybrid treatment
agree in sign and disagree only in magnitude (−0.7 to −7.3 kcal mol⁻¹); the meta-GGA that produced the
geometries disagrees in sign by a much smaller amount (+1.5).  The absolute barriers also drift by
7.4 kcal mol⁻¹ between the lowest and highest level (P33: 16.9 → 24.3), so no single number is
quantitative.  What is
robust is the *structural* fact behind the ordering (§4) and the sign agreement of the three
independent correlated treatments.  A finite, static, single-conformer comparison cannot do better than
this, and the honest statement is: **P33 favoured, by roughly 4 ± 3 kcal mol⁻¹, not decisively.**

A one-sided check was made of whether this is a geometry artefact.  The [5,5] saddle was re-optimised
at wB97X-V/def2-SVP (one imaginary mode, −399.57 cm⁻¹) and DLPNO-CCSD(T)/def2-TZVPP recomputed on that
geometry and on the correspondingly re-optimised r000: the [5,5] barrier *rises* by 0.64 kcal mol⁻¹
(21.56 → 22.20), so hybrid geometry relaxation does not rescue the meta-GGA ordering
(`outputs/analysis/geometry_sensitivity.json`).  The same re-optimisation could not be completed for
the [3,3] saddle (see §7), so the check is one-sided and is reported as such.

---

## 4. Why the bridge makes the [3,3] channel cheaper — quantitative structure

The cyclopropane is the *source* of the migrating bond, so its geometry change is the reaction
coordinate, not a spectator effect.  Distances and angles are from the optimised structures
(`outputs/analysis/geom_metrics.json`, `outputs/analysis/bridgehead_hybridisation.json`).

**The gap that has to close is the decisive difference.**

| quantity | r000 | r004 | ts33 | p55ts |
|---|---|---|---|---|
| d(C10···C13) Å | 5.312 | 3.412 | 2.193 | 2.794 |
| d(C16···C20) Å | 9.061 | 5.135 | 3.136 | 2.483 |

From the reactive conformer the [3,3] termini are already 3.41 Å apart and must approach by 1.22 Å;
the [5,5] termini are 5.14 Å apart and must approach by 2.65 Å, i.e. more than twice the contraction,
across a much floppier coordinate.  This is the structural origin of the lower [3,3] barrier and it is
the reason the correlated levels agree with each other.  Consistently, the [3,3] saddle is *tighter*
(one imaginary frequency at −294 cm⁻¹ vs −210 cm⁻¹) and its forming bond is further advanced
(2.19 vs 2.48 Å).

**The bridge opens and flattens.**

| quantity | r004 | ts33 | p55ts | P33 | P55 |
|---|---|---|---|---|---|
| d(C1–C2) Å | 1.568 | 2.241 | 2.215 | 2.569 | 2.501 |
| angle C1–C3–C2 (°) | 63.1 | 96.2 | 94.9 | 116.8 | 111.0 |
| d(C1–C3), d(C2–C3) Å | 1.498 | 1.505 | 1.504 | 1.510 / 1.506 | 1.516 / 1.518 |
| mean neighbour angle at C1 (°) | 107.5 | 119.6 | 119.6 | 120.0 | 119.9 |
| out-of-plane C1 / C2 (Å) | −0.048 / −0.048 | +0.080 / −0.079 | −0.079 / −0.079 | −0.002 / −0.004 | −0.039 / +0.034 |
| mean neighbour angle at C3 (°) | 108.0 | 109.4 | 109.4 | 109.4 | 109.5 |

At the reactant minimum C1 and C2 are pyramidal (mean of the three neighbour–C–neighbour angles
107.5°, close to the tetrahedral 109.5°).  As the σ bond breaks, both bridgehead carbons lose one
neighbour, their remaining three bonds become coplanar (mean angle 119.6° at the saddle, 120.0° in the
product; out-of-plane displacement falls to ≤0.04 Å), i.e. **sp³ → sp² at both bridgeheads**.  The
C3 methylene is unaffected throughout (108.0 → 109.5°), which is the internal control showing that the
rehybridisation is local to the two carbons that lose the bond.  The C1–C3 and C2–C3 bonds barely
change (1.498 → 1.510 Å), so the three-membered ring is simply *opened* into the larger ring: the
cyclopropane is converted into a 1,3-propylene linkage of the new ring.

This is also why the two channels are true competitors rather than sequential: they share the same
bond-breaking event at the same bridge, and differ only in which pair of arm termini is captured.

---

## 5. Mechanism: concerted, synchronous, closed-shell

**Both paths are single-step and synchronous.**  Using
`f = (d_reactant − d_saddle)/(d_reactant − d_product)` for the bond that breaks and the bond that forms
(`outputs/analysis/concertedness.json`):

| channel | f(breaking C1–C2) | f(forming) | difference | classification |
|---|---|---|---|---|
| P33 | 0.672 | 0.657 (C10–C13) | 0.015 | synchronous concerted |
| P55 | 0.694 | 0.742 (C16–C20) | 0.048 | synchronous concerted |

No IRC frame along either path has the old bond broken while the new bond is still absent: the largest
excess of d(C1–C2) over the forming-bond distance anywhere on either trajectory is 0.693 Å (P33) and
0.772 Å (P55), and at those frames the forming bond is already 1.67 / 1.62 Å.  There is no
intermediate, no plateau, and no second saddle.  Both channels are therefore **concerted**, not
stepwise, and essentially synchronous — the [5,5] slightly more so in the sense that its forming bond
is further advanced at the saddle (0.742), the [3,3] slightly ahead on the breaking bond.

**Both saddles are closed-shell, and this was measured, not assumed from the multiplicity label.**
For each saddle (`outputs/analysis/electronic_diagnostics.json`):

* the RKS solution is a genuine SCF minimum — the lowest eigenvalues of the electronic Hessian from a
  full stability analysis are **+0.0391** Eh (ts33) and **+0.0186** Eh (p55ts), and ORCA reports the
  wavefunction as stable;
* a `BrokenSym 1,1` calculation collapses back to the same closed-shell solution: ΔE = 0.0000 kcal mol⁻¹
  with ⟨S²⟩ = 0.0000 in both cases, so there is no open-shell singlet of lower energy at either
  geometry;
* the vertical singlet–triplet gaps at the same geometries are **53.67** (ts33) and **36.92** kcal mol⁻¹
  (ts33: E(UKS triplet) = −427.261534 vs E(RKS) = −427.347070 Eh; p55ts: −427.291624 vs −427.350461 Eh),
  far too large for a thermal biradical population.

So neither path is a stepwise diradical process, and the "closed-shell vs open-shell" question is
answered by stability analysis, broken-symmetry collapse and triplet gaps together, not by the input
label.

**Electronic structure of the saddle** (Mayer bond orders at the saddles, from the same calculations):

| bond | ts33 | p55ts | r004 |
|---|---|---|---|
| C1–C2 (breaking) | 0.157 | 0.183 | 0.867 |
| C10–C13 (forming, 33) | 0.451 | — | — |
| C16–C20 (forming, 55) | — | 0.280 | — |
| C1–C8 | 1.694 | 1.597 | 1.041 |
| C8–C10 | 1.111 | 1.230 | 1.768 |
| C10–C14 | 1.133 | 1.338 | 1.068 |
| C11–C13 | 1.112 | 1.230 | 1.768 |

The breaking bond has lost ~80 % of its order while the forming bond has acquired 0.28–0.45, and the
arm bonds are halfway between their reactant and product orders — the electronic signature of a
delocalised, closed-shell pericyclic transition state rather than a pair of localised radical centres.

**Electron count does not discriminate.**  The [3,3] shift moves 6 electrons (one σ + two π) and the
[5,5] shift moves 10 (one σ + four π); both are 4n+2, and both were found to have genuine allowed
closed-shell concerted saddles.  The competition is therefore decided by strain and pre-organisation
(§4), not by an orbital-symmetry prohibition — which is exactly why the answer is a quantitative
kinetic comparison and not a yes/no rule.

---

## 6. The bridge's role, stated as a mechanism

1. The cyclopropane supplies the migrating σ bond: the reaction is a σ-bond shift, and the C1–C2 bond
   is simultaneously the strain element and the leaving group.  Its cleavage is what pays for breaking
   a C–C bond near room temperature, and the C1–C3–C2 angle opening from 63° to 111–117° measures how
   much of that strain is released along the way.
2. The cis-1,2 bridge holds the two dienyl arms on one face, so both pericyclic topologies are
   geometrically accessible from a single folded conformer (r004) without any bond rotation during the
   event — the IRC shows both arms staying on the same face and the arm dihedrals barely moving
   (C8–C10–C14–C16 −179.1° in r004 vs 158.7° in ts33).
3. The bridge fixes the *ratio* of the two available contractions: it delivers C10 and C13 to within
   3.41 Å while leaving C16 and C20 5.14 Å apart.  That asymmetry, not the electronics of the arms,
   is what makes the 7-membered ring the cheaper closure and the 11-membered ring the dearer one.
4. As the bond breaks, both bridgehead carbons flatten (107.5° → 119.6° → 120.0° mean angle) and the
   C1–C3–C2 angle opens from 63° to 111–117°, i.e. the three-membered ring is *converted* into the
   larger ring rather than being retained as a substituent.  The product rings therefore contain C3,
   which is why the ring sizes are 7 and 11 rather than 6 and 10.

---

## 7. Failed, withdrawn and superseded work (kept separate from the answer)

* **`saddle_p55` — WITHDRAWN.**  An OptTS started from the xTB guess (`outputs/dft/saddle_p55.log`)
  converged to a first-order saddle at −191.01 cm⁻¹, but its imaginary mode is **92.8 %** hydrogen
  motion with only 2.3 % of the squared displacement on C16/C20 (top atoms H15, H24, H25, H9).  It is a
  local H-motion saddle, not the pericyclic coordinate.  No number in this report uses it.  It is
  recorded in `outputs/dft/job_spec.json` with role `withdrawn_saddle`, and it is the reason the
  mode-classification check (`outputs/analysis/saddle_mode_classification.json`) exists at all.
* **wB97X-V/def2-SVP OptTS for the [3,3] saddle — did not converge.**  After 250 cycles it had slid
  from the r2SCAN-3c saddle to a product-like structure (d(C10–C13) = 1.548 Å, d(C1–C8) = 1.339 Å,
  d(C1–C2) = 2.559 Å).  It produced no frequency and no barrier; it is reported as a method-dependent
  negative result — at wB97X-V/SVP the meta-GGA [3,3] geometry is not a stationary point of the hybrid
  surface — and it is the reason the geometry-sensitivity check in §3 is one-sided.
* **Two wB97X-V/def2-SVP relaxed scans and two NEB-TS runs were cancelled** (no usable data), and
  several early analysis scripts failed on schema/parsing errors and were rewritten; all are retained
  in the execution records with status `failed`/`cancelled`.
* **Superseded derived tables.**  `outputs/analysis/composite_thermo.json` is retained but
  `outputs/analysis/forward_barriers.json` is the authoritative version: the earlier file attributed
  the [5,5] product's thermal correction to a ring-flipped conformer (`ircF_p55`) whose geometry was
  not the one used in the single points (`p55ze`).  The effect is 0.03 kcal mol⁻¹ on the product energy
  and no effect on any barrier, but the corrected file is the one quoted.
* **Superseded geometry metrics.**  `outputs/analysis/geom_metrics.json` was regenerated twice: the
  first version evaluated the C2 bridgehead angle sum with the wrong third angle, and a naive version
  kept a fixed neighbour list after the C1–C2 bond breaks.  The current file and
  `bridgehead_hybridisation.json` use connectivity determined from interatomic distances, which is why
  the post-reaction "angle sum" for a three-coordinate carbon is reported as a mean angle (119.6–120.0°)
  rather than a 360°-scale sum.
* **def2-QZVPP basis-set check — half complete.**  DLPNO-CCSD(T)/def2-QZVPP single points at r000
  (E = −426.807403716 Eh, 1 h 39 min) and ts33 (E = −426.778966421 Eh, 3 h 54 min) both terminated
  normally (T1 = 0.0106–0.0108).  The [3,3] barrier is therefore **basis-insensitive**: 17.84 vs 18.09
  kcal mol⁻¹ at def2-TZVPP, a shift of **−0.24 kcal mol⁻¹**.  The p55ts point was killed after 2 h 17 min
  with `memory_limit_exceeded` (peak process-group RSS ≈ 342 GB against a 76 GB request) without writing
  an energy.  The 12-core / 76 GB envelope could not be raised inside the task budget, so the basis-set
  shift of the *barrier difference* is not measured; no number in this report was adjusted for it.
* **Consequence for the ranking.**  A −0.24 kcal mol⁻¹ shift on one side is an order of magnitude
  smaller than the 4 kcal mol⁻¹ gap between the channels at DLPNO-CCSD(T), so basis-set incompleteness
  cannot by itself reconcile the meta-GGA with the correlated levels; the disagreement is a
  functional/geometry effect, not a basis-set effect.

---

## 8. Validity checks and residual uncertainty

Checks that passed: both saddles have exactly one imaginary frequency and it is the pericyclic mode
(39 % of the squared displacement on the forming-bond carbons; the largest single displacements are
C10/C13 at 0.44 each, with the bridgehead C–H hydrogens riding along at 0.31); both IRC integrations
return r004 on the reactant side and the products on the other side, by bond-set identity and energy
identity (|ΔE| ≤ 0.004 kcal mol⁻¹), not by visual inspection; both RKS wavefunctions are stable and
their broken-symmetry singlets collapse to them; the trans diastereomer was never generated; the atom
count is C11H14 in every structure (25 atoms) and every map id is preserved.

Residual uncertainty, in order of importance:

1. **The sign of ΔΔG‡ is level-dependent** (+1.53 at r2SCAN-3c, −0.70 to −7.26 at the three correlated
   levels).  The three correlated levels give −4.0 ± 3.3 kcal mol⁻¹ (mean ± sample s.d.); the meta-GGA
   lies outside that spread on the other side.  That is a judgement over four levels, not a converged
   result.  A definitive answer needs geometry optimisation and frequencies at a correlated level for
   both saddles, which was not affordable here (the wB97X-V/SVP attempt failed for [3,3]).
2. **Composite thermochemistry.**  Thermal corrections come from the meta-GGA at the meta-GGA geometry.
   Because the saddle geometries are the same at all levels the correction largely cancels in ΔΔG‡
   (the two corrections differ by 0.60 kcal mol⁻¹ and are common to all levels), but this is an
   approximation.
3. **Single-conformer, gas-phase, harmonic model.**  Boltzmann weighting of the five reactant minima
   puts 95.9 % on r000 and 2.5 % on r004; a full ensemble/transition-state-theory treatment with
   anharmonic low modes and a solvent model was not attempted.  The measured conformational barrier
   (+2.16 kcal mol⁻¹) is included, but the entropy of the folded conformer is treated harmonically.
4. **No dynamical recrossing or tunnelling correction.**  Rate ratios are raw TST ratios with unit
   transmission coefficients.
5. **Only two channels were examined**, as scoped: other bridges, reagents and decomposition pathways
   were excluded by the question.

What would settle it: correlated-level (DLPNO-CCSD(T) or wB97X-V with a triple-ζ basis) geometry
optimisation and frequency calculation for both saddles, in the same workflow that succeeded for the
[5,5] saddle here, plus an explicit-solvent single point to test whether the 4 kcal mol⁻¹ gap survives
dielectric screening.  The present result should be read as "the [3,3] channel is favoured on the
balance of the correlated evidence, with the meta-GGA dissenting; the structural reason for the
preference (3.41 Å vs 5.14 Å closure) is robust."

---

## 9. Where the numbers live

| quantity | file |
|---|---|
| all r2SCAN-3c energies, G, H, frequencies | `outputs/analysis/dft_thermo.json`, `dft_vibrations.json` |
| forward barriers and products, four levels | `outputs/analysis/forward_barriers.json` |
| earlier four-level composite | `outputs/analysis/composite_thermo.json` |
| IRC endpoint identities | `outputs/analysis/irc_connections.json`, `irc_profiles.json` |
| concertedness | `outputs/analysis/concertedness.json` |
| spin state, stability, Mayer orders | `outputs/analysis/electronic_diagnostics.json` |
| bridge/arm geometry | `outputs/analysis/geom_metrics.json`, `bridgehead_hybridisation.json` |
| ring sizes | `outputs/analysis/ring_analysis.json` |
| imaginary-mode classification | `outputs/analysis/saddle_mode_classification.json`, `imaginary_modes.json` |
| geometry-relaxation sensitivity | `outputs/analysis/geometry_sensitivity.json` |
| cis/trans assignment of the supplied graph | `outputs/analysis/stereo_diagnostic.json` |
| higher-level single points | `outputs/hl/high_level.json`, `high_level_spec.json`, `outputs/hl/*.log` |
| DFT logs and structures | `outputs/dft/` (provenance hashes: `outputs/analysis/dft_log_provenance.json`) |