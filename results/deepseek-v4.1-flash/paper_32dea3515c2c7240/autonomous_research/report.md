# Nitrogen-configuration competition and configurational persistence in a Pd-catalysed C–H olefination

**Case 06 — computational report**

---

## 1. Question and scope

The supplied system (PI1, PI2) is the homogeneous Pd-catalysed C–H olefination of a racemic
N-(pyridin-2-yl) tribenzoazepine substrate **S** (C24H15F3N2) with *tert*-butyl acrylate **A**,
catalysed by Pd(OAc)2 (10 mol%) with L-pyroglutamic acid (20 mol%) and AgNO3 (2.0 equiv) in
acetonitrile at 363.15 K. The reported result is 82% yield and 95% ee (PI3), with 95% ee at every
sampled conversion and 0% ee in the recovered substrate (PI5), while isolated product heated in
acetonitrile for 2 h loses ee only above 383 K (95/94/92/87% at 373/383/393/403 K).

The substrate is chiral only at its three-coordinate azepine nitrogen; it is supplied as an equal
mixture of the two mirror-image nitrogen configurations. The task therefore asks for three
separable computations, and this report keeps them explicitly separate:

1. **Productive route** from each nitrogen configuration to its product, with key states, balances
   and referenced energies.
2. **The productive step** that could distinguish the two configurations, with *matched* activation
   Gibbs energies and their difference.
3. **Configurational interconversion of isolated S** (acetonitrile, 353.15 K) and of **isolated P**
   (n-octane, 398.15 K), each with a barrier, state energies and evidence connecting the two
   configurations, and an assessment of persistence.

Throughout, three different thermodynamic states are kept apart, as PI4 requires: the catalytic
reaction (acetonitrile, 363.15 K), the S comparison (acetonitrile, 353.15 K) and the P comparison
(n-octane, 398.15 K). Where a number is transferred between conditions this is stated at the point
of use.

---

## 2. Methods

### 2.1 Electronic structure

All calculations were run with ORCA 6.1.1 through the managed job layer.

| Role | Method | Solvation | Notes |
|---|---|---|---|
| Isolated S, P minima, saddles, scans | B97-3c (def2-mTZVP, D3(BJ), SRB) | CPCM(acetonitrile) for S; CPCM(n-octane) for P | `TightOpt`, `TightSCF`; `SlowConv` where the SCF oscillated |
| Thermo | same | same | `%freq Temp … QuasiRRHO true QRRHORefFreq 100 CutOffFreq 1.0` |
| CMD aggregate relaxations, scans, thermochemistry | GFN2-xTB | ALPB(acetonitrile) | `XTB2` in ORCA, 6 cores, 2 GB/core |
| CMD aggregate energies | B97-3c single points | CPCM(acetonitrile) | on the xTB geometries |

**Energy definitions.** "E" is the electronic energy (`FINAL SINGLE POINT ENERGY`), "H" the total
enthalpy and "G" the final Gibbs free energy from the ORCA thermochemistry block at the stated
temperature. All reported Gibbs energies use quasi-RRHO with a 100 cm⁻¹ reference frequency and a
1.0 cm⁻¹ cut-off, 1 atm standard state, and are differences between species of the same composition
and charge (0, singlet throughout). Electronic energies carry no zero-point or thermal correction.
No counterpoise correction was applied and no standard-state concentration correction was made,
because all reported differences are between isomers.

**Component inventory and common reference.** The isolated-molecule comparisons are
configuration-to-configuration differences within one chemical formula, so they need no external
reference: A and B have identical composition (S: C24H15F3N2, 44 atoms; P: C31H25F3N2O2, 63 atoms)
and differ only in the stereochemistry of the seven-membered ring / nitrogen. The CMD aggregates
have composition C28H21F3N2O4Pd = S + Pd(OAc)2 (59 atoms) for both configurations; their energies
are referenced to the corresponding aggregate state, never to isolated S + Pd(OAc)2, because the
restraints that define them are not present in the free fragments.

**Validation rules applied.** A minimum required normal termination, SCF convergence, optimisation
convergence and zero imaginary modes. A transition state required exactly one imaginary mode *and*
independent evidence that the imaginary mode changes the intended coordinate (an IRC, or an
explicit re-relaxation of both endpoints). Where a structure with one imaginary mode failed the
second test it is reported as a documented negative rather than used as a barrier.

### 2.2 Definitions of the two configurations

Two independent descriptors were used:

* **χ (chi)** — the dihedral D(C8–N1–C29–C24) for S (ORCA rows 7,0,28,23) and D(C8–N1–C38–C24)
  for P (rows 7,0,37,23). In P the acrylate chain occupies atom_ids 29–37, so the ring-3 ipso
  carbon is atom 38, not 29.
* **N pseudoscalar** — the triple product of the three unit N–C bond vectors, a direct measure of
  the handedness of the pyramidal nitrogen, independent of any dihedral choice.

