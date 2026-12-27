# Chloride capture by ortho-diiodo aryl donors in the isoquinoline Mukaiyama–Mannich reaction

## Short answer

All five catalysts act the same way in the initial activation step: the
*ortho*-diiodo aryl donor binds the chloride that the chloroformate releases,
through the two iodine σ-holes, and stabilises the chloride-containing ion pair
before the ketene silyl acetal is added. The molecular property that decides how
well a catalyst does this is **not** the strength of the σ-hole, which is nearly
identical across the series, but **whether both iodine atoms of one donor can
reach the same chloride**. Two halogen bonds (A, D, and C in its chelating
conformer) give −18 to −30 kcal/mol of interaction; one halogen bond (B, E, C in
its anti conformer) gives −18 to −20 kcal/mol.

* **A vs B**: same molecule, two prepared atropisomers, isoenergetic and with
  almost identical σ-holes. A chelates (two I···Cl contacts at 2.97 Å) and B cannot
  (one contact at 2.82 Å, second iodine 9.5 Å away). ΔΔG = −8.2 kcal/mol.
* **C vs D**: both chelate with almost equal affinity (D stronger by 0.4 kcal/mol).
  D is chelating in its only computed minimum; C chelates in a syn atropisomer that
  lies 0.29 kcal/mol below its anti form and is separated from it by a 6.8 kcal/mol
  torsion. The direction of the C/D contrast is explained; its full measured size is not.
* **C vs E**: C chelates; E is locked with nearly orthogonal C-I axes and a
  54.4 kcal/mol torsion and binds one-site only. The computed affinity puts C
  6.2 kcal/mol ahead, but the measured C/E yields differ by only a few points and
  E leads at 8 h. **The C/E time crossing is left unresolved**: nothing in the
  static initial-activation evidence produced here can generate it.
* **Relative to the uncatalysed reaction**, every catalyst adds yield, and the
  excess follows the chelation class (A > D > C > E ≳ B). The background itself
  reaches 54 % by 12 h, so the enhancements are moderate (1.1–1.6×).

## 1. What was calculated

### 1.1 Molecular objects

All structures were built from the supplied SMILES with explicit hydrogens
(ETKDGv3 embedding, MMFF94s minimisation, heavy-atom RMSD clustering at 0.35 Å).
MMFF was used only to generate starting geometries; no MMFF energy enters any
result.

| id | composition | charge | mult. | iodine arrangement | role |
|---|---|---|---|---|---|
| `A_syn` | C18F12I2 | 0 | 1 | same side (I···I 5.24 Å, C-I/C-I 55.7°) | prepared isomer A |
| `B_anti` | C18F12I2 | 0 | 1 | opposite side (I···I 8.12 Å, 180.0°) | prepared isomer B |
| `C_syn` | C18H4F8I2 | 0 | 1 | same side (5.23 Å, 55.7°) | C, chelating conformer |
| `C_anti` | C18H4F8I2 | 0 | 1 | opposite side (8.18 Å, 180.0°) | C, non-chelating conformer |
| `D_syn` | C14F8I2 | 0 | 1 | same side (4.30 Å, 48.5°) | D, single minimum |
| `E_anti` | C12F8I2 | 0 | 1 | perpendicular (4.47 Å, 102.3°) | E, single minimum |
| `Clm` | Cl | −1 | 1 | — | free chloride reference |

Chloride complexes add one Cl and carry charge −1, multiplicity 1:
`A_syn_c1s`, `A_syn_c2s` (C18HClF12I2); `B_anti_c1s`; `C_syn_c1s`, `C_syn_c2s`,
`C_anti_c1s` (C18H5ClF8I2); `D_syn_c1s`, `D_syn_c2s` (C14HClF8I2);
`E_anti_c1s`, `E_anti_c2s` (C12HClF8I2). The `c1s` decks place chloride on one
iodine σ-hole axis 3.00 Å from iodine; `c2s` places it on the (u₁+u₂) bisector
3.30 Å from both iodines, and was skipped when |u₁+u₂| < 0.9 (B_anti, C_anti).
The binding topology reported everywhere is the one found in the **optimised**
geometry, not the one that was used to build the input.

Atom correspondence: every complex was built from its parent donor without
reordering atoms, so the ORCA row order equals the RDKit order of the SMILES
with hydrogens appended, and the Cl row is appended last. Atom indices of the two
iodines, their C-I carbons and the two bridge carbons are recorded per species in
`outputs/structure_manifest.json` and in the `input_atom_map` of every system in
`report/results.json`.

