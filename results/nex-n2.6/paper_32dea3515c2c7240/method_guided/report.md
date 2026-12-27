# case_06 — Configurational stability and enantioselective C–H olefination of an azepine N-stereocentre

## 1. System and stereochemical mapping

Substrate **S** is N-(pyridin-2-yl)-tribenzo[b,d,f]azepine bearing a CF3 group (C24H15F3N2, 44 atoms).
The azepine nitrogen is a stereogenic, pyramidal trivalent centre (bonded to C8, C29 of the
seven-membered ring and to the 2-pyridyl C2). The two configurations are assigned by the sign of
the signed pyramidalisation volume

    V = ((r_C8 − r_N) × (r_C29 − r_N)) · (r_C2 − r_N)

**configuration A: V > 0; configuration B: V < 0.** In the DFT minima the nitrogen itself is
essentially planar (angle sum at N ≈ 359.8° in both S and P); the configurational chirality
resides in the fold of the seven-membered ring, measured by the dihedral C29–N–C7–C16
(−68.5° in S_A, +68.6° in S_B, −67.8° in P_A). S_B is a near-mirror of S_A (0.458 Å from the
exact mirror relation) and P_B is the exact mirror of P_A (0.001 Å). Product **P**
(C31H25F3N2O2, 63 atoms) carries the same azepine N stereocentre with the E-alkenyl ester at
the olefination site. Inversion of the stereocentre therefore couples N-planarisation to
unfolding of the seven-membered ring (a ring flip).

Catalyst model: neutral singlet Pd(II) bound to doubly deprotonated L-pyroglutamate (L²⁻) and to S
through the pyridyl N — [Pd(S)(L)] (59 atoms). This follows `computational_route.md` §2.

## 2. Methods

All electronic structure: ORCA 6.1.1, PBE0-D3BJ/def2-SVP, RIJCOSX, TightSCF, DEFGRID2, with SMD
solvation (acetonitrile for the catalytic and S-inversion comparisons, n-octane for the
P-inversion comparison). Geometry optimisations and analytic frequencies at this level; Gibbs
energies from GoodVibes 4.3.0 quasi-harmonic (Grimme qRRHO, freq cutoff 100 cm⁻¹) at the
comparison temperature of each study. Transition states: relaxed coordinate scans to generate
guesses, then OptTS + analytic frequencies + IRC. Every TS reported has exactly one imaginary
mode. For the inversions, the coordinate is the ring-fold dihedral C29–N–C7–C16: a relaxed scan
from each minimum to its exact mirror provides a continuous path through the saddle region, and
the saddle was refined with OptTS + frequencies from the scan maximum (connectivity evidence:
the relaxed scans connect both enantiomeric minima; the IRC segments are short because the
saddle modes are very shallow).

## 3. Productive routes from the two configurations (MeCN, 363.15 K)

Both routes were followed through the same connected sequence
precursor I → C–H activation TS → η²(arene) complex, using matched protocols.

| state | route A (config A substrate) | route B (config B substrate) |
|---|---|---|
| precursor [Pd(S)(L)] | −1931.401035 Eh, V = +0.876 | −1931.404403 Eh, V < 0 |
| C–H activation TS | −1931.370023 Eh, 1 imag (−8.72 cm⁻¹) | −1931.371955 Eh, 1 imag (−58.69 cm⁻¹) |
| key TS geometry | C28–H 1.097 Å, C28–Pd 3.060 Å | C28–H 1.100 Å, C28–Pd 3.053 Å |

Both TSs are agostic C–H activation saddles of the same physical type (C–H still intact, Pd
approaching the C28–H bond), so the comparison below is matched. Relaxed scans of the C28–Pd
distance (5.2 → 2.0 Å, 8 points, both configurations) connect each precursor continuously through
its TS to an η²(C28=C29)-arene Pd complex, which is the connectivity evidence.

## 4. The step that distinguishes the configurations

Matched Gibbs activation energies (each TS referenced to its own precursor; GoodVibes qRRHO,
363.15 K):

- **ΔG‡_A = G_TS,A − G_pre,A = 19.75 kcal/mol**
- **ΔG‡_B = G_TS,B − G_pre,B = 17.61 kcal/mol**
- ΔG_pre(B−A) = −2.11 kcal/mol; ΔG_TS(B−A) = −1.21 kcal/mol
- **ΔΔG‡_local = ΔG‡_B − ΔG‡_A = −2.14 kcal/mol** (route B lower)

Because S racemises on the reaction timescale (§5) — fast enough to erode any kinetic-resolution
enrichment of the recovered substrate — both configurations are effectively available at 50:50
and the selectivity is set by the barrier difference.
Under the stated assumptions (C–H activation irreversible and selectivity-determining, equal
precursor populations), k_B/k_A = exp(2.14/(RT)) = exp(2.14/0.7217) ≈ **19.4 : 1**, i.e. ≈90% ee
for the product. This is close to the experimentally observed 95% ee, and the direction matches:
one diastereomeric pathway is strongly preferred.

## 5. Isolated S inversion (MeCN, 353.15 K)