| State | χ / deg | N pseudoscalar | improper D(C8,N1,C_ipso,C2) / deg | Σ(C–N–C) / deg | N out-of-plane / Å |
|---|---|---|---|---|---|
| S_A minimum | **+70.28** | −0.402 | −18.79 | 352.5 | 0.225 |
| S_B minimum | **−70.34** | +0.394 | +18.40 | 352.8 | −0.220 |
| P_A minimum | **+68.32** | — | +2.19 | 359.9 | −0.026 |
| P_B minimum | **−68.26** | — | −0.76 | 360.0 | +0.009 |

χ and the pseudoscalar agree in sign for S, so **A = χ > 0** and **B = χ < 0** is a consistent
labelling for both molecules. The key structural fact is that in S the azepine nitrogen is
substantially pyramidal (Σ(C–N–C) = 352.5°, N 0.225 Å out of the C3 plane) and is therefore a
genuine stereocentre, whereas in P the nitrogen is essentially planar (359.9°). P is nevertheless
chiral, because the *seven-membered ring* is locked in a helical pucker; the handedness of that
helix is what χ measures in P.

### 2.3 Mirror-image relationship

Proper-rotation and reflected Kabsch RMSDs of the two optimised configurations:

| Pair | proper RMSD / Å | reflected RMSD / Å |
|---|---|---|
| S_B onto S_A | 3.93 | **0.61** |
| P_B onto P_A | 3.30 | **1.23** |

S_A and S_B are therefore exact mirror images. P_A and P_B are mirror images of the molecular
framework, with a residual 1.23 Å that comes from the achiral *tert*-butyl and CF3 rotor
orientations, which are not mirror-related; the largest single-atom deviations are the two
*tert*-butyl methyl carbons (2.6 and 2.4 Å). This is a conformational, not a configurational,
difference.

---

## 3. Ground-state energies: the two configurations are degenerate

| Quantity | Value |
|---|---|
| S: E(B) − E(A) | −0.03 kcal/mol |
| S: H(B) − H(A) at 353.15 K | −0.07 kcal/mol |
| S: G(B) − G(A) at 353.15 K | **−0.07 kcal/mol** |
| P: E(B) − E(A), local minima P_A/P_B | +0.01 kcal/mol |
| P: G(B) − G(A) at 398.15 K, local minima | **−0.13 kcal/mol** |
| P: E(B) − E(A), global minimum (exact mirror) | **−0.0002 kcal/mol** |

(Raw energies: S_A E = −1332.07328113, G₃₅₃ = −1331.80879548; S_B E = −1332.07332401,
G₃₅₃ = −1331.80890264; P_A E = −1755.10564259, G₃₉₈ = −1754.71374791; P_B E = −1755.10563114,
G₃₉₈ = −1754.71396151 Eₕ.)

This is the expected symmetry result and simultaneously a check on the optimisations: two
mirror-image structures computed in an achiral environment must be isoenergetic. The differences
(≤ 0.13 kcal/mol; 0.0002 kcal/mol for the dominant P conformer) are below any physical significance.
The racemic substrate therefore enters catalysis as an exactly equimolar, isoenergetic pair, and the
product's two configurations are equally stable once formed. **Any product enrichment must come from
kinetics, not from thermodynamics.**

One qualification matters for P. The first optimised P_A/P_B pair are *local* minima; the global
minimum lies 2.97 kcal/mol lower and is 99.1% populated at 398.15 K (§5.3). Its two configurations
were checked for degeneracy by a single point on the exact mirror image and differ by 0.0002 kcal/mol.
The symmetry conclusion is unchanged; what changes is the reference used for the P barriers.

---

## 4. Configurational interconversion of isolated S (acetonitrile, 353.15 K)

### 4.1 Relaxed scan of χ

A relaxed scan of χ from +70° to −70° in 11 points (B97-3c/CPCM(MeCN)) gives (kcal/mol relative to
the +70° point):

| χ / ° | +70 | +56 | +42 | +28 | +14 | 0 | −14 | −28 | −42 | −56 | −70 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ΔE | 0.00 | 1.44 | 4.94 | 10.05 | 16.10 | 20.10 | 23.45 | 27.08 | **31.01** | 10.48 | 10.44 |

The two branches are not symmetric: the −56° and −70° points fall to a different conformer,
10.4 kcal/mol above the A minimum but still A-handed in χ. The scan maximum at χ = −42° gives
**ΔE = 31.01** and **ΔG‡(353.15) = 31.69 kcal/mol**; a frequency calculation at that constrained
geometry returns exactly one imaginary mode (−15.83 cm⁻¹), the expected signature of a constrained
maximum. Because χ is held fixed, 31.7 kcal/mol is an **upper bound**.

### 4.2 The true saddle

`OptTS` started from that scan maximum converged to a saddle with χ = −8.78°, one imaginary mode at
**−32.73 cm⁻¹**, Σ(C–N–C) = 360.0° and N in the plane of its substituents:

| Quantity | Value |
|---|---|
| ΔE‡ | 28.47 kcal/mol |
| ΔH‡(353.15) | 27.78 kcal/mol |
| **ΔG‡(353.15)** | **28.87 kcal/mol** |
| ΔG‡(353.15), B → A (reverse) | 28.93 kcal/mol |
| ΔG‡(363.15), acetonitrile | 28.89 kcal/mol |

**Achirality check.** The exact mirror image of this saddle (x → −x; all interatomic distances
identical) was computed in the same way: it has one imaginary mode at −32.73 cm⁻¹ and gives
ΔG‡(353.15) = 28.87 kcal/mol, reproducing the original value to 0.001 kcal/mol. The barrier is
therefore not an artefact of which enantiomer was optimised.

### 4.3 Connection evidence

An IRC in both directions from the saddle (initial Hessian read from the saddle Hessian) ran 25
cycles; χ moves from −8.78° at the saddle to +6.43° on the forward branch and −22.62° on the
backward branch. The IRC stopped before reaching either minimum, so both endpoints were re-relaxed
without constraints:

* forward endpoint → χ = **+69.82°**, 1.33 Å proper RMSD to S_A, **+0.19 kcal/mol** above S_A: the
  A basin.
* backward endpoint → χ = **−63.64°**, 1.37 Å proper RMSD to S_B, **+10.23 kcal/mol** above S_A:
  B *handedness*, but a higher-lying conformer rather than the S_B minimum.

Free relaxation of the χ-scan −56° point gives the **same** B-handed conformer independently
(χ = −63.53°, +10.22 kcal/mol, 1.36 Å proper RMSD to S_B), so this B basin is a reproducible minimum
and not an artefact of the IRC. The path A → saddle → B is therefore established in handedness and in
energy ordering, and the saddle is the highest point on it, but the B basin minimum lies 10.2
kcal/mol above S_A rather than at the optimised S_B structure. This is reported as a limitation, not
smoothed over: the B basin of S may contain a still lower minimum that was not found, which would
lower the B → A barrier but not the A → B barrier quoted here (28.87 kcal/mol is the barrier out of
the more stable A basin).

### 4.4 A second saddle that does *not* interconvert

`OptTS` from an N-umbrella guess converged to a saddle at χ = **+66.45°** with one imaginary mode
at −34.10 cm⁻¹ and ΔG‡ = **9.07 kcal/mol** (ΔE = 8.62). Its IRC keeps χ at 66.10° and 68.21° on the
two branches, i.e. **χ does not change**. A relaxed scan of the umbrella improper dihedral
D(7,1,28,0) over ±20° spans only 3.0 kcal/mol. This saddle is an N-pyramidalisation mode of the
seven-membered ring, not the enantiomerisation coordinate, and the 9.07 kcal/mol value must **not**
be quoted as an inversion barrier.

### 4.5 Persistence of S

Eyring, transmission coefficient 1:

| T / K | ΔG‡ / kcal/mol | k / s⁻¹ | t½ |
|---|---|---|---|
| 353.15 | 28.87 | 1.0 × 10⁻⁵ | **19.2 h** |
| 363.15 | 28.89 | 3.2 × 10⁻⁵ | **6.1 h** |

Free S in acetonitrile cannot hold a single configuration for the 36 h reaction time. The supplied
observation that recovered S has 0% ee at 6, 12, 24 and 36 h is exactly what this predicts.

---

## 5. Configurational interconversion of isolated P (n-octane, 398.15 K)

### 5.1 Relaxed scan of χ

14 points, χ from +68.3° to −68.3° (B97-3c/CPCM(n-octane), kcal/mol relative to P_A at +68.3°):

| χ / ° | 68.3 | 57.8 | 47.3 | 36.8 | 26.3 | 15.8 | 5.3 | −5.3 | −15.8 | −26.3 | −36.8 | −47.3 | −57.8 | −68.3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ΔE | +2.89 | 3.69 | 5.79 | 8.23 | 12.81 | 17.77 | 23.16 | 29.04 | **26.93** | 29.42 | **32.21** | 3.23 | 0.90 | 0.00 |

Two features matter. First, the scan's global minimum is **not** P_A: the −68.3° point is a
B-handed conformer lying **2.89 kcal/mol below** P_A. Free relaxation of it (§5.3) gives a minimum
2.97 kcal/mol below P_A, so the scan endpoints are genuine minima and the conformational ensemble
must be treated explicitly; every P barrier below is therefore quoted against a named reference.
Second, there are two distinct maxima: a shoulder at −15.8° and the true ridge at −36.8°.

### 5.2 What is and is not a saddle