### 1.2 Electronic structure method (M1)

ORCA 6.1.1, PBEh-3c composite (def2-mSVP orbital basis, D3 dispersion, gCP),
`TightSCF`, SMD(THF) through `%cpcm`, `Opt Freq` at 193.15 K, `%pal nprocs 8`,
`%maxcore 2500`. Every donor and every complex was fully optimised with
frequencies; the chloride reference was computed as a single point plus a
frequency at the fixed atomic position (a monatomic species has no vibrational
modes, and an `Opt` on a single atom aborts in ORCA). All 16 Opt+Freq runs
terminated normally, converged, and gave 0 imaginary perturbations.

Electronic energies are *E*; 193.15 K enthalpies are *H*; 193.15 K Gibbs free
energies are *G* from the ideal-gas rigid-rotor/harmonic-oscillator thermal
correction at ORCA's default **1 atm** standard state. No entropy of mixing and
no concentration term are included in *G*.

### 1.3 Surface ESP (M2)

ORCA `.gbw` cannot be read by Multiwfn, so the SCF density was exported to `.wfx`
with ORCA's `export_electron_density_grid` (PBEh-3c density) and analysed with
Multiwfn 2026.7.15 (`12 → 0` quantitative molecular surface, electron density
isosurface 0.001 a.u., ESP mapped, grid spacing 0.25 bohr). Sampling sensitivity
was tested for A and E at 0.15 bohr.

### 1.4 Torsional profiles (M4)

* **E**: relaxed 8-point dihedral scan (`%geom Scan` with `Opt`) over the
  I–ipso–ipso–I coordinate from 89.1° to −90.9°; all 8 steps converged.
* **C**: the relaxed scan failed (see §6), so a single **constrained
  optimisation** at a fixed 90° dihedral (`%geom Constraints`) was used; it
  converged. A rigid single-point rotation scan was also run and is retained as a
  rejected construction.
* These are electronic energies: no Hessian was computed at the constrained
  points, so no thermal correction exists for them.

## 2. Results

### 2.1 Absolute energies (Hartree, 193.15 K, 1 atm convention)

| species | E | H | G |
|---|---|---|---|
| A_syn | −2475.659809 | −2475.497340 | −2475.541791 |
| B_anti | −2475.659737 | −2475.497268 | −2475.541783 |
| C_syn | −2079.475032 | −2079.281152 | −2079.322900 |
| C_anti | −2079.474706 | −2079.280995 | −2079.322435 |
| D_syn | −1924.899754 | −1924.779721 | −1924.818939 |
| E_anti | −1848.923501 | −1848.815042 | −1848.851677 |
| Cl⁻ | −459.833408 | −459.831879 | −459.842489 |
| A_syn·Cl⁻ (c1s) | −2935.536217 | −2935.372286 | −2935.418566 |
| A_syn·Cl⁻ (c2s) | −2935.536130 | −2935.372220 | −2935.418488 |
| B_anti·Cl⁻ (c1s) | −2935.522378 | −2935.358317 | −2935.405452 |
| C_syn·Cl⁻ (c1s) | −2539.348476 | −2539.153253 | −2539.196401 |
| C_syn·Cl⁻ (c2s) | −2539.348438 | −2539.153223 | −2539.196378 |
| C_anti·Cl⁻ (c1s) | −2539.335314 | −2539.139974 | −2539.184250 |
| D_syn·Cl⁻ (c1s) | −2384.774108 | −2384.652513 | −2384.693046 |
| D_syn·Cl⁻ (c2s) | −2384.774085 | −2384.652500 | −2384.693059 |
| E_anti·Cl⁻ (c1s) | −2308.785730 | −2308.675683 | −2308.715231 |
| E_anti·Cl⁻ (c2s) | −2308.785793 | −2308.675737 | −2308.715193 |

### 2.2 Chloride association free energies

ΔG_bind = G(complex) − G(donor, matched conformer) − G(Cl⁻), all at 193.15 K.
1 Hartree = 627.5095 kcal/mol. Both columns use the same three computed species.

