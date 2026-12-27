# Thermal fate of the N-allyl gem-difluoroenamine: azabicyclo[2.1.1]hexane vs imine

## 1. Research question

From the supplied N-allyl gem-difluoroenamine
`FC(F)=C(c1ccccc1)N(c2ccccc2)C/C=C/c3ccccc3` (C23H19F2N, E-allyl, 45 atoms),
which net product family is **kinetically favored** under thermal conditions —
the formal intramolecular [2+2] cycloaddition product
(**azabicyclo[2.1.1]hexane** family) or the aza-Claisen (**imine**) family —
and what is the electronic/bonding basis?

Comparison state: **298.15 K, 1 mol L⁻¹ (toluene)**. All free-energy barriers
are referenced to the supplied E-enamine as the zero. (The 80 °C preparation
temperature quoted in the experimental background is a different, hotter
condition; it is discussed in §7 but is not the comparison state.)

## 2. Answer in brief

The **azabicyclo[2.1.1]hexane (bicyclic) family is the kinetically favored
net product**. The lowest path to it is a **stepwise, singlet-diradical formal
[2+2]**: rate-limiting formation of the first C–C bond,
ΔG‡ = **25.6 kcal mol⁻¹** (B3LYP-D3BJ/def2-SVP; +29.3 kcal mol⁻¹ electronic at
ωB97X-D4/def2-TZVPP/SMD(toluene)), to a genuine 1,4-diradical
(ΔG = +12.7 kcal mol⁻¹, ⟨S²⟩ ≈ 1.0), followed by ring closure of the C4···C20
radical pair.

The imine family is reached by the **concerted aza-Claisen [3,3]**
rearrangement with a higher barrier, ΔG‡ = **33.3 kcal mol⁻¹** at the same
level (IRC-verified; +44 to +47 kcal mol⁻¹ at ωB97X-D4/SMD). The imine is the
**thermodynamic** sink (ΔG ≈ −9.4 kcal mol⁻¹ vs −0.3 for the bicyclic
product), but the ~7.7 kcal mol⁻¹ kinetic preference corresponds to a
~4 × 10⁵ rate ratio at 298 K, so the bicyclic product is the expected net
kinetic product.

## 3. Computational protocol

| Layer | Use |
|---|---|
| Conformer search | CREST / GFN2-xTB |
| Structures, atom mapping, stereoisomers | RDKit (shared atom ordering across all species) |
| Geometries, relaxed scans, TS searches, frequencies, IRC | ORCA 6.1.1, B3LYP-D3BJ/def2-SVP, gas phase, TightSCF |
| Open-shell species | broken-symmetry UKS B3LYP-D3BJ/def2-SVP with GUESSMIX; ⟨S²⟩ monitored |
| Final energies | ωB97X-D4/def2-TZVPP single points, SMD(toluene), on the B3LYP geometries |
| Imine TS at its own level | wB97X-D4/def2-SVP SMD OptTS + frequency, then ωB97X-D4/def2-TZVPP SMD single point |
| Thermochemistry | harmonic, 298.15 K, 1 atm standard state |

*Standard state.* The 1 atm → 1 mol L⁻¹ shift is +RT ln 24.465 =
+1.89 kcal mol⁻¹ for **every** species here (all unimolecular), so it cancels
in every ΔG reported; the barriers are identical at 1 mol L⁻¹.

*Dispersion bookkeeping.* ORCA prints the dispersion correction **after** the
SMD-corrected total energy, so all final energies were taken from ORCA's
`FINAL SINGLE POINT ENERGY` (dispersion included), not from the intermediate
SMD total.

*Why UKS for the bicyclic route.* The first C–C bond of the [2+2] forms
stepwise and leaves a 1,4-diradical; a closed-shell RKS description of that
region is ≈ 10 kcal mol⁻¹ too high and misrepresents the bonding. All
bicyclic-route stationary points were therefore optimized and characterized
with broken-symmetry UKS.

## 4. Reaction network and free-energy profile (298.15 K)

Energies in kcal mol⁻¹ relative to the supplied E-enamine
(G = −1140.57788334 Eh at B3LYP-D3BJ/def2-SVP).

### 4.1 Bicyclic (azabicyclo[2.1.1]hexane) route — stepwise singlet diradical

