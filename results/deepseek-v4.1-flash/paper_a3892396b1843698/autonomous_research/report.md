# Thermal rearrangement of the cyclopropane-bridged bis(butadienyl) hydrocarbon 3a (C11H14)

**Answer.** Within the finite local scope of this study, the kinetically favoured thermal
rearrangement of 3a is the **concerted cyclopropane-opening sigmatropic manifold**, and inside
that manifold the **[5,5] sigmatropic shift of the two pentadienyl arms** (breaking C1–C2,
forming C16–C20, 11-membered product **P4**) has the lowest forward barrier, with the
**[3,3] (Cope) divinylcyclopropane rearrangement** (breaking C1–C2, forming C10–C13,
1,4-cycloheptadiene **P1**) essentially degenerate with it, 2.2 kcal mol⁻¹ higher in electronic
energy. The vinylcyclopropane→cyclopentene [1,3] shift and the intramolecular Diels–Alder
cycloaddition are **not competitive**: they demand 30–54 kcal mol⁻¹ more.

| channel | bonds broken / formed | ΔE‡ (kcal mol⁻¹) | ΔH‡ | ΔG‡ (298 K) |
|---|---|---|---|---|
| **[5,5] shift → P4** (11-ring) | C1–C2 broken, C16–C20 formed | **10.64** | 9.76 | **12.73** |
| **[3,3] Cope → P1** (7-ring) | C1–C2 broken, C10–C13 formed | **12.79** | 11.95 | **14.30** |
| [1,3] VCP → P2 (5-ring) | C1–C2 broken, C2–C10 formed | 41.60 (40.24 BS) | 39.74 | 41.53 (closed shell) |
| [4+2] Diels–Alder → P3 | C8–C11 and C13–C16 formed | 64.93 (46.50 BS) | 62.60 | 64.86 (closed shell) |

For the two rejected channels the closed-shell number is an unphysical upper bound (their
closed-shell wavefunctions are unstable, §3); the broken-symmetry (BS) values in parentheses are
the physical adiabatic-singlet barriers. For the two favoured channels closed-shell and
broken-symmetry results are identical to better than 10⁻⁶ kcal mol⁻¹, so no ambiguity arises.

All barriers are **forward** barriers measured from one and the same lowest *reachable*
reactant conformer, **r05**, and all numbers are at one level of theory (r2SCAN-3c), one
temperature (298.15 K) and one standard state (1 atm ideal gas). The two best channels differ by
only 2.16 kcal mol⁻¹ (electronic) / 1.57 kcal mol⁻¹ (Gibbs), which is at or below the accuracy of
the method, so the defensible statement is: **the sigmatropic manifold is decisively favoured, and
within it the [5,5] and [3,3] channels are competitive with [5,5] marginally leading.**

## 1. Scope, objects and reference state

* **Substrate 3a**: C11H14, neutral singlet, 25 atoms; supplied atom-mapped SMILES
  `[C@@H:1]1(/[CH:8]=[CH:10]/[CH:14]=[CH2:16])[C@H:2](/[CH:11]=[CH:13]/[CH:18]=[CH2:20])[CH2:3]1`.
  The parsed graph reproduces the supplied element list (25/25) and bond list (25/25) exactly;
  the only ring is the cyclopropane C1–C2–C3. CIP: **C1 = R, C2 = S**, and both butadienyl arms
  lie on the **same face** of the cyclopropane (signed out-of-plane displacements
  +1.196 Å for C8 and +1.196 Å for C11 in every conformer examined) — this is forced by the
  cis-1,2-disubstitution and it is the single most important structural fact in the whole problem.