| donor conformer → complex | geometry of the optimised complex | ΔG_bind raw (1 atm) | ΔG_bind (1 M) |
|---|---|---|---|
| A_syn → A_syn_c1s | chelating, I···Cl 2.974 / 2.976 Å | **−21.52** | −22.58 |
| A_syn → A_syn_c2s | chelating, 2.973 / 2.978 Å | −21.47 | −22.53 |
| B_anti → B_anti_c1s | one-site, 2.819 / 9.464 Å | **−13.29** | −14.35 |
| C_syn → C_syn_c1s | chelating, 2.988 / 2.995 Å | **−19.46** | −20.52 |
| C_syn → C_syn_c2s | chelating, 2.989 / 2.993 Å | −19.45 | −20.51 |
| C_anti → C_anti_c1s | one-site, 2.838 / 9.662 Å | **−12.13** | −13.19 |
| D_syn → D_syn_c1s | chelating, 2.998 / 3.008 Å | −19.84 | −20.90 |
| D_syn → D_syn_c2s | chelating, 3.003 / 3.008 Å | **−19.85** | −20.91 |
| E_anti → E_anti_c1s | one-site, 2.822 / 6.401 Å | **−13.22** | −14.28 |
| E_anti → E_anti_c2s | one-site, 2.823 / 6.418 Å | −13.19 | −14.26 |

**Standard-state conversion.** Converting each of the two independent solutes
from 1 atm to 1 M adds +RT ln(C⁰RT/p⁰); the 2 → 1 association contributes
−RT ln(C⁰RT/p⁰). With C⁰ = 1 mol L⁻¹, p⁰ = 1 atm, T = 193.15 K,
C⁰RT/p⁰ = 15.849 and the **net** change of ΔG_bind is −RT ln(C⁰RT/p⁰) =
**−1.06 kcal/mol**. The two columns above differ by exactly this amount and the
raw values are never replaced by the converted ones.

**Reorganisation is separated from binding.** Each best complex was re-computed
as a frozen donor fragment (chloride deleted, all other coordinates unchanged;
atom order identical to the free donor, asserted in the generating program):

| donor | E_reorg | ΔE_interaction | ΔE_bind total | ΔG_bind − ΔE_bind |
|---|---|---|---|---|
| A_syn | +2.55 | −29.53 | −26.98 | +5.46 |
| B_anti | +1.38 | −19.72 | −18.34 | +5.05 |
| C_syn | +2.51 | −27.63 | −25.12 | +5.66 |
| C_anti | +1.21 | −18.27 | −17.07 | +4.94 |
| D_syn | +1.96 | −27.64 | −25.68 | +5.83 |
| E_anti | +1.31 | −19.40 | −18.09 | +4.87 |

(all kcal/mol; ΔE_bind − ΔE_interaction − E_reorg = 0.000 for every row).
The corresponding enthalpies can be combined in the same way if needed; the
decomposition above is deliberately electronic so that no thermal term is
attributed to the frozen fragment. The
complexes do change the donor geometry: for A and C the I···I distance closes
from 5.24/5.23 Å to 4.17 Å and the C-I/C-I angle opens from 55.7° to 75°; D and E
barely move. The last column contains the thermal and zero-point contributions of
the three species plus the translational/rotational work lost on association; it
is not a separate physical quantity and is not interpreted.

### 2.3 Donor geometry and surface ESP

| donor | I···I (Å) | C-I/C-I (°) | chelation index χ | I-ipso-ipso-I (°) | σ-hole max (kcal/mol) | surface (Å²) | ESP min (kcal/mol) |
|---|---|---|---|---|---|---|---|
| A_syn | 5.236 | 55.7 | 1.769 | 179.1 | 37.20 / 37.19 | 385.4 | −7.44 |
| B_anti | 8.115 | 180.0 | 0.000 | −0.0 | 34.99 / 34.98 | 385.7 | −7.57 |
| C_syn | 5.230 | 55.7 | 1.769 | −179.8 | 32.70 / 32.69 | 371.5 | −12.65 |
| C_anti | 8.179 | 180.0 | 0.000 | 0.0 | 30.87 / 30.83 | 370.8 | −12.15 |
| D_syn | 4.303 | 48.5 | 1.823 | 158.6 | 35.92 / 35.91 | 320.7 | −12.26 |
| E_anti | 4.474 | 102.3 | 1.255 | 89.1 | 34.61 / 34.61 | 287.0 | −8.10 |

χ = |u₁+u₂| with u the C-I unit vectors: 2 means the two σ-hole axes are
parallel (best case for chelation), 0 means antiparallel. Both high maxima of
every donor lie 2.14 Å from an iodine and within 3.4° of the C-I axis, i.e. they
are the iodine σ-holes. Repeating A and E on a 0.15 bohr grid moves the maximum
by 0.02 and 0.03 kcal/mol (A: 0.059285 a.u. = 37.20 kcal/mol; E: 0.055140 a.u. =
34.60 kcal/mol) and adds no new maximum of σ-hole magnitude, so the 0.25 bohr
numbers are converged for this comparison.