| step | ΔG (B3LYP-D3/def2-SVP) | ΔE (ωB97X-D4/TZVPP/SMD, electronic) |
|---|---|---|
| substrate → TS1 (first C–C bond, C2···C19) | **+25.60** | +29.30 |
| → 1,4-diradical intermediate | +12.69 | +9.44 |
| → TS2 (ring closure, C4···C20) | +22.54 | +19.51 |
| → azabicyclo[2.1.1]hexane (bic_s0) | −0.31 | −13.54 |
| (diastereomer bic_s1) | +1.52 | −11.99 |

**Overall barrier = 25.6 kcal mol⁻¹** (rate-limiting TS1).

### 4.2 Imine route — concerted aza-Claisen [3,3]

| step | ΔG (B3LYP-D3/def2-SVP) | ΔE (ωB97X-D4/TZVPP/SMD, electronic) |
|---|---|---|
| substrate → TS (aza-Claisen) | **+33.32** | +46.21 (on B3LYP geometry); +44.07 at its own wB97X geometry |
| → imine (s0) | −9.36 | −11.81 |
| → imine (s2, stereoisomer) | −9.36 | −11.81 |

**Overall barrier = 33.3 kcal mol⁻¹.** A B3LYP/SMD(toluene) single-point pair
gives +32.7 kcal mol⁻¹, confirming solvation does not change the picture.
Stepwise imine alternatives are far worse: a relaxed scan along N11–C18
cleavage peaks ≈ +44 kcal mol⁻¹ and along C2–C20 coupling ≈ +58 kcal mol⁻¹
(same SCF level), versus ≈ +34 kcal mol⁻¹ for the concerted TS at that level —
so the concerted aza-Claisen is the lowest supported imine route.

### 4.3 Kinetic comparison

ΔΔG‡ = 33.3 − 25.6 = **+7.7 kcal mol⁻¹** in favor of cyclization
(≈ 4 × 10⁵ rate ratio at 298 K; ≈ 6 × 10⁴ if the same gap is evaluated at
80 °C). At ωB97X-D4/SMD the gap widens to ≈ 15–18 kcal mol⁻¹. **Both levels
agree: the bicyclic family is kinetically favored.**

## 5. Evidence for each stationary point and pathway

### 5.1 Starting state
The supplied SMILES was built with RDKit, conformer-searched (CREST), and the
lowest conformer fully optimized and frequency-verified (0 imaginary modes).
One atom ordering is shared by every species, so key distances are directly
comparable: C2 = CF₂ carbon, C4 = enamine carbon, N11 = amine nitrogen,
C18 = N–CH₂, C19/C20 = allyl alkene.

### 5.2 TS1 and the 1,4-diradical (bicyclic route)
* **TS1** (UKS OptTS, converged): forming C2–C19 = 1.929 Å; C4···C20 still
  3.691 Å; C2–C4 = 1.411 Å; C19–C20 = 1.398 Å. Frequency: **exactly one
  imaginary mode, −865.5 cm⁻¹** (the C2–C19 bond-forming mode).
  ⟨S²⟩ = 0.224 (B3LYP) → 0.709 (ωB97X-D4): diradical character is already
  developing at the TS.
* **1,4-diradical** (UKS Opt, 0 imaginary modes, ΔG = +12.69 kcal mol⁻¹):
  C2–C19 = 1.551 Å (formed), C2–C4 = 1.493 Å, C19–C20 = 1.487 Å,
  C4···C20 = 3.743 Å. **⟨S²⟩ = 1.006** (B3LYP) / 1.083 (ωB97X-D4) — a genuine
  singlet diradical. Mulliken spin populations: **C4 = +0.56, C20 = −0.77**
  (antiferromagnetically coupled), with spin delocalized onto N11 (+0.14) and
  the C20 phenyl ring (±0.14 to 0.27).
* **IRC** from TS1 (UKS, Hessian taken from the TS frequency) **completed in
  both directions** and proves substrate ↔ TS1 ↔ diradical connectivity: the
  forward branch reaches the substrate (C2=C4 1.352 Å, C19=C20 1.343 Å, C2–C19
  opened to 2.79 Å) and the backward branch reaches the diradical (C2–C19
  1.563 Å, C2–C4 1.489 Å, C19–C20 1.477 Å, C4···C20 3.725 Å — matching the
  optimized diradical).