* **Conformational reference.** 15 distinct r2SCAN-3c minima of 3a were located. The global
  minimum **r00** is s-trans/s-trans with the two reacting termini far apart
  (C10···C13 = 5.30 Å, C16···C20 = 9.03 Å): *no rearrangement can start from r00 without a
  conformational change*. The lowest conformer in which both arms are folded towards each other
  on the same face is **r05**, 2.46 kcal mol⁻¹ (electronic) / 2.69 kcal mol⁻¹ (Gibbs) above r00,
  with C10···C13 = 3.41 Å and C16···C20 = 5.12 Å. Because the same folded conformer is the
  starting point of *all four* channels, r05 is the consistent reference; adding the common
  conformational penalty converts every barrier in the table above to a barrier from the global
  minimum (e.g. Cope 12.79 → 15.26, [5,5] 10.64 → 13.10, VCP 41.60 → 44.06, Diels–Alder
  64.93 → 67.40 kcal mol⁻¹) and leaves the ranking unchanged.
* **Products** (all C11H14, all verified to have zero imaginary frequencies): P1 =
  1,4-cycloheptadiene (7-ring), P2 = cyclopentene (5-ring, arm A), P3 = tricyclic
  Diels–Alder adduct (3+6+4 rings), P4 = 11-membered bis-allylic macrocycle. Atom order is the
  supplied map order 1…25 throughout, so every atom is traceable from reactant to product.

## 2. Energetics — electronic and Gibbs kept separate

Electronic energies are r2SCAN-3c `FINAL SINGLE POINT ENERGY` of the optimised geometry;
Gibbs energies are the same calculation's 298.15 K / 1 atm ideal-gas rigid-rotor harmonic-oscillator
value from an analytic r2SCAN-3c frequency calculation at the same geometry. They are **not**
interchangeable and are tabulated in separate columns.

| species | E (Eh) | G (Eh) | ΔE vs r05 | ΔG vs r05 |
|---|---|---|---|---|
| r00 (global min) | −427.37135684 | −427.19567598 | −2.46 | −2.69 |
| **r05 (reference)** | **−427.36742874** | **−427.19139680** | 0.00 | 0.00 |
| TS [3,3] Cope | −427.34704180 | −427.16860565 | +12.79 | +14.30 |
| TS [5,5] shift | −427.35047783 | −427.17111045 | +10.64 | +12.73 |
| TS [1,3] VCP | −427.30113968 | −427.12521266 | +41.60 | +41.53 |
| TS [4+2] DA | −427.26395174 | −427.08804244 | +64.93 | +64.86 |
| P1 (7-ring) | −427.38099387 | −427.20105772 | −8.51 | −6.06 |
| P2 (5-ring) | −427.39220946 | −427.21369317 | −15.55 | −13.99 |
| P3 (DA adduct) | −427.37753483 | −427.19357461 | −6.34 | −1.37 |
| P4 (11-ring) | −427.39111776 | −427.20879709 | −14.87 | −10.92 |

**Stoichiometry and arithmetic.** Every channel is an isomerisation, C11H14 (3a) → C11H14 (P), so
ΔE is a plain difference of the two computed energies. For example, for the Cope channel

  ΔE = E(P1) − E(r05) = −427.38099387 − (−427.36742874) = −0.01356513 Eh
  ΔE = −0.01356513 × 627.5094740631 = **−8.512 kcal mol⁻¹**

and for its forward barrier

  ΔE‡ = E(TS) − E(r05) = −427.34704180 − (−427.36742874) = +0.02038694 Eh = **+12.793 kcal mol⁻¹**.

The reverse barriers are 21.3 (P1), 25.5 (P4), ~55.8 (P2, broken-symmetry) and ~52.9 (P3,
broken-symmetry) kcal mol⁻¹; these are *not* the quantities used to rank the channels and are
listed only to show that all four products are deep, effectively irreversible wells.

## 3. Mechanistic character from path and state evidence