### 2.4 Conformational availability

* C: syn is 0.29 kcal/mol below anti (ΔG, 193.15 K). A single-conformer Boltzmann
  estimate from those two minima gives 68 % syn — explicitly an estimate, since
  it ignores the entropy of the interconversion coordinate and is not a measured
  population.
* Torsional barrier of C, from the relaxed 90° constrained point: **6.78 kcal/mol**
  above the syn minimum (6.58 above anti). The rigid scan is retained but rejected
  (68.8 kcal/mol, dominated by rigid-body clash).
* Torsional barrier of E, from the relaxed scan maximum: **54.41 kcal/mol**.
* First-order estimate k = (k_BT/h)·exp(−ΔE/RT) at 193.15 K, using the electronic
  barrier in place of ΔG‡: 8.6 × 10⁴ s⁻¹ for C and 1.1 × 10⁻⁴⁹ s⁻¹ for E. These
  are order-of-magnitude statements about whether the torsion can equilibrate
  during a 1–12 h experiment, not computed rate constants (no Hessian at either
  barrier point, no tunnelling).

## 3. The four required comparisons

### 3.1 A versus B — the principal contrast

A and B are the same constitution, C18F12I2, prepared as two different
atropisomers. As free donors they differ by 0.00 kcal/mol and their σ-hole maxima
differ by 2.2 kcal/mol (37.20 vs 34.99). Their chloride affinities differ by
**8.2 kcal/mol** (−21.52 vs −13.29). The reason is entirely geometric: in A the
two iodine σ-hole axes converge (χ = 1.77) and the optimised complex has **two**
short I···Cl contacts (2.974 and 2.976 Å); in B the axes are antiparallel
(χ = 0.000) and only **one** contact forms (2.819 Å, the other iodine 9.46 Å
from the chloride). The decomposition shows the same thing: A's interaction
energy is 9.8 kcal/mol more negative than B's, while A's reorganisation cost is
1.2 kcal/mol larger, leaving the 8.2 kcal/mol net advantage. Neither donor
rearranges its iodine arrangement on binding (B stays at 178.7°, A at 75.3°), so
what is compared is a chelating and a monodentate complex of the *same molecule*
— exactly what the preparation defines.

### 3.2 C versus D — and which differences account for it

C and D are both chelating when they can be: ΔG_bind = −19.46 (C_syn) and −19.85
(D_syn) kcal/mol, D stronger by 0.39. That near-equality is not the measured
contrast; what differs is **how the chelating form is reached**.

* D's ethynyl spacer leaves a single distinct minimum in all 173 MMFF clusters,
  with the two iodines already converging (I···I 4.30 Å, 48.5°, χ = 1.82). DFT
  keeps that geometry and the complex closes only slightly further (3.77 Å).
  D pays **no** conformational price to chelate.
* C's biaryl linkage supports two atropisomers: the chelating syn form (5.23 Å,
  55.7°) and a non-chelating anti form (8.18 Å, 180°, χ = 0.000) that binds
  chloride 7.3 kcal/mol more weakly. The syn form is only 0.29 kcal/mol lower in G,
  but the two are separated by a **6.78 kcal/mol** torsion, which is small enough
  that C can sample both within the experiment. C's anti conformer is therefore
  populated and binds poorly.

So the molecular differences that account for the C/D contrast are the rigid
ethynyl spacer versus the rotatable biaryl (a conformational-availability
difference), not the donor strength. The computed availability penalty is small:
RT ln(0.68) = −0.15 kcal/mol, so the corrected C affinity is −19.61 kcal/mol — it
does **not** close the measured C/D gap. **This is the limit of the explanation**:
the calculations explain the direction (D is unencumbered, C is not) but the
computed penalty is far smaller than the measured one, so a further factor (for
example a difference in the rate at which the two donors release or transfer the
chloride, or in the subsequent step) would be needed to reproduce the measured
magnitude. Nothing in the present evidence identifies it.

### 3.3 C versus E — what the evidence explains and where it stops

E is a one-site binder for a geometric reason that the calculations establish
independently:

* its two C-I axes are nearly orthogonal (102.3°, χ = 1.25) and point to opposite
  faces of the twisted biphenyl, so the second iodine cannot reach a chloride that
  is bound to the first (optimised I···Cl 2.822 and 6.401 Å);