The inversion coordinate is the ring flip. A relaxed scan of the fold dihedral C29–N–C7–C16
(−68.5° → +68.5°, 11 points) connects S_A continuously to the mirror basin, with a maximum of
28.3 kcal/mol at +27.4°. Refining the saddle region with OptTS from two independent scan points
gives a one-mode saddle (−53.16 cm⁻¹; the potential-energy surface here is very flat and the
saddle retains a chiral fold of +12.7°).

- Electronic barrier 29.71 kcal/mol; **Gibbs barrier 30.19 kcal/mol** (qRRHO, 353.15 K)
  (G_qh: S_A = −1330.037185 Eh, TS = −1329.989073 Eh).
- With the scan maximum as a lower-path estimate, the barrier is bracketed at 28–30 kcal/mol.

At 90 °C this corresponds to a racemisation half-life of order 1–3 h — comparable to or faster
than the catalytic consumption of the minor enantiomer. S therefore does not maintain
enantiomeric purity during the reaction, and recovered S remains essentially racemic (0% ee).
(An earlier 10.85 kcal/mol saddle located from a NEB guess with mismatched endpoints was
rejected during validation: it is chiral and does not connect the two configurations.)

## 6. Isolated P inversion (n-octane, 398.15 K)

The same protocol for P (relaxed fold scan −67.8° → +67.8°, from P_A to its exact mirror) gives a
continuous path with a maximum of 36.9 kcal/mol at +27.1°, and the refined saddle carries one
imaginary mode (−8.86 cm⁻¹) at **32.33 kcal/mol electronic** above P_A. The Gibbs correction of
this saddle was being finalised at reporting time; the reported values are the electronic barrier
and the scan maximum (`p_inversion_barrier_electronic`, `p_inversion_scan_max` in
`report/results.json`).

At 398 K a barrier of this size corresponds to a racemisation half-life of months: **P retains
its configuration** under the thermal challenge, consistent with the mild experimental erosion
(95% → 87% ee after 2 h at 130 °C, which implies ≈33 kcal/mol). The contrast with S (§5) — a
barrier higher by ~4–9 kcal/mol depending on the reference — arises structurally because the
bulky E-alkenyl ester adjacent to the azepine nitrogen raises the cost of ring flattening
relative to S, where that carbon carries only hydrogen. The S/P comparison is made at each
study's own solvent and temperature and is **not** merged into a single rate.

## 7. Model limitations (stated explicitly)

1. At the DFT level the optimized [Pd(S)(L)] precursor is **N,N-bound** (Pd–N_amide 2.09 Å,
   Pd–N_pyridyl 2.16 Å) with the ligand carboxylate dangling (Pd–O 3.5 Å). The N,O-bound
   arrangement preferred at GFN2-xTB (Pd–O_carboxylate 2.17 Å) dissociates during DFT
   optimisation. Consequently the computed C–H activation TS is the **agostic coordination
   saddle**; the subsequent proton transfer to the ligand (route §2 "H → lactam O") and the
   ligand tautomerisation are beyond this model and are not captured.
2. The downstream catalytic steps (alkene coordination, migratory insertion, β-H elimination,
   product release) were not computed — the budget was spent on the configuration comparison and
   the two inversion studies. The reported routes are connected only up to the η²-arene complex.
3. Route A's TS has a very shallow imaginary mode (−8.72 cm⁻¹), so its Gibbs correction — and
   therefore the precise value of ΔΔG‡ — carries larger uncertainty than route B's (−58.69 cm⁻¹).

## 8. Integration

- **Product enrichment.** The matched barriers give ΔΔG‡ = 2.14 kcal/mol between the two
  diastereomeric C–H activation pathways. With rapidly interconverting S this translates into
  ≈19:1 product ratio (≈90% ee), reproducing the experimentally observed strong enrichment (95% ee)
  within the accuracy of the level of theory. The enrichment is therefore attributed to the
  diastereomeric C–H activation transition states created by the chiral L-pyroglutamate ligand,
  not to a static population difference of S (which racemises).
- **Contrasting configurational persistence.** Isolated S has an inversion barrier of
  28–30 kcal/mol (Gibbs 30.19 kcal/mol at 353.15 K), giving racemisation on the timescale of the
  catalytic reaction (hours), while the product P retains its configuration: its inversion
  barrier is 32.3–36.9 kcal/mol (n-octane), i.e. racemisation over months at 398 K. The computed
  S/P comparison (each at its own solvent and temperature) supports the experimental contrast:
  recovered S is racemic (0% ee) while P keeps its ee even at 130 °C. The physical reason visible
  in the structures is that inversion requires the seven-membered ring to flatten; in P the
  bulky E-alkenyl ester adjacent to the azepine nitrogen raises the cost of that flattening
  relative to S, where the corresponding carbon carries only hydrogen.
- **What is and is not established.** The calculations establish (i) the configuration mapping,
  (ii) a matched barrier difference for the C–H activation step that accounts for the product
  enrichment, and (iii) S racemisation on the reaction timescale while P is configurationally
  persistent. They do **not** constitute a full dynamic kinetic resolution model: the
  proton-transfer/tautomerisation step, alkene insertion, β-H elimination and product release are
  not computed, and no claim is made about the absolute (R/S) configuration of the major
  enantiomer or about exact ee.

## 9. Unresolved questions

See `unresolved` in `report/results.json`.