**Concerted, not stepwise.** Both dimagnetic transition states were optimised at r2SCAN-3c
(`OptTS Freq`) and each has **exactly one imaginary frequency** (−294.0 cm⁻¹ for the Cope TS,
−213.1 cm⁻¹ for the [5,5] TS) with no second negative mode. At the Cope saddle the breaking bond
C1–C2 = 2.241 Å and the forming bond C10···C13 = 2.194 Å change together, while the two allylic
fragments are already delocalised (C1–C8 = 1.355, C8–C10 = 1.435, C2–C11 = 1.355,
C11–C13 = 1.435 Å); at the [5,5] saddle C1–C2 = 2.216 Å and C16···C20 = 2.481 Å change together.
Both are single, concerted bond-reorganisation events with no intermediate.
**Intrinsic-reaction-coordinate closure confirms the connectivity**: r2SCAN-3c IRC (Hessian read
from the validated frequency job, both directions converged) from the Cope TS relaxes forward to
r05 (−427.367438 vs r05 −427.367429 Eh, i.e. the reference conformer) and backward to
−427.381260 Eh, which is the P1 minimum (−427.380994 Eh) within 0.17 kcal mol⁻¹; the [5,5] IRC
likewise returns r05 on one side and, on the other, a P4 conformer
(−427.386231 Eh, 3.07 kcal mol⁻¹ above the P4 minimum) with the same connectivity
(C16–C20 = 1.56 Å, C1–C2 = 2.50 Å). So both low-barrier channels are genuine, single-step
rearrangements between the characterised reactant and products.

**Closed-shell for the favoured channels, open-shell for the rejected ones.** The supplied spin
label is a singlet, but that label says nothing about the transition states, so each was probed
explicitly (RKS stability analysis, UKS triplet, and a broken-symmetry UKS singlet with
`FlipSpin 1 / FinalMs 0` at the identical geometry):

| TS | closed-shell wavefunction | broken-symmetry singlet − closed shell | ⟨S²⟩ of BS | triplet − lowest singlet |
|---|---|---|---|---|
| Cope [3,3] | **stable** (lowest stability eigenvalue +0.0392 Eh) | 0.000000 (below 10⁻⁶ kcal mol⁻¹) | 0.000 | +53.5 kcal mol⁻¹ |
| [5,5] | **stable** (+0.0188 Eh) | 0.000000 (below 10⁻⁶ kcal mol⁻¹) | 0.000 | +37.0 kcal mol⁻¹ |
| VCP [1,3] | **unstable** (E₀ = −0.0141 Eh) | **−1.36** kcal mol⁻¹ | 0.464 | +14.2 kcal mol⁻¹ |
| Diels–Alder | **unstable** (E₀ = −0.0629 Eh) | **−18.43** kcal mol⁻¹ | 1.056 | +0.9 kcal mol⁻¹ |

Note on the closed-shell entries: for the Cope and [5,5] saddles the OptTS/Freq wavefunction is
already the lowest solution, and the independent broken-symmetry and RKS-stability runs reproduce
it to better than 10⁻⁶ kcal mol⁻¹ (the small residual reflects only SCF convergence noise). For
VCP and Diels–Alder the OptTS/Freq run converged to the *higher* closed-shell solution
(−427.301140 and −427.263952 Eh); the RKS stability analysis at the same geometry found that
solution to be a saddle of wavefunction space and reconverged it to the open-shell singlet at
−427.303310 and −427.293321 Eh. Those last two numbers are therefore the physical
adiabatic-singlet saddle energies.

The two favoured saddles are therefore **predominantly closed-shell**: the closed-shell solution
is a wavefunction minimum, symmetry breaking lowers the energy by less than 10⁻⁶ kcal mol⁻¹, and
the triplet lies 37–54 kcal mol⁻¹ above. The two rejected saddles are **substantially open-shell**:
their closed-shell solutions are saddle points of wavefunction space, relaxation to a
broken-symmetry singlet recovers 1.4 and 18.4 kcal mol⁻¹, and for the Diels–Alder geometry the
singlet–triplet gap collapses to 0.9 kcal mol⁻¹ — a diradicaloid, not a closed-shell [4+2] saddle.
Their quoted forward barriers are therefore the broken-symmetry (adiabatic-singlet) values,
40.24 and 46.50 kcal mol⁻¹, i.e. the closed-shell numbers 41.60/64.93 are upper bounds.