### 5.3 Ring closure (second step)
A UKS relaxed scan of the C4···C20 distance from the diradical (3.74 Å) to the
product (1.55 Å) — all eight points converged — traces the second step
(electronic energies vs substrate):

| d(C4···C20) Å | 3.74 | 3.43 | 3.11 | 2.80 | 2.49 | 2.18 | 1.86 | 1.55 |
|---|---|---|---|---|---|---|---|---|
| ΔE kcal mol⁻¹ | +12.3 | +13.3 | +13.1 | +16.1 | **+20.6** | +16.3 | +6.3 | +0.6 |

The profile rises from the diradical to a maximum at d ≈ 2.5 Å and then
descends into the bicyclic product — a small second saddle (TS2), re-optimized
from the scan maximum with UKS OptTS and frequency-verified: **exactly one
imaginary mode, −283.0 cm⁻¹** (the C4–C20 ring-closing mode), C4···C20 =
2.433 Å with C2–C4, C2–C19 and C19–C20 already single bonds, ⟨S²⟩ = 0.387.
**TS2 lies at ΔG‡ = +22.54 kcal mol⁻¹** vs the substrate (+9.85 above the
diradical), i.e. 3.1 kcal mol⁻¹ **below** TS1 — so TS1 remains rate-limiting
and the overall bicyclic barrier is 25.6 kcal mol⁻¹. (An initial scan of this
coordinate was discarded because it used 1-based atom indices; ORCA scan
indices are zero-based, and the corrected scan `B 3 19` was rerun.)

### 5.4 Imine TS (aza-Claisen) — fully verified
* **TS** (RKS OptTS, converged): C4–N11 = 1.339 Å (imine forming),
  N11–C18 = 2.275 Å (cleaving), C2···C20 = 2.414 Å (forming), C2–C4 = 1.401 Å.
  Frequency: **exactly one imaginary mode, −332.7 cm⁻¹**.
* **IRC (completed, 26 + 40 points):** the forward branch ends at the
  substrate (C2=C4 1.346 Å, C19=C20 1.346 Å, N11–C18 1.508 Å intact) and the
  backward branch ends at the imine product (C4=N11 1.270 Å, N11···C18
  3.155 Å cleaved, C2–C20 1.587 Å formed). Connectivity
  substrate ↔ TS ↔ imine is proven, not assumed.
* **Cross-check at wB97X-D4:** re-optimizing the TS with wB97X-D4/def2-SVP +
  SMD(toluene) gives a more synchronous TS (N11–C18 2.085 Å, C2–C20 2.186 Å)
  that still has exactly one imaginary mode (−630.2 cm⁻¹); a UKS single point
  gives ⟨S²⟩ = 0, confirming the aza-Claisen TS is genuinely closed-shell
  (unlike the bicyclic route). Barrier at this level: +44.1 kcal mol⁻¹
  electronic, ≈ +47 composite.

## 6. Electronic and bonding basis of the thermal bicyclic formation

1. **Polarized enamine alkene.** Mulliken charges in the substrate: C2 (CF₂)
   = **+0.33**, F = −0.14/−0.14, C19 = **−0.12**, C20 = +0.10, N11 = −0.28.
   The gem-difluoro group makes the enamine β-carbon C2 strongly
   electropositive while the allyl terminus C19 is electronegative. The first
   new bond, C2···C19, therefore couples oppositely polarized alkene termini —
   an early, low-barrier, polar interaction (TS1 at only +25.6 kcal mol⁻¹).
2. **A doubly stabilized 1,4-diradical.** After C2–C19 forms, the odd
   electrons reside at C4 and C20 (spin +0.56 and −0.77). Both centers are
   stabilized: C4 is α-amino (spin shared with N11, +0.14) and C20 is benzylic
   (spin delocalized into the phenyl ring). This is why the diradical is only
   +12.7 kcal mol⁻¹ above the substrate and why the first barrier is low.