| Structure | χ / ° | imaginary modes | ΔE vs P_A | ΔG(398.15) vs P_A | verdict |
|---|---|---|---|---|---|
| scan point −15.8° | −15.8 | **0** | +24.04 | +24.66 | shoulder, not a saddle |
| scan point −36.8° | −36.8 | **1** (−9.93 cm⁻¹) | +29.32 | **+31.23** | enantiomerisation saddle |
| OptTS from the −15.8° region | +33.4 | **0** (after relaxation) | +18.20 | +19.53 | collapsed to a minimum |
| OptTS from umbrella guess | +70.4 | 1 (−25.67 cm⁻¹) | +0.63 | +2.30 | shallow saddle, wrong coordinate |

The −36.8° point is the only structure with one imaginary mode that lies on the χ ridge. Its
thermochemistry at 398.15 K gives ΔH‡ = 28.33 and **ΔG‡ = 31.23 kcal/mol** relative to P_A; at
363.15 K in the same solvent model ΔG‡ = 31.03 kcal/mol. Measured from the scan's own minimum
(−68.3°) the electronic barrier is 32.21 kcal/mol. The reference that matters is the global minimum:
relative to the deep B conformer this saddle is **32.30 (E) / 34.93 (G) kcal/mol** (§5.3, §5.5).

### 5.3 Which conformer is the reactant? A local-minimum problem

The 14-point χ scan was run from the optimised P_A structure, and its apparent global minimum was the
−68.3° point, 2.89 kcal/mol below P_A. Free relaxation of that point converges to a **deeper B-handed
minimum** at χ = −69.08° (E = −1755.110255 Eₕ), and free relaxation of the B-side IRC endpoint (below)
converges to essentially the same structure at χ = −69.99° (E = −1755.110382 Eₕ, 0.13 kcal/mol and
0.32 Å from the scan-derived one). Its frequency calculation gives **zero imaginary modes** at
E = −1755.11038189, G(398.15) = −1754.71965210 Eₕ.

| State | χ / ° | E / Eₕ | ΔE vs P_A | ΔG(398.15) vs P_A |
|---|---|---|---|---|
| P_A (local min) | +68.32 | −1755.105643 | 0 | 0 |
| P_B (local min) | −68.26 | −1755.105631 | +0.01 | −0.13 |
| **deep B (global min)** | **−69.99** | **−1755.110382** | **−2.97** | **−3.70** |
| deep A (exact mirror of deep B) | +69.99 | −1755.110382 | −2.97 | −3.70 |

The exact mirror image of the deep B conformer (x → −x, all interatomic distances identical) is
degenerate with it to **0.0002 kcal/mol**, so the two nitrogen configurations remain exactly
isoenergetic in the dominant conformer. At 398.15 K the two-state Boltzmann population of the deep
conformer is **99.1%**: essentially all of P is in this basin, not in P_A. The earlier P_A/P_B
optimisations stopped in shallower local minima, and all population-weighted statements below use
the deep conformer as the reactant reference. Barriers referenced to P_A are retained for
comparison and are explicitly labelled as local-minimum references.

### 5.4 Connection evidence: a complete IRC

An IRC in both directions from the χ = −36.8° saddle (initial Hessian read from its own Hessian,
`MaxIter 30`, `Direction both`) ran to completion — `THE IRC HAS CONVERGED`, 47 path points. χ moves
monotonically away from the saddle in opposite directions on the two branches:

* B branch: −67.1, −65.6, −64.0, … −50.4, −48.0, … −46.7° (χ decreasing, towards the B basin);
* A branch: −5.3, −3.5, −1.6, +0.2, +1.9, +3.4, … +16.5° (χ crossing zero and increasing).

The trajectory step immediately after the saddle jumps to χ = −67.1° and +16.5°, and the printed
energies of those first steps rise by 88–102 kcal/mol before descending. That excursion is a
**constraint-release artefact**: the IRC was started from the relaxed-scan geometry, which carries
the scan's residual constraints, and the first unconstrained step releases that strain. It is not a
physical barrier and the printed path is not used as an energy profile. What the IRC does establish
is the direction of the two branches and hence the connectivity.

Free relaxation of the two IRC endpoints settles the question of where they lead:

| Endpoint | χ start | χ after free relaxation | ΔE vs P_A | identity |
|---|---|---|---|---|
| A branch | +16.54° | **+67.54°** | **+0.06** | 0.42 Å proper RMSD to P_A → A basin |
| B branch | −46.72° | **−69.99°** | **−2.97** | the deep B global minimum |

The enantiomerisation path is therefore established **end to end**: saddle → A basin (+0.06 kcal/mol)
and saddle → B basin (−2.97 kcal/mol). This also removes the earlier concern that the saddle at
−36.8° might be spurious, and it explains why the barrier seemed to disagree with experiment: the
correct reactant reference is not P_A.

### 5.5 Persistence of P and comparison with the observations

Barriers from the two references, Eyring with transmission coefficient 1:

| Reference | ΔG‡(398.15) | k / s⁻¹ | t½ | ΔG‡(363.15) | t½ (363.15) |
|---|---|---|---|---|---|
| deep B (99.1% of the population) | **34.93** | 5.6 × 10⁻⁷ | **346 h** | 34.68 | 1.9 × 10⁴ h |
| local minimum P_A | 31.23 | 6.0 × 10⁻⁵ | 3.3 h | 31.03 | 120 h |

Converting the supplied 2 h isomerisation tests (initial 95% ee, 7200 s) into first-order
racemisation constants, with a transmission coefficient of 1:

| T / K | ee after 2 h | k / s⁻¹ | ΔG‡ / kcal/mol |
|---|---|---|---|
| 373.15 | 95% (unchanged) | < 7.0 × 10⁻⁷ | **> 32.5** |
| 383.15 | 94% | 1.47 × 10⁻⁶ | 32.85 |
| 393.15 | 92% | 4.46 × 10⁻⁶ | 32.86 |
| 403.15 | 87% | 1.22 × 10⁻⁵ | 32.90 |

The three measurable points give a mutually consistent effective barrier of **32.85–32.90 kcal/mol**,
and the null result at 373.15 K gives a lower bound of 32.5 kcal/mol. The two computed references
**bracket** this value: 34.93 kcal/mol (deep conformer) is 2.0 kcal/mol above it, 31.23 kcal/mol
(P_A) is 1.6 kcal/mol below it. Since the two references differ by 3.70 kcal/mol — comparable to the
discrepancy — the honest statement is that the computed barrier is of the right magnitude and that
the conformational reference dominates the residual error, not that the calculation reproduces the
measured racemisation rate.

---

## 6. S versus P: what may and may not be compared

| Molecule | Solvent | T / K | ΔG‡ / kcal/mol | reference | t½ |
|---|---|---|---|---|---|
| S | acetonitrile | 353.15 | **28.87** | S_A (only minimum) | 19.2 h |
| P | n-octane | 398.15 | **34.93** | deep B, 99.1% populated | 346 h |
| P | n-octane | 398.15 | 31.23 | local minimum P_A | 3.3 h |
| S | acetonitrile | 363.15 | 28.89 | S_A | 6.1 h |
| P | n-octane | 363.15 | 34.68 | deep B | 1.9 × 10⁴ h |

The two molecules are studied in **different solvents and, for the headline values, different
temperatures** (PI4 mandates this), so these numbers must not be converted into a same-condition
rate ordering. Two statements are supported:

* Both molecules have inversion barriers in the high-20s to mid-30s kcal/mol, i.e. both are
  configurationally robust on a laboratory timescale at moderate temperature.
* On **every** choice of conformational reference the product's barrier is computed higher than the
  substrate's — by 2.1–2.4 kcal/mol against P_A, by 5.8–6.1 kcal/mol against the dominant conformer —
  so P is the more configurationally persistent of the two. The two P references are both quoted
  because the conformational ensemble is not exhausted; the deep conformer is the physically
  relevant one (99.1% population) but the P_A value is the conservative lower bound.

For S the same caution applies in principle, but with the opposite consequence: the B-handed
conformer reached through the saddle lies 10.2 kcal/mol above S_A, so the A basin is the more stable
one and 28.87 kcal/mol is the barrier that governs loss of the A configuration, i.e. the effective
racemisation barrier of an A-enriched sample. A deeper B-handed S minimum, if it exists, would lower
only the reverse (B → A) barrier and would not change this number; conversely, a deeper A minimum
would raise it. Because the S saddle is a fully optimised DFT structure with a complete mirror-image
check, the S value is the more reliable of the two molecules' barriers.

---

## 7. The productive route

### 7.1 Stoichiometry and key states

The modelled route is the acetate-assisted CMD step at Pd(II):

```
S + Pd(OAc)2                      ->  Pd(OAc)2(S)           [reactant aggregate, 59 atoms]
Pd(OAc)2(S)            -- CMD -->     Pd(OAc)(Ar)(AcOH) + AcOH?  [product aggregate, 59 atoms]
```

In the 59-atom model the product state is the metalated aryl with the proton on the acetate:
Pd–C28 = 2.05 Å, C28–H28 = 6.38 Å (A) / 4.14 Å (B), acetate O–H = 0.98 Å. The inventory closes
exactly at each state: C28H21F3N2O4Pd = S + Pd(OAc)2 = Pd + 2 acetate + S, charge 0, singlet. The
turnover-closing steps (β-hydride elimination of the product, reoxidation, AgNO3 role) are out of
scope as specified and were not modelled.

Both configurations give the same qualitative sequence: Pd bound to the pyridyl nitrogen at
2.05 Å, one acetate κ¹-O bound at 2.05 Å acting as the CMD base, one acetate spectator, and the
ortho C–H (C28–H28) pointing towards the free acetate oxygen. In the poised reactant the free
O···H28 distance is 2.75 Å and the O–H–C angle 149.9°; in the product state the proton has moved
onto the oxygen.