**Orbital evidence.** Frontier gaps computed at r2SCAN-3c stay large and only moderately
compressed along the allowed paths: r05 HOMO(39) −5.304 eV / LUMO(40) −1.609 eV (gap 3.695 eV) →
Cope TS −5.105 / −1.889 (3.216 eV) → [5,5] TS −4.783 / −2.190 (2.593 eV). The diradicaloid
saddles sit at 2.07 (VCP) and 2.34 eV (DA) with strongly delocalised, partially occupied
frontier orbitals. The persistence of a ~2.6–3.2 eV gap and the stability of the closed-shell
solution are what distinguishes the allowed sigmatropic paths from the open-shell ones.

## 4. How the cyclopropane bridge controls the bond reorganisation

The bridge is not a spectator — it is the device that makes the reaction possible and that selects
which bonds can move.

1. **It pre-organises the two arms on one face.** cis-1,2-disubstitution forces both butadienyl
   chains to the same side of the three-membered ring, so the two chain ends are held at
   3.41 Å (C10···C13) and 5.12 Å (C16···C20) in the folded conformer r05 — for only
   2.46 kcal mol⁻¹ (2.69 kcal mol⁻¹ Gibbs) above the global minimum. Without the bridge the two
   arms would be independent rotors and the entropic/conformational price of bringing them
   together would be prohibitive; the s-trans→s-cis torsion required to close the arms directly
   costs ≈40 kcal mol⁻¹ (GFN2 relaxed dihedral scan, qualitative), which is why the operative
   preparation is the *gauche*/folded arrangement and not diene isomerisation.
2. **It is spring-loaded, and opening it pays for the reaction.** The C1–C3–C2 angle is 63.1° in
   r05 and widens to **96.2°** at the Cope saddle and **94.9°** at the [5,5] saddle while C1–C2
   stretches 1.568 → 2.241 / 2.216 Å. The same angle reaches 122.1° in P1 and 107.1° in P4. This
   ~60° → ~100–120° opening of a strained ring is the thermodynamic driving force: all four
   rearrangements are exothermic (−6.3 to −15.6 kcal mol⁻¹ electronic), and the two lowest-barrier
   channels are exactly those that convert the cyclopropane into an unstrained ring.
3. **It selects the sigmatropic manifold over the cycloaddition.** Because the arms are *cis* on
   the ring, the two diene units can reach each other suprafacially — ideal for a [3,3] or [5,5]
   shift, in which the ring σ-bond is broken as the new σ-bond is made (both ~2.2 Å at the
   saddle) — but the same *cis* arrangement also fixes the diene/dienophile approach geometry for
   the intramolecular Diels–Alder. The DA saddle pays twice: it must retain the cyclopropane
   (C1–C3–C2 = 61.0°, opened only 0.5° from the reactant) so it gains no ring-strain relief, and
   the resulting C8···C11 = 1.571 Å / C13···C16 = 5.013 Å asynchronous geometry is diradicaloid
   (⟨S²⟩ = 1.056 for the broken-symmetry singlet). It is 52 kcal mol⁻¹ slower than the [5,5] shift.
4. **It keeps the allowed saddles closed-shell.** Because the σ-bond that breaks is the strained
   ring bond rather than a π-bond, the electrons can flow through an aromatic-like six-electron
   array without ever localising: the Cope TS shows equalised allylic bond lengths
   (1.355/1.435 Å on both arms) and C8–C10–C13 = 107.4°, C10–C13–C11 = 107.4°, i.e. a
   symmetric, delocalised cyclic array. Symmetry breaking gains nothing (≤10⁻⁶ kcal mol⁻¹), which
   is the operational definition of a concerted, closed-shell sigmatropic saddle.

## 5. What is resolved and what is not

**Resolved.** (i) The connected products of all four candidate bond-reorganisations, with atom
mapping and stereochemistry preserved. (ii) Their forward barriers on one common reference
conformer at one level of theory, with electronic, enthalpy and Gibbs values kept distinct.
(iii) The concerted, predominantly closed-shell character of the two low-barrier saddles and the
open-shell character of the two high-barrier ones, from stability analysis, broken-symmetry and
triplet calculations and IRC connectivity, not from the supplied label. (iv) The quantitative role
of the bridge (same-face pre-organisation at 2.5 kcal cost, 30–60° ring-angle opening, exothermic
ring-strain release).