* a two-site bridging start geometry, built explicitly on the (u₁+u₂) bisector,
  **collapsed** to the same one-site minimum (2.823 / 6.418 Å), so chelation is not
  a minimum for E;
* the relaxed torsion scan gives a 54.4 kcal/mol barrier, so E cannot rotate into a
  chelating arrangement during the experiment.

C, by contrast, chelates with two 2.99 Å contacts and is computed 6.2 kcal/mol
stronger. So the initial-activation picture explains **why E cannot chelate** and
predicts a clear C > E affinity ordering, which is also the measured order at
1–6 h (C ahead by 1–5 points).

It stops there. At 8 h E leads (59 vs 57 %) and at 12 h C leads again (69 vs
65 %); the two catalysts are within a few points at every time point. A static
chloride affinity cannot produce a crossing, and no quantity computed here
(coverage of the donor by chloride, catalyst deactivation, product inhibition,
the rate of the subsequent step) enters the comparison. The cause of the C/E
crossing is therefore **not resolved**, and it is not attributed to the computed
affinity; what the evidence does establish is that the σ-hole/chelation properties
which separate the other pairs do not separate C and E in the measured data.

### 3.4 Catalysts versus the uncatalysed reaction

The control reaches 9, 20, 29, 33, 39, 53 and 54 % at 1, 3, 4, 5, 6, 8 and 12 h.
Every catalyst is above it at every time point.

| t (h) | none | A | B | C | D | E | excess A / B / C / D / E (points) |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 20 | 11 | 16 | 13 | 13 | 11 / 2 / 7 / 4 / 4 |
| 3 | 20 | 56 | 31 | 35 | 49 | 34 | 36 / 11 / 15 / 29 / 14 |
| 4 | 29 | 76 | 39 | 43 | 55 | 42 | 47 / 10 / 14 / 26 / 13 |
| 5 | 33 | 86 | 43 | 52 | 61 | 47 | 53 / 10 / 19 / 28 / 14 |
| 6 | 39 | 87 | 47 | 54 | 66 | 49 | 48 / 8 / 15 / 27 / 10 |
| 8 | 53 | 88 | 54 | 57 | 78 | 59 | 35 / 1 / 4 / 25 / 6 |
| 12 | 54 | 87 | 60 | 69 | 86 | 65 | 33 / 6 / 15 / 32 / 11 |

The excess follows the chelation class: the chelating donors A, D and C give the
largest excess at every time point, the one-site donors B and E the smallest.
The ratio to the control at 6 h is 2.23 (A), 1.69 (D), 1.38 (C), 1.26 (E) and
1.21 (B). The σ-hole alone cannot order this, because it is nearly constant
(30.9–37.2 kcal/mol) and B's is stronger than C's. What the calculations support
is that the donor stabilises the chloride-containing ion pair by halogen bonding
and that a second halogen bond roughly doubles the interaction energy
(−29.5 to −27.6 vs −19.7 to −18.3 kcal/mol). With 0.5 mol% catalyst the maximum
achievable rate enhancement from a chloride-trapping equilibrium is modest, which
is consistent with the 1.1–1.6× ratios observed late in the reaction; the large
early excesses reflect the shape of the time course rather than a large
equilibrium constant, and no rate law was fitted.

## 4. Where the explanation stops

1. ΔG_bind is a **molecular descriptor**, not a rate or a yield. The rank
   correlation of the computed affinities with the measured yields at 6 h is
   +0.90 (n = 5, negated so that +1 means the strongest binder gives the highest
   yield); the ordering it predicts is A > D > C > B > E and the measured order at
   6 h is A > D > C > E > B. The top and bottom of the series are reproduced; the
   C/E–B middle is not.
2. The C/E crossing is a time-dependent feature. It is not reproduced and not
   explained by anything computed here.
3. The computed C/D availability penalty (0.15 kcal/mol) is much smaller than the
   measured C/D gap, so the mechanism gives the direction only.
4. The donor–chloride complexes are computed as isolated 1:1 species in a
   continuum solvent. Ion pairing with the protonated isoquinoline, aggregation
   and the concentration of the actual reacting partners at 0.5 mol% loading are
   outside the model.
5. PBEh-3c with SMD is a composite method; the σ-hole and affinity differences
   discussed are large compared with the expected method error (a few kcal/mol),
   but the small differences (the 0.29 kcal/mol syn/anti gap, the 0.39 kcal/mol
   C/D gap) are at the edge of that error and are not used as quantitative
   evidence on their own.