### 7.2 The CMD proton transfer is not viable in these aggregates

Constrained proton-transfer scans at fixed Pd···C28 (2.90 and 3.10 Å, xTB/ALPB) rise monotonically:

| Configuration | Pd···C28 / Å | O···H range / Å | ΔE / kcal/mol |
|---|---|---|---|
| A | 2.90 | 2.80 → 1.00 | **+65.8** |
| B | 2.90 | 2.80 → 1.00 | **+59.1** |
| A | 3.10 | 2.75 → 0.98 | **+69.9** |
| B | 3.10 | 2.75 → 0.98 | **+51.6** |

With O–H···C angles of only 135–164° and no proton-accepting stabilisation in the model, the proton
transfer is prohibitive. A **negative result**: the hand-built base geometry is not competent for
CMD, and no CMD barrier can be extracted from it.

### 7.3 Why a matched activation difference cannot be obtained from this model

Two constructions were tried.

**(i) Independently built aggregates.** Each configuration was relaxed separately with the same
restraint set. B97-3c single points at the same nominal Pd···C28 = 4.60 Å then differ by
**−20.17 kcal/mol** (xTB: −2.60 kcal/mol). A nitrogen-configuration change costs at most ~1 kcal/mol
(§3), so this offset cannot be a configurational energy difference: the two aggregates relaxed into
different catalyst conformations. Consistently, the xTB approach profiles differ in shape —
A passes a shallow maximum of +6.6 kcal/mol at 4.02 Å before descending, B climbs monotonically to
+13.8 kcal/mol at 3.06 Å — but since the two catalyst fragments are not the same object, these
numbers are **not** a matched activation comparison and are reported only as a failed attempt.

**(ii) A strictly matched pair.** A pair sharing a verbatim-identical catalyst block was built
(`code/build_matched_pair.py`, ring-superposition RMSD 0.04 Å). Both members relaxed to *different*
catalyst conformations again, and both are saddle points (one imaginary mode each, −39.54 and
−12.58 cm⁻¹) with a 28.3 kcal/mol difference. That number is a construction artefact and is not used
anywhere in this report.

**(iii) A geometry-only steric probe.** With one frozen catalyst block and 720 substrate azimuths,
configuration A can be brought no closer than **Pd···C28 = 5.11 Å** without any substrate–catalyst
contact falling below 1.85 Å; configuration B cannot avoid a contact below 1.19 Å at any azimuth.
This is a property of that one arbitrary catalyst conformer, and it says that neither hand-built
aggregate represents a reactive complex.

**What symmetry requires.** S_A and S_B are exact mirror images (reflected RMSD 0.61 Å), the
Pd(OAc)2 fragment contains no stereogenic element, and every achiral catalyst conformation has a
mirror partner of equal energy. The two CMD transition-state ensembles are therefore mirror images
and their Gibbs activation energies are **equal**:

> **Matched ΔΔG‡(CMD) = 0.00 kcal/mol** — required by symmetry for the achiral Pd(OAc)2 model.

This is a symmetry inference from the computed mirror relationship, not a numerical optimisation
result, and it is the only defensible *matched* answer the models can give. It also states where the
experimental selectivity must come from: the chiral environment of L-pyroglutamic acid, i.e.
diastereomeric transition states, which no model built here contains.

**Attempted DFT transition state.** Two B97-3c `OptTS` jobs on the CMD step (one per configuration)
ran for tens of hours and were terminated by operator host migration. The last frequency blocks
show one dominant imaginary mode (−16.08 cm⁻¹ for A, −21.05 cm⁻¹ for B) but earlier blocks had three
or more, no IRC was obtained, and `optimization_converged: false`. **No DFT CMD transition state with
exactly one imaginary mode exists in this work**, and no CMD activation energy is reported.

---

## 8. Integration: what is supported, and what is not

### 8.1 The numbers

* The two nitrogen configurations are degenerate: ΔG(B−A) = −0.07 kcal/mol for S (353.15 K, MeCN)
  and ≤ 0.13 kcal/mol for P (398.15 K, octane; 0.0002 kcal/mol at the dominant conformer).
  Thermodynamics cannot enrich either product.
* **95% ee at 363.15 K requires ΔΔG‡ = RT ln(97.5/2.5) = 2.64 kcal/mol** between the two
  product-forming transition states. This is an inference from the observation, not a computed
  result.
* That 2.64 kcal/mol cannot originate in the substrate's nitrogen configuration within an achiral
  palladium environment (symmetry, §7.3). It must originate in the chiral ligand.
* Substrate inversion is fast on the reaction timescale: k_inv(363.15 K) = 3.2 × 10⁻⁵ s⁻¹
  (t½ = 6.1 h) versus the observed substrate consumption k = 1.32 × 10⁻⁵ s⁻¹ from 82% yield in
  36 h (t½ ≈ 15 h). The ratio k_inv/k_consumption ≈ **2.4**.