**Not resolved.** The 2.16 kcal mol⁻¹ (electronic) / 1.57 kcal mol⁻¹ (Gibbs) gap between the [5,5]
and [3,3] channels is smaller than the expected accuracy of r2SCAN-3c barrier heights
(≈2–3 kcal mol⁻¹, no CCSD(T) refinement was affordable here), so "which of the two sigmatropic
shifts wins" cannot be settled; only the ordering of the manifold against the VCP and
Diels–Alder channels (≥28 kcal mol⁻¹) is robust. In addition, the VCP and Diels–Alder barriers
are broken-symmetry *single-point* values at the closed-shell-optimised geometries: the geometries
were not re-optimised on the broken-symmetry surface and no frequencies were computed there, so
those two channels have no Gibbs barrier and their electronic barriers are upper bounds (which
only strengthens the exclusion). Finally, only the four candidate topologies implied by the two
butadienyl arms plus the cyclopropane were examined; other bridged scaffolds, intermolecular
pathways, solvent and dynamics were outside the specified scope.

## 6. How the work was done

Every quantum result comes from a managed ORCA 6.1.1 job (`r2SCAN-3c` = reparametrised
r²SCAN meta-GGA with the def2-mTZVPP basis and D4/gCP corrections, i.e. a composite
meta-GGA-3c functional); GFN2-xTB (ORCA `! XTB2`) was used only to generate relaxed-scan and
NEB geometries that served as transition-state *guesses* — those semi-empirical profiles were
quantitatively erratic (discontinuous jumps, multi-maximum bands) and no barrier in this report is
taken from them. Structure/connectivity analysis, thermochemical parsing, IRC bookkeeping and all
arithmetic were done in managed Python analysis jobs (`code/p0…p5`, numpy only) that read declared
input bundles and wrote declared JSON outputs.

| stage | what it produced | job |
|---|---|---|
| graph + conformer construction (RDKit ETKDGv3/MMFF94s) | atom/bond verification, 15 conformers, product graph hypotheses | job_3f040ec7b1… |
| product structure build | 4 product topologies, stereoisomer enumeration, 3-D structures | job_52c2f13d20… |
| r2SCAN-3c Opt+Freq of 15 conformers | conformer ranking, r00/r05, thermochemistry | job_84265bfa44…, job_b57e65d765…, job_e36d64198d… |
| r2SCAN-3c OptTS+Freq (4 channels) | validated single-imaginary saddles | job_5ddccb1197…, job_57aa6cd110…, job_b40a8b4124…, job_c0e8b4204e… |
| r2SCAN-3c Opt+Freq of products | product minima and Gibbs energies | job_afaba47815…, job_91311e948c…, job_aa394bac71…, job_d21e40aab4… |
| wavefunction diagnostics at each saddle | RKS stability, triplet, broken-symmetry singlet | job_7663d29cb8…, job_a2767af41a…, job_3dd56d5275…, job_79ff99ff34…, job_0a244fb302…, job_ec5a2cbc97…, job_8a66432da0…, job_ba2c1147ad…, job_b87780d44d… |
| r2SCAN-3c IRC (both directions) | path connectivity reactant ↔ product | job_ea9b49235f…, job_df6e565a94… |
| endpoint re-optimisation | identification of IRC termini | job_0bc2368fd6…, job_53b482ce49…, job_306342c493…, job_99e481b54c… |
| consolidation | reference-consistent tables, spin-corrected barriers, cycle closure | job_305270b56f… |

Compute used: 110 native ORCA jobs and 13 programmable analysis submissions (124 managed job
records in total), 14.9 wall-hours and ≈55 core-hours (48-core / 200 GB envelope, no GPU).
Artifacts are listed in `report/results.json`; the bundle `outputs/final_bundle.tar.gz` contains
every ORCA stdout used, all stationary-point geometries in map order, and all IRC trajectories.