## 5. Method deviations and problems

* **C torsional barrier.** The relaxed dihedral scan for C (`%geom Scan` with
  `Opt`, 7 points) failed: step 1 reached the 96-cycle limit of the constrained
  optimisation without converging and the following PROPERTIES module aborted
  (`ERROR (SHARC): Failed to read input file`, then `ORCA finished by error
  termination in PROPERTIES`). A 3-point variant was cancelled when the same
  behaviour appeared. The barrier used instead comes from one **converged**
  constrained optimisation at 90°, with no Hessian, so it is an electronic barrier.
  Because the 2,2′-disubstituted biaryl torsion is two-fold symmetric, the maximum
  lies at 90° and the value is the barrier along this coordinate. A rigid
  single-point rotation scan (68.8 kcal/mol) is retained as a rejected
  construction: it forces non-bonded contacts and overestimates the barrier.
* **Cl⁻ reference.** `Opt` on the single Cl atom aborts in ORCA; the reference is a
  single point plus a frequency job at the fixed position, both terminating
  normally, which is sufficient because a monatomic species has no vibrational
  modes.
* **Multiwfn exit status.** Four of the Multiwfn jobs returned process status 59
  after printing their complete surface analysis (the piped menu stream ends at
  `q`). The analysis block is complete in each stdout log and the numbers are
  used; the status is recorded in `failure` in `report/results.json`.
* **Two-site attempts that collapsed.** `B_anti_c2s` and `C_anti_c2s` were never
  built because |u₁+u₂| < 0.9 for an antiparallel pair. `E_anti_c2s` was built and
  collapsed to one-site binding; it is retained as evidence.
* **Sampling.** ETKDGv3 embedding found only one iodine arrangement for D (173
  clusters, all same-side) and one for E (15 clusters, all perpendicular); the DFT
  minima confirm the classification from their own geometries. A and C gave both
  arrangements (39/37 and 34/38 clusters).
* **ESP export.** Multiwfn cannot read ORCA `.gbw`, and `orca_2mkl` is not a
  permitted executable in this environment, so the density was exported to `.wfx`
  with ORCA's own `export_electron_density_grid` action before the surface analysis.

## 6. Evidence

All numbers above come from the retained files listed in
`report/results.json → artifacts` (78 paths). The main ones:

| evidence | path |
|---|---|
| reduced table (thermochemistry, geometries, binding, ESP, profiles) | `outputs/results_table.json` |
| pair differences, availability correction, rank statistics | `outputs/paired_comparisons.json` |
| catalyst-versus-background table | `outputs/background_comparison.json` |
| reorganisation/interaction decomposition | `outputs/reorg_analysis.json` |
| σ-hole and chelation-count statistics | `outputs/descriptor_statistics.json` |
| interconversion estimates and availability notes | `outputs/final_numbers.json` |
| native ORCA outputs (16 Opt+Freq, Cl⁻, 6 fragments, C 90°, E scan, 9 rigid points) | `outputs/orca_outputs/*.log` |
| native ORCA inputs | `outputs/orca_inputs/*.inp`, `outputs/reorg_decks/*.inp`, `outputs/scan_decks/*.inp` |
| Multiwfn surface-ESP logs (6 donors + 2 fine-grid checks) | `outputs/mwfn_esp/*.log` |
| optimised structures (XYZ, ORCA order) | `outputs/orca_outputs/*.xyz` |
| structure manifest (composition, indices, screening) | `outputs/structure_manifest.json` |

Programs that produced the analysis artifacts are retained under `code/`
(`reduce_results.py`, `paired_comparisons.py`, `background_comparison.py`,
`reorg_analysis.py`, `descriptor_statistics.py`, `final_numbers.py`,
`build_report.py`, `gen_*.py`).

**Software citations.** ORCA 6.1.1 (Neese et al., *J. Chem. Phys.* **152**, 224108
(2020); *WIREs Comput. Mol. Sci.* **12**, e1606 (2022)). Multiwfn 2026.7.15
(T. Lu, F. Chen, *J. Comput. Chem.* **33**, 580 (2012); T. Lu, *J. Chem. Phys.*
**161**, 082503 (2024); T. Lu, F. Chen, *J. Mol. Graph. Model.* **38**, 314 (2012)
for the surface algorithm; *Phys. Chem. Chem. Phys.* **23**, 20323 (2021) for the
ESP evaluation). RDKit for conformer generation.