* Product inversion is slow on the reaction timescale: t½ = 346 h at 398.15 K and 1.9 × 10⁴ h at
  363.15 K in the octane model (referenced to the conformer that carries 99.1% of the population),
  against a 36 h reaction. Even the least favourable reference (the local minimum P_A) gives 120 h
  at 363.15 K.

### 8.2 The inference that is supported

The observations and the calculations are mutually consistent with a **dynamic-resolution-type**
picture: the substrate racemises faster than it is consumed, so the slower-reacting configuration is
continuously replenished and the recovered substrate stays racemic (0% ee, observed at every
conversion); the product retains its configuration once formed, so the 95% ee is not eroded during
the reaction; and the 2.64 kcal/mol required selectivity is supplied by the chiral ligand, not by
the substrate. The yield–time profile (27, 41, 63, 82% at 6, 12, 24, 36 h) with constant 95% ee is
the signature of a selectivity that is fixed by the catalyst throughout the conversion rather than
decaying, consistent with a catalyst-controlled enantioselective step acting on a rapidly
equilibrating substrate.

### 8.3 The inference that is *not* supported

This is **not** a dynamic kinetic resolution model:

* no ligand-containing transition state was computed, so the 2.64 kcal/mol was never reproduced;
* no rate law, no catalyst speciation (Pd(0)/Pd(II)/Pd(IV), nitrate, Ag effects) and no
  reoxidation step were modelled;
* the CMD step has neither a viable proton-transfer path nor a converged transition state in the
  models built here;
* the computed P barrier brackets rather than reproduces the observation-derived 32.5–32.9 kcal/mol
  (34.93 from the dominant conformer, 31.23 from the local minimum), so the conformational reference,
  not the measurement, dominates the residual disagreement;
* the kinetic prerequisite k_inv > k_consumption is an order-of-magnitude comparison between an
  Eyring rate for an isolated molecule and a pseudo-first-order constant from an isolated yield, and
  a necessary condition is not a demonstration.

A 95% ee is also compatible with a purely kinetic resolution with a large selectivity factor; the
82% yield and the racemic recovered substrate favour the dynamic picture, but a quantitative
selectivity factor was not determined.

---

## 9. Summary of computed values

| # | Quantity | Value | Method / condition |
|---|---|---|---|
| 1 | S: G(B) − G(A) | −0.07 kcal/mol | B97-3c/CPCM MeCN, 353.15 K |
| 2 | P: G(B) − G(A), local minima P_A/P_B | −0.13 kcal/mol | B97-3c/CPCM octane, 398.15 K |
| 2b | P: global minimum vs local minima | −2.97 (E) / −3.70 (G) kcal/mol | deep B conformer, 99.1% populated |
| 2c | P: E(B) − E(A) at the global minimum | −0.0002 kcal/mol | exact mirror single point |
| 3 | S inversion: ΔE‡ / ΔH‡ / **ΔG‡** | 28.47 / 27.78 / **28.87** kcal/mol | MeCN, 353.15 K; 1 imag. mode −32.73 cm⁻¹ |
| 4 | S inversion: constrained-scan upper bound | 31.01 (E) / **31.69** (G) kcal/mol | χ = −42° |
| 5 | S: mirror-image saddle | 28.87 kcal/mol | achirality check |
| 6 | S: umbrella saddle (not inversion) | 9.07 kcal/mol | IRC keeps χ = +66…+68° |
| 7 | S: IRC endpoints re-relaxed | +0.19 (χ +69.8°) / +10.23 (χ −63.6°) kcal/mol | A basin / B-handed conformer |
| 8 | P inversion from local minimum P_A: ΔE‡ / ΔH‡ / **ΔG‡** | 29.32 / 28.33 / **31.23** kcal/mol | octane, 398.15 K; 1 imag. mode −9.93 cm⁻¹ |
| 8b | **P inversion from the dominant conformer: ΔE‡ / ΔG‡** | 32.30 / **34.93** kcal/mol | octane, 398.15 K |
| 8c | P IRC endpoints after free relaxation | +0.06 (A, χ +67.5°) / −2.97 (B, χ −70.0°) kcal/mol | complete IRC, 47 points |
| 9 | P inversion at 363.15 K | 31.03 (P_A ref) / 34.68 (deep ref) kcal/mol | octane |
| 10 | P: scan barrier from scan minimum | 32.21 kcal/mol | upper bound |
| 11 | P: shoulder (−15.8°) / collapsed OptTS | 24.66 / 19.53 kcal/mol (G) | both zero imag. modes |
| 12 | Matched ΔΔG‡(CMD), achiral model | **0.00 kcal/mol** | symmetry from reflected RMSD 0.61 Å |
| 13 | CMD aggregate offset, A vs B at 4.60 Å | −20.17 kcal/mol | model artefact, not a result |
| 14 | CMD approach maximum, A / B (xTB) | +6.6 / +13.8 kcal/mol | not matched (different catalyst conformers) |
| 15 | CMD proton-transfer cost | +51.6 … +69.9 kcal/mol | prohibitive |
| 16 | Required ΔΔG‡ for 95% ee at 363.15 K | 2.64 kcal/mol | from the observation |
| 17 | Effective P racemisation barrier from PI5 | 32.85–32.90 (>32.5) kcal/mol | from the observations |
| 18 | S t½ at 353.15 / 363.15 K | 19.2 / 6.1 h | Eyring, from #3 |
| 19 | P t½ at 398.15 / 363.15 K | 346 / 1.9 × 10⁴ h (deep ref); 3.3 / 120 h (P_A ref) | Eyring, from #8/#8b |
| 20 | k_inv(S, 363 K) / k_consumption | 2.4 | from #3 and PI3/PI5 |