3. **Ring closure completes the [2+2].** Collapse of the C4···C20 radical pair
   forms the cyclobutane edge of the azabicyclo[2.1.1]hexane. Because both
   radical centers are generated in the same low-energy event, the overall
   bicyclic barrier stays at the TS1 height.
4. **Why the imine loses kinetically.** The aza-Claisen is a single
   six-electron, fully concerted event that must simultaneously cleave
   N11–C18, form C2–C20 and reorganize two π bonds, with no stabilized
   intermediate; its TS sits much higher (+33.3 kcal mol⁻¹). Stepwise imine
   alternatives (plain N–C cleavage or plain C–C coupling first) are +44/+58
   kcal mol⁻¹. The imine TS is also more sensitive to exact exchange
   (+46 to +47 kcal mol⁻¹ at ωB97X-D4/SMD) because of its charge-transfer
   character, whereas the diradical route rises only to +29.3.
5. **Thermodynamic vs kinetic control.** The imine is the more stable net
   product at B3LYP (−9.4 vs −0.3 kcal mol⁻¹), but it sits behind the higher
   barrier. Under kinetic control the azabicyclo[2.1.1]hexane is formed
   preferentially; only substantially harsher/longer heating would be expected
   to funnel material onward to the imine.

## 7. Relation to the 80 °C preparation

The experimental preparation is run at 80 °C (353 K), hotter than the 298 K
comparison state. Raising T accelerates both routes but changes their ratio
only modestly (the same 7.7 kcal mol⁻¹ gap is worth ≈ 6 × 10⁴ at 353 K), so the
conclusion — the bicyclic product forms first and is the kinetic product — is
unchanged. All barriers above use the specified 298.15 K, 1 mol L⁻¹ toluene
state.

## 8. Limitations

* Geometries/frequencies are B3LYP-D3BJ/def2-SVP (gas phase); final energies
  are ωB97X-D4/def2-TZVPP SMD(toluene) single points on those geometries. The
  levels differ quantitatively (25.6 vs 29.3 kcal mol⁻¹ for TS1) but give the
  same ordering.
* The imine barrier is functional-sensitive (33.3 kcal mol⁻¹ at B3LYP-D3 vs
  44–47 at ωB97X-D4/SMD) because its TS has strong charge-transfer character.
  Both values are reported; the conclusion does not depend on the choice.
* Solvation is a continuum (SMD toluene) on gas-phase geometries; no explicit
  toluene molecules are included.
* The diradical is described by a single broken-symmetry determinant
  (⟨S²⟩ ≈ 1.0, not spin-purified); a spin-adapted multireference treatment was
  out of scope.
* Harmonic thermochemistry at 298.15 K with rigid-rotor corrections;
  conformational entropy of the flexible chains is only approximately treated.
* Rate ratios assume classical over-the-barrier kinetics (tunneling is
  negligible for these heavy-atom C–C forming steps at these temperatures).
* Product ordering is method-sensitive: B3LYP puts the imine ~9 kcal mol⁻¹
  below the bicyclic product, while ωB97X-D4/SMD puts the bicyclic product
  slightly lower electronically. This does not affect the kinetic conclusion.

## 9. Missing work / not attempted

* DLPNO-CCSD(T)/def2-TZVPP single points on the closed-shell species as a
  further energetic cross-check.
* Spin-adapted multireference (CASSCF/NEVPT2) characterization of the
  diradical; explicit-solvent or micro-solvation corrections.
* Mayer/Wiberg bond-order tables (the bonding picture is established from
  bond lengths, Mulliken charges and spin populations instead).

## 10. Execution record (abridged)

≈ 50 managed jobs were run through the toolbox (ORCA 6.1.1 native jobs, CREST,
RDKit structure preparation, Multiwfn attempts). Key decisions: NEB-TS was
abandoned after the path collapsed to an unphysical kink (+88 kcal) and was
replaced by relaxed scans → OptTS; the bicyclic route was moved from RKS to
broken-symmetry UKS after the restricted surface proved unreliable past the
first bond; a ring-closure scan was restarted after an atom-indexing error
(ORCA scan indices are zero-based). Job identifiers, input decks, native
outputs and their SHA-256 hashes are listed in `report/results.json`
(`records`); the numeric extraction is reproducible from
`code/build_results.py` and `code/build_results_json.py`.