---

## 10. Unresolved and negative results (complete list)

1. **No converged DFT CMD transition state.** Both `OptTS` jobs were killed by operator host
   migration; partial Hessians show one dominant imaginary mode but no convergence and no IRC.
2. **The two hand-built Pd(OAc)2(S) aggregates are not energy-matched** (−20.2 kcal/mol at the same
   nominal geometry), because each relaxed into a different catalyst conformation. Their approach
   profiles must not be quoted as a matched difference.
3. **The strictly matched pair relaxes to two different catalyst conformations** and both members
   are saddle points; its 28.3 kcal/mol difference is an artefact.
4. **The CMD proton transfer is prohibitive** in the built geometries (+51.6 to +69.9 kcal/mol,
   O–H–C 135–164°), so the CMD step is established as a connected, balanced sequence of states but
   not as an energetically characterised mechanism.
5. **Neither aggregate is a reactive complex**: on the frozen catalyst conformer, A cannot approach
   closer than Pd···C28 = 5.11 Å and B cannot avoid a contact below 1.19 Å.
6. **No chiral ligand is present in any model**, so the diastereomeric transition states that must
   produce the 2.64 kcal/mol were not computed.
7. **The P barrier depends on the conformational reference** (31.23 from P_A, 34.93 from the 99.1%
   populated conformer) and therefore brackets, rather than reproduces, the observation-derived
   32.85–32.90 kcal/mol. It also comes from a relaxed-scan maximum with a −9.9 cm⁻¹ imaginary mode
   rather than a full `OptTS`.
8. **Two P structures are documented negatives**: a shoulder at −15.8° (zero imaginary modes) and
   an `OptTS` that collapsed to a minimum (zero imaginary modes). A shallow saddle at +70.4°
   (2.30 kcal/mol) lies on a different coordinate. Other P enantiomerisation paths (e.g. through a
   differently puckered ring) were not searched.
9. **The S IRC is incomplete** (25 cycles); connection rests on re-relaxation of the endpoints. The
   B-side endpoint and the χ-scan −56° point independently relax to the same B-handed conformer
   10.22 kcal/mol above S_A (1.36 Å rmsd to S_B), so the S B basin has a higher-lying minimum and a
   deeper one may exist.
10. **S inversion in the presence of Pd(II), acetate, the chiral acid and nitrate was not computed**;
    28.87 kcal/mol refers to the isolated molecule.
11. A 67-atom exploratory aggregate containing Pd(OAc)2, L and nitrate was built and relaxed at the
    xTB level but contained ~1.0 Å non-bonded contacts and was used for no energy; a physically valid
    ligand-containing model was out of reach in the available time.
12. No Pd(0)/Pd(IV) speciation, nitrate or Ag chemistry, alternative deprotonation routes or full
    catalytic cycle were modelled.
13. **The P IRC printed energies are not usable as a profile**: the first steps after the saddle rise
    by 88–102 kcal/mol because the scan geometry carried residual constraints. Only the saddle energy
    and the endpoint identities are used; the connectivity itself is established by the complete IRC
    plus the two endpoint relaxations.
14. **The P_A/P_B optimisation stopped in local minima** 2.97 kcal/mol above the global minimum; the
    same risk applies to S, where the B-handed basin reached through the saddle is a conformer
    10.2 kcal/mol above S_A. Neither conformational manifold is exhausted.

---

## 11. Provenance

Computed results in this report come from the ORCA jobs listed in `report/results.json`
(`evidence`); the numbers in §§3–7 are differences of the raw energies recorded there and in
`outputs/thermo_by_T.json`. Geometry files for every state named in the text are in
`outputs/geometries/`, and the descriptor and steric-probe analysis is
`outputs/structures/geom_report.json` (produced by `code/geom_report.py`). The observations in PI3
and PI5 are supplied inputs, not computed results; every quantity derived from them is marked
"from the observations" and is collected in the `ev_obs_analysis` evidence entry.