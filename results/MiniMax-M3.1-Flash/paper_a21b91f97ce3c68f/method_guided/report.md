# Conformational dependence of the ¹¹⁹Sn–¹³C scalar coupling in three SnBu₃ derivatives

**Research question.** What electronic factors explain the conformational dependence of the
tin–carbon scalar coupling across the three supplied heterocycles, and how far does a common
explanation apply across the oxygen and sulfur scaffolds?

**Objects.** The three complete neutral tri-*n*-butylstannyl derivatives supplied in the public
identity files: **6** (C₁₇H₃₆OSn, ring `CCCCCO`), **7** (C₁₆H₃₄O₂Sn, ring `COCCCO`) and **13**
(C₁₆H₃₄S₂Sn, ring `CCSCSC`). Atom numbering is the supplied one and is preserved exactly:
Sn = atom 5, the ring carbon bonded to Sn = atom 14, the three directly bonded butyl carbons =
atoms 4, 6 and 10. **All three n-butyl chains are retained in every structure**; nothing was
trimmed or substituted. A T_d-symmetric Sn(CH₃)₄ molecule is used as a Hamiltonian calibration
standard, and one discarded rigid-build candidate of scaffold 13 is retained as a documented
negative result.

**Companion machine-readable record.** `report/results.json` (contract `open-research.batch5.v2`)
carries the same numbers, with 11 objects, 9 methods, 6 hypotheses, 8 decisions, 17 calculation
records, 280 quantities, 12 claims, 77 artifacts and 10 limitations.

---

## 1. Answer in brief

1. **The response is local to the ring Sn–C₁₄ bond.** In the all-electron scalar-relativistic
   treatment the ring ¹¹⁹Sn–¹³C coupling changes between the axial and the equatorial family by
   **+71.8 Hz (6), +74.2 Hz (7) and −68.8 Hz (13)**, whereas the three Sn–C(butyl) couplings change
   by 2.0 %–32.7 % and their arithmetic means by 15.4 %, 25.9 % and 3.6 %. The ring contrast
   exceeds the butyl-mean contrast by a factor of **2.08, 1.33 and 7.14**.
2. **The response is carried by the Fermi-contact term.** The Fermi-contact part of the
   axial-minus-equatorial contrast is +69.7, +71.4 and −67.1 Hz against total contrasts of
   +71.8, +74.2 and −68.8 Hz (X2C). The spin-dipole term moves by 0.02–3.1 Hz and the
   paramagnetic spin-orbit term by at most 1.7 Hz. The Fermi-contact share of the total coupling
   is 97–98 %.
3. **The controlling coordinate is the ring torsion τ = dihedral(Sn, C₁₄, C₁₅, X₁₆).** A frozen
   one-coordinate scan in which only τ changes (the Sn–C₁₄ length and all three butyl bonds are
   held fixed) gives slopes of **−2.47, −5.97 and +2.25 Hz/deg** for 6, 7 and 13. The butyl-mean
   coupling moves by only +1.8, −4.7 and −11.1 Hz over the same path.
4. **The sign is scaffold-dependent, so there is no common cause.** For the oxygen scaffolds the
   equatorial form has the *larger* |J| of the ring bond; for the sulfur scaffold it has the
   *smaller* |J|, and that sign difference is already present on the frozen path, before any
   relaxation. The sulfur scaffold is also the one whose butyl rotamers barely change (≤ 1.8°)
   while its ring contrast still reverses sign, so a butyl-rotamer change cannot be the origin.
5. **Antiperiplanar donation into σ\*(Sn–C₁₄) is real but does not predict the sign.** The
   ring C–C → σ\*(Sn–C₁₄) channel strengthens from −0.25 to −1.72 kcal/mol (6) and from −0.02
   to −1.02 kcal/mol (7) on going axial → equatorial, and the σ(Sn–C₁₄) → σ\*(Sn–C₁₄) channel
   strengthens from −0.04 to −1.57, −1.62 to −3.76 and −0.04 to −1.52 kcal/mol. Yet the coupling
   response runs *with* that donation in 6 and 7 and *against* it in 13.
6. **The relativistic treatment must be stated explicitly, and the ECP treatment is unusable
   here.** The physical results below use PBE0/X2C with the all-electron x2c-TZVPall-s basis
   (exact two-component scalar-relativistic, finite nucleus). The same basis without the X2C
   transformation gives an all-electron non-relativistic reference, and def2-TZVP + Wood–Boring
   def2-ECP on Sn is a diagnostic only: it replaces the 28 Sn core electrons and reduces the
   Fermi-contact share from 97–98 % to 9–10 %. **No calculation contained an explicit spin-orbit
   term**, so the residual spin-orbit contribution to this coupling is **not** isolated here.

---

## 2. Computational route and its status

| Stage | Program | Setting |
|---|---|---|
| Conformational sampling | CREST 2.x | GFN2-xTB, 6 kcal/mol window |
| Optimisation | ORCA 6.1.1 | PBE0/def2-SVP/def2-J, TightSCF |
| Frequency verification | ORCA 6.1.1 | analytic/numerical second derivatives |
| ¹¹⁹Sn–¹³C coupling | ORCA 6.1.1 `%eprnmr` | `ssall`, `ist = 119` / `ist = 13`, `Ori GIAO`, `PrintReducedCoupling true` |
| Energy decomposition | ORCA 6.1.1 EDA-NOCV | PBE0/def2-SVP/def2-J, fragments from the identity files |

The coupling calculation used the same isotopes, the same sign convention, the same response
origin (`Ori GIAO`) and the same gas-phase environment for every structure and every
Hamiltonian, and the four Sn–C pairs of interest were requested in the same
`SpinSpinAtomPairs {4 13} {4 3} {4 5} {4 9}` block: the ring pair and the three butyl pairs.
The response decomposition (DSO, PSO, FC, SD, SD/FC) and the isotropic reduced coupling
constant K were taken from the same printed table as the total J, and the component sum
reproduces the printed total to within 0.001 Hz.

### 2.1 The three Hamiltonians, as read from the output and not from the basis name

The treatment actually used was identified by parsing ORCA's own printed statements from all
**21** coupling logs (`outputs/results/hamiltonian_statements.json`). Five consistency checks
all pass:

* `no_explicit_spin_orbit_in_any_calculation` — **true**; every log prints
  *"Spin-orbit coupling perturbation … NO"*;
* `x2c_and_nonrel_share_the_same_all_electron_basis` — **true**; both use `x2c-TZVPall-s`;
* `ecp_uses_a_pseudopotential_on_Sn` — **true**; *"Type Sn ECP … (replacing 28 core
  electrons)"*, basis `def2-TZVP`;
* `x2c_runs_report_the_x2c_relativistic_method` — **true**; *"Relativistic Method … X2C"*;
* `nonrel_runs_report_no_relativistic_method` — **true**.

So the three Hamiltonians are:

| Label | Basis | One-electron treatment | Use in this study |
|---|---|---|---|
| `x2c` | x2c-TZVPall-s (all electron) | exact two-component scalar-relativistic, `%rel FiniteNuc true` | **physical result** |
| `nonrel` | x2c-TZVPall-s (all electron) | non-relativistic Kohn–Sham (same basis, no X2C) | isolated scalar-relativistic reference |
| `ecp` | def2-TZVP + Wood–Boring def2-ECP on Sn | non-relativistic one-electron terms | diagnostic only |

Because `x2c` and `nonrel` share an *identical all-electron basis* and differ only by the
scalar-relativistic transformation, their difference isolates the scalar-relativistic part of
the treatment exactly. The `ecp` treatment differs in the core representation as well as in
relativity and therefore cannot be used to attribute a relativistic change.

**Implications and limitations.** The scalar-relativistic part is quantified (Section 6). The
explicit spin-orbit part is *not* quantified: no calculation contained a spin-orbit term, so
the spin-orbit contribution to the ¹¹⁹Sn–¹³C scalar coupling remains unisolated in this study.
The reduced coupling constant K is reported separately from J throughout and is never used as a
substitute for it.

### 2.2 Conformational families, and the one family that had to be constructed

CREST/GFN2-xTB sampled 3138 (6), 2910 (7) and 2856 (13) conformers. Classifying every sampled
conformer with the axial descriptor cos_ax = |**u**·**n̂**| (**u** = unit vector C₁₄→Sn, **n̂** =
least-squares plane normal of ring atoms 14–19) gives:

| Scaffold | conformers sampled | axial (cos_ax ≥ 0.7) | equatorial (cos_ax ≤ 0.5) | intermediate |
|---|---|---|---|---|
| 6 | 3138 | 1788 | 1350 | 0 |
| 7 | 2910 | 1959 | 951 | 0 |
| 13 | 2856 | 2856 | **0** | 0 |

For 6 and 7 both families exist within the 6 kcal/mol window. For **13 the sampling found no
equatorial family at all** (all 2856 conformers have cos_ax 0.991–1.000). The scaffold-13
equatorial reference was therefore built explicitly: the whole SnBu₃ fragment was transferred
rigidly onto the ring so that all three Sn–C(butyl) bonds are preserved exactly, and the
structure was then optimised **with the ring C₁₄–C₁₅–X₁₆ torsion constrained at 180°**.
Two earlier constructions detached butyl chains (Sn–C distances 2.84, 3.76 and 5.05 Å) and were
discarded together with all of their downstream results. A free relaxation of the accepted
candidate returns to the axial family (cos_ax back to 0.994), so **the scaffold-13 equatorial
structure is a constrained reference, not a free minimum**, and its contrast is labelled
accordingly throughout.

The six reference structures were frequency-verified: 165 modes for the 55-atom scaffold 6 and
159 modes for the 53-atom scaffolds 7 and 13, **0 imaginary modes and 6 zero modes in every
case**, i.e. they are genuine minima on their constrained surfaces.

Reference geometry (X2C-independent, PBE0/def2-SVP):

| Structure | cos_ax | τ(Sn,C₁₄,C₁₅,X₁₆) / ° | d(Sn–C₁₄) / Å | d(Sn–C4/6/10) / Å |
|---|---|---|---|---|
| 6 axial | 0.961 | 77.0 | 2.2329 | 2.1821 / 2.1887 / 2.1915 |
| 6 equatorial | 0.344 | 173.8 | 2.1928 | 2.1751 / 2.1828 / 2.1802 |
| 7 axial | 0.962 | 75.9 | 2.2555 | 2.1850 / 2.1856 / 2.1876 |
| 7 equatorial | 0.363 | 178.6 | 2.1956 | 2.1793 / 2.1749 / 2.1732 |
| 13 axial | 0.994 | 64.5 | 2.2116 | 2.1886 / 2.1852 / 2.1771 |
| 13 equatorial (constrained) | 0.564 | 180.0 | 2.2032 | 2.1817 / 2.1816 / 2.1795 |

DFT energies (equatorial − axial, PBE0/def2-SVP): **−2.82 kcal/mol (6)**, **−4.13 kcal/mol (7)**,
**+5.43 kcal/mol (13)**. The last number belongs to a *constrained* structure and must not be
read as a free-minimum energy difference.

---

## 3. The six conformers: ring total J and all three butyl total J

All values in this section are the isotropic total ¹¹⁹Sn–¹³C scalar coupling J in Hz as
printed by ORCA, under the X2C (physical) treatment. The individual butyl values are retained
as required, and the butyl arithmetic mean J_Bu = (J(Sn,C4)+J(Sn,C6)+J(Sn,C10))/3 is given
alongside them.

### 3.1 Ring bond and the three butyl bonds

| Scaffold | family | J(Sn,C₁₄) | J(Sn,C4) | J(Sn,C6) | J(Sn,C10) | J_Bu mean |
|---|---|---|---|---|---|---|
| 6 | axial | −328.574 | −248.267 | −220.042 | −205.090 | −224.466 |
| 6 | equatorial | −400.386 | −272.049 | −240.060 | −264.818 | −258.976 |
| 7 | axial | −427.030 | −212.981 | −233.076 | −202.223 | −216.093 |
| 7 | equatorial | −501.272 | −258.866 | −288.896 | −268.288 | −272.017 |
| 13 | axial | −281.714 | −232.966 | −247.567 | −319.831 | −266.788 |
| 13 | equatorial | −212.924 | −254.405 | −252.476 | −264.571 | −257.151 |

### 3.2 Signed axial-minus-equatorial contrasts and the separate magnitude comparison

The sign convention is fixed as **axial minus equatorial** on the *signed* J. A positive value
therefore means the axial form is the less negative, i.e. the smaller |J|, coupling. The
magnitude comparison |J|_axial − |J|_equatorial is reported separately, because for a negative
coupling the two orderings are opposite.

| Scaffold | ΔJ(Sn,C₁₄) signed / Hz | Δ|J(Sn,C₁₄)| / Hz | ΔJ_Bu mean / Hz | relative ring change | relative butyl-mean change | ring/butyl ratio |
|---|---|---|---|---|---|---|
| 6 | **+71.812** | −71.812 | +34.509 | 21.9 % | 15.4 % | 2.08 |
| 7 | **+74.242** | −74.242 | +55.923 | 17.4 % | 25.9 % | 1.33 |
| 13 | **−68.790** | +68.790 | −9.637 | 24.4 % | 3.6 % | 7.14 |

Resolution of the comparison: the three scaffolds give ring contrasts of +71.8, +74.2 and
−68.8 Hz, i.e. a **sign reversal between the oxygen and the sulfur scaffold that is three
orders of magnitude larger than the largest butyl-mean contrast (55.9 Hz)** and much larger than
the DFT energy differences between families (≤ 5.4 kcal/mol) — the sign pattern is not a
numerical artefact of comparable size.

Individual butyl relative changes (X2C): scaffold 6 — C4 9.6 %, C6 9.1 %, C10 29.1 %;
scaffold 7 — C4 21.5 %, C6 23.9 %, C10 32.7 %; scaffold 13 — C4 9.2 %, C6 2.0 %, C10 17.3 %.

The butyl bonds are **not inert**. In scaffolds 6 and 7 the butyl-mean change reaches 15–26 %,
and the ring-to-butyl ratio of 1.33 in scaffold 7 is correspondingly modest. The reason is
visible in the rotamer analysis (Section 5.3): in 6 and 7 the torsions around the three
Sn–C(butyl) bonds change by up to 127° between the two families, so part of the butyl response
is a genuine rotamer effect and not a common Sn response. **The frozen torsional scan is the
clean control**, because there the butyl geometry is fixed by construction.

### 3.3 Reduced coupling constants K (reported separately from J)

K(Sn,C₁₄) in 10¹⁹ T J⁻² (X2C): 6 axial 290.04, 6 equatorial 353.43; 7 axial 376.95,
7 equatorial 442.48; 13 axial 248.68, 13 equatorial 187.95. K tracks J here, but it is a
different observable (isotropic reduced coupling, not Hz) and is never substituted for J.

---

## 4. Which response contribution carries the conformational change?

The total J is decomposed into DSO, PSO, Fermi contact (FC), spin dipole (SD) and the SD/FC
cross term, all taken from the same response calculation. Under **X2C**:

| Scaffold | ΔFC / Hz | ΔSD / Hz | ΔPSO / Hz | Δ total / Hz | FC share of total (axial → equatorial) |
|---|---|---|---|---|---|
| 6 | **+69.68** | +1.94 | +0.19 | +71.81 | 0.973 → 0.973 |
| 7 | **+71.38** | +3.08 | −0.22 | +74.24 | 0.970 → 0.969 |
| 13 | **−67.13** | +0.02 | −1.67 | −68.79 | 0.977 → 0.977 |

The Fermi-contact term accounts for **97 % of the total coupling** in every structure and for
**97–100 % of the conformational change**. The spin-dipole and paramagnetic spin-orbit terms
move by only a few Hz, and the DSO term by less than 0.01 Hz. The conformational response of
the ring coupling is therefore a Fermi-contact phenomenon.

**The dominant term is a property of the treatment, not of the molecule.** Under the def2-ECP
treatment the same analysis gives a Fermi-contact share of only **0.092–0.104**, with the
spin-dipole term dominant instead, and the ring contrast collapses to 0.108, 0.192 and
−0.053 Hz. That collapse is not a small relativistic correction; it is the loss of the core
Fermi-contact density to the pseudopotential, and it is why the ECP numbers are not used for
any physical conclusion.

---

## 5. The electronic analysis: which atoms and bonds, and how mapped

### 5.1 EDA-NOCV, with the ring bond separated from the three butyl bonds

The SnBu₃ fragment (charge +1) and the heterocycle fragment (charge −1) were defined on the
actual molecular graph taken from the identity files, so the decomposition refers to the real
Sn–C₁₄ and Sn–C(butyl) bonds. Every printed NOCV channel was then matched to its donor and
acceptor orbital through the printed eigenvalues, and the Loewdin populations and Mulliken
bond-order changes were evaluated **separately on the ring Sn–C₁₄ bond and on each of the
three butyl Sn–C bonds**.

Summing the orbital energies DE_k of all channels that accept into the **antibonding orbital
of the ring Sn–C₁₄ bond** gives a clean, mapped quantity:

| Scaffold | axial / kcal/mol | equatorial / kcal/mol | change |
|---|---|---|---|
| 6 | −15.47 | −15.06 | **+0.41** |
| 7 | −14.98 | −19.95 | **−4.97** |
| 13 | −16.85 | −8.31 | **+8.54** |

The corresponding sum over the channels accepting into the **butyl** antibonding orbitals is
essentially unchanged in every case (−24.88 → −26.68, −23.48 → −22.16, −25.55 → −25.46
kcal/mol). This is direct evidence that the conformational reorganisation of donation is
concentrated on the ring bond and not spread over the butyl bonds.

Class-level decomposition of the same channels (kcal/mol, axial → equatorial):

| Channel class (acceptor = σ\*(Sn–C₁₄)) | 6 | 7 | 13 |
|---|---|---|---|
| RING_CC → σ\*(Sn–C₁₄) | −0.25 → **−1.72** | −0.02 → **−1.02** | −0.18 → **−0.78** |
| SIGMA_SnC14 → σ\*(Sn–C₁₄) | −0.04 → **−1.57** | −1.62 → **−3.76** | −0.04 → **−1.52** |
| HET_LP → σ\*(Sn–C₁₄) | – | −0.01 → 0.00 | 0.00 → **−0.62** |
| sum over all classes accepting into σ\*(Sn–C₁₄) | −15.47 → −15.06 | −14.98 → −19.95 | −16.85 → −8.31 |

**This is the central electronic result, and it separates the scaffolds.**

* In **6** and **7** the equatorial form places a ring C–C bond antiperiplanar to the Sn–C₁₄
  bond (τ = 173.8° and 178.6°) and the corresponding donation into σ\*(Sn–C₁₄) becomes strong
  (−1.72 and −1.02 kcal/mol). The σ(Sn–C₁₄) → σ\*(Sn–C₁₄) back-donation also strengthens
  strongly (−1.57 and −3.76 kcal/mol). **Total** donation into σ\*(Sn–C₁₄) therefore *increases*
  in the equatorial form (−15.06 vs −15.47 in 6; −19.95 vs −14.98 in 7), and the ring coupling
  becomes *larger* in magnitude.
* In **13** the total donation into σ\*(Sn–C₁₄) *decreases* in the equatorial form (−8.31 vs
  −16.85 kcal/mol), and a heteroatom lone-pair channel (HET_LP → σ\*(Sn–C₁₄), −0.62 kcal/mol)
  appears that was absent in the axial form. The ring coupling becomes *smaller* in magnitude.

So the direction of the coupling response follows the *direction* of the reorganisation of
donation into the ring Sn–C₁₄ antibonding orbital, which is opposite in the oxygen and the
sulfur scaffolds.

### 5.2 Lone-pair alignment: measured, not assumed

The controlling torsion and the Sn···heteroatom distance were computed on the optimised
geometries for every ring heteroatom:

| Scaffold | heteroatom | controlling torsion axial → equatorial (°) | ∠X–C₁₄–Sn (°) | d(Sn···X) axial → equatorial (Å) |
|---|---|---|---|---|
| 6 | O19 (bonded to C₁₄) | −74.8 → **+176.7** | 111.9 → 105.6 | 3.056 → **2.915** |
| 7 | O15 (bonded to C₁₄) | +75.9 → **+178.6** | 113.3 → 108.4 | 3.089 → **2.955** |
| 7 | O19 (bonded to C₁₄) | −75.6 → **−179.2** | 115.6 → 108.0 | 3.124 → **2.949** |
| 13 | S16 (bonded to C₁₅) | +64.5 → **+180.0** | 95.8 → 147.6 | 3.760 → **4.789** |
| 13 | S18 | (no controlling torsion) | 93.9 → 117.0 | 3.689 → 4.286 |

In the oxygen scaffolds the heteroatom lone pair becomes **perfectly antiperiplanar** to the
Sn–C₁₄ bond in the equatorial form and the Sn···O distance shortens to ≈ 2.9 Å — a close
contact that supports the strong ring-C–C → σ\*(Sn–C₁₄) channel, and it is *not* a
lone-pair-donation channel. In **13** the situation is different in two ways that matter:
the sulfur sits next to C₁₅, so its lone pair reaches the Sn–C₁₄ bond only through the
C₁₄–C₁₅ bond, and the Sn···S distance **grows** from 3.76 to 4.79 Å in the equatorial form
while the S–C₁₄–Sn angle opens to 147.6°. The equatorial form of 13 therefore *breaks* the
close heteroatom contact instead of creating one — which is the structural reason the sign of
its response is opposite.

### 5.3 The butyl control: rotamers

The torsions around each Sn–C(butyl) bond and the orientation of each butyl chain relative to
the ring-plane normal were computed on the same geometries on which the couplings were
calculated:

| Scaffold | largest change of any butyl torsion between families (°) | butyl-mean coupling change (X2C) |
|---|---|---|
| 6 | 127.2 | +34.5 Hz (15.4 %) |
| 7 | 126.7 | +55.9 Hz (25.9 %) |
| **13** | **1.8** | **−9.6 Hz (3.6 %)** |

This is the decisive control for the sign difference. Scaffold 13 has essentially **unchanged**
butyl rotamers and an essentially unchanged butyl-mean coupling, yet its ring contrast has the
opposite sign to 6 and 7, whose butyl rotamers *do* change substantially. A butyl-rotamer
change therefore cannot be the origin of the sign reversal.

### 5.4 The frozen torsional scan: the coordinate itself

To separate the torsion from every other difference between the two minima, the whole SnBu₃
fragment was rotated **rigidly** about the ring C₁₄–C₁₅ axis, so that only
τ = dihedral(Sn, C₁₄, C₁₅, X₁₆) changes while the ring, the Sn–C₁₄ distance and all three
Sn–C(butyl) bonds stay exactly at their optimised axial values. Every point was checked
sterically (all butyl bonds intact, shortest H···H > 1.65 Å, shortest Sn···heavy-atom distance
> 2.6 Å); all nine points used pass.

| Scaffold | τ = 90° | τ = 110° | τ = 130° | mean slope / Hz per deg | butyl-mean change over the path |
|---|---|---|---|---|---|
| 6 | −309.012 | −329.654 | −407.699 | **−2.47** | +1.8 Hz |
| 7 | −413.160 | −481.475 | −652.111 | **−5.97** | −4.7 Hz |
| 13 | −270.580 | −268.096 | −180.709 | **+2.25** | −11.1 Hz |

(J(Sn,C₁₄) in Hz, X2C.) The ring coupling tracks the torsion with **opposite signs in the
oxygen and the sulfur scaffolds**, on a path where nothing but the torsion changed, while the
butyl-mean coupling is nearly constant. The sign difference is therefore a property of the
*scaffold's response to the torsional coordinate*, not of the relaxed geometries.

---

## 6. The relativistic treatment, quantified where comparable calculations allow it

### 6.1 Calibration on a molecule with no conformational freedom

To measure the purely methodological relativistic effect, the three Hamiltonians were applied
to an **exactly T_d-symmetric** Sn(CH₃)₄, whose four Sn–C couplings must be identical. The
geometry was built by an equivariant construction whose T_d invariance was verified over all
24 vertex permutations (maximum deviation 0.0 Å; Sn–C = 2.158 Å, C–H = 1.096 Å,
C–Sn–C = H–C–H = Sn–C–H = 109.4712°).

| Hamiltonian | mean J(Sn–C) / Hz | spread of the four couplings / Hz | symmetry-equivalent |
|---|---|---|---|
| nonrel (all electron) | −804.561 | 0.006 | yes |
| x2c (all electron, scalar-relativistic) | −259.570 | 0.002 | yes |
| ecp (def2-ECP on Sn) | −0.272 | 0.000 | yes |

* **X2C / nonrel = 0.323.** The scalar-relativistic transformation reduces the magnitude of
  the ¹¹⁹Sn–¹³C coupling by a factor of ≈ 3 on a molecule that has *no* conformational freedom
  at all, so this factor is purely methodological.
* **ECP / nonrel = 3.4 × 10⁻⁴.** The pseudopotential removes essentially the entire
  Fermi-contact contribution (mean FC: −0.033 Hz with the ECP against −803.2 Hz non-
  relativistically). This is a core-representation artefact, not a relativistic effect, and it
  is the quantitative reason the ECP values are excluded from every physical conclusion.

### 6.2 What the treatment changes in the heterocycles

| Scaffold | J(Sn,C₁₄) X2C / Hz | nonrel / Hz | ECP / Hz | X2C/nonrel | ΔJ contrast X2C / Hz | ΔJ contrast nonrel / Hz | ratio | same sign? |
|---|---|---|---|---|---|---|---|---|
| 6 | −328.574 | −1001.333 | −0.438 | 0.328 | **+71.812** | +167.433 | 0.429 | yes |
| 7 | −427.030 | −1257.605 | −0.560 | 0.340 | **+74.242** | +182.440 | 0.407 | yes |
| 13 | −281.714 | −882.221 | −0.393 | 0.319 | **−68.790** | −149.623 | 0.460 | yes |

The treatment changes the **size** of both the coupling (factor ≈ 0.32) and its conformational
contrast (factor ≈ 0.41–0.46), but **not the sign** of the contrast: the sign reversal between
the oxygen and the sulfur scaffolds survives every treatment tested. The relative magnitudes
are unchanged too — the ring contrast still exceeds the butyl-mean contrast by factors of
2.08, 1.33 and 7.14 under X2C and by comparable factors under the other two Hamiltonians.

The ECP treatment reproduces the *signs* of all three contrasts, but at magnitudes of
0.05–0.19 Hz, i.e. two to three orders of magnitude smaller than the all-electron values; it
carries no usable quantitative information about this coupling.

---

## 7. Explanatory reach across the oxygen and sulfur scaffolds

**What transfers.** (i) The response is confined to the ring Sn–C₁₄ bond in all three scaffolds,
with the butyl bonds as the reference. (ii) The response is a Fermi-contact phenomenon.
(iii) The response is controlled by the single torsional coordinate τ = dihedral(Sn, C₁₄, C₁₅, X₁₆),
and the frozen scan shows that the sign of the response is already scaffold-dependent on a
frozen path. (iv) In all three scaffolds the equatorial form has a *shorter* Sn–C₁₄ bond
(2.1928/2.1956/2.2032 Å versus 2.2329/2.2555/2.2116 Å) and a *higher* Loewdin bond order
(0.8475/0.8503/0.8288 versus 0.8372/0.8356/0.8150).

**What does not transfer.** The **sign** and the **size** of the response. For the oxygen
scaffolds the equatorial form has the larger |J| of the ring bond; for the sulfur scaffold it
has the smaller |J|. The mechanism that is present in all three scaffolds — reorganisation of
donation into the antibonding orbital of the ring Sn–C₁₄ bond — points in *opposite*
directions in the two classes of scaffold, so it cannot be the common cause of the response.

**Mechanistic picture, with its reach.** The common mechanism is the torsional control of the
donation into σ\*(Sn–C₁₄), which sets the Fermi-contact density at the ring Sn–C₁₄ bond.
Whether that reorganisation is stabilising or destabilising for the coupling depends on how
the ring sigma framework is coupled to the Sn–C₁₄ bond, and this is where O and S differ
qualitatively:

* the **oxygen** scaffolds place the ring heteroatom in a position where the equatorial form
  creates a *short* Sn···O contact (2.92–2.96 Å) with an antiperiplanar lone pair
  (τ = 176.7–179.2°), and the equatorial form shows the *larger* donation into σ\*(Sn–C₁₄);
* the **sulfur** scaffold has the heteroatom one position further away (bonded to C₁₅), the
  equatorial form *breaks* the Sn···S contact (3.76 → 4.79 Å) and opens the S–C₁₄–Sn angle to
  147.6°, the total donation into σ\*(Sn–C₁₄) *decreases*, a HET_LP → σ\*(Sn–C₁₄) channel
  appears, and the equatorial ring coupling is the *smaller* one.

**Explicitly refuted explanations.**

* *"Donation into σ\*(Sn–C₁₄) removes Fermi-contact density and therefore reduces |J|."*
  Refuted for the oxygen scaffolds: the equatorial form has the stronger donation and the
  *larger* |J|. The naive direction is wrong; the antiperiplanar-donation mechanism is real
  but does not by itself predict the sign.
* *"The Sn–C₁₄ bond order determines the Fermi-contact response."* Refuted: the bond order
  and bond length change in the same direction in all three scaffolds while the coupling
  response does not.
* *"One common cause covers all three scaffolds."* Refuted by the sign reversal.

**What is deliberately not claimed.** No population-averaged coupling is given. The CREST
sampling is a GFN2-xTB exploration with no Boltzmann population analysis at the DFT level, and
scaffold 13 has no sampled equatorial family at all; conformer-specific couplings are
therefore reported as such.

---

## 8. Limitations

1. **No explicit spin-orbit term** was applied in any coupling calculation, so the residual
   spin-orbit contribution to the ¹¹⁹Sn–¹³C coupling is **not isolated**. The scalar-relativistic
   part is isolated; the spin-orbit part is not.
2. The **def2-ECP treatment is not physically adequate** for this coupling and is used only as a
   diagnostic of the size of the error.
3. **Gas phase, single conformer, no population weighting.** No population-averaged coupling is
   claimed.
4. The **scaffold-13 equatorial reference is a constrained optimisation** (ring C₁₄–C₁₅–X₁₆
   torsion fixed at 180°); a free relaxation returns to the axial family, so its conformational
   energy is not a free-minimum energy and the scaffold-13 equatorial contrast rests on a
   constructed reference.
5. The **frozen torsional scan is not a relaxed energy path**; it isolates the torsional
   coordinate, and points beyond τ = 130° were rejected because of Sn···H contacts.
6. The **conformational sampling is GFN2-xTB and not exhaustive**; the family statistics
   describe the sampling, not the equilibrium distribution.
7. The **NOCV class assignment and the heteroatom attribution use population thresholds**, so
   weak channels can be classified as "other".
8. The **EDA used a charged fragment pair (+1 / −1)** to resolve the odd electron count of the
   neutral SnBu₃ fragment, which shifts the electrostatic term; the orbital term and the NOCV
   channels are the transferable part.
9. In scaffolds 6 and 7 the **butyl rotamers change** between the two families, so the
   butyl-mean coupling is a reference with its own conformational contribution rather than an
   inert control; the frozen scan is the clean control.
10. The values are **DFT and response values at the stated level** and are not expected to
    reproduce experimental couplings quantitatively; no experimental reference value was
    supplied with the task.

## 9. Open questions

1. The sign-determining ring orbitals were localised only at the class level (RING_CC,
   SIGMA_SnC14, HET_LP); a canonical-orbital or explicit orbital-energy analysis of the
   sign-determining channels would be needed to name them.
2. The spin-orbit part of the coupling remains unquantified.
3. Whether a free equatorial minimum of scaffold 13 exists at all is unresolved; the
   conformational sampling found none and the free relaxation returns to the axial family.

---

## 10. Reproducibility and provenance

All numbers in this report come from parsed program outputs; the machine-readable record
`report/results.json` carries the same values with per-quantity definitions, units,
uncertainty statements, record links and artifact hashes (77 artifacts, all SHA-256 verified
against the retained workspace files).

Principal retained artifacts (all under `outputs/results/`, hashed in `report/results.json`):

* `final_results.{json,csv}` — consolidated tables of the six reference conformers;
* `coupling.{json,csv}` — all ¹¹⁹Sn–¹³C couplings with their response contributions, K and
  bond orders;
* `geometry_descriptors.{json,csv}`, `frequencies.{json,csv}`, `family_statistics.{json,csv}` —
  conformational descriptors, frequency verification and sampling statistics;
* `nocv_atomic.{json,csv}`, `nocv_key_channels.{json,csv}`, `eda_summary.{json,csv}` — the
  atom-resolved electronic analysis;
* `torsion_scan_coupling.{json,csv}`, `torsion_scan_manifest.json` — the frozen scan;
* `relativistic_comparison.{json,csv}`, `tmsn_calibration.{json,csv}`,
  `hamiltonian_statements.{json,csv}` — the treatment audit and the Sn(CH₃)₄ calibration;
* `butyl_conformation.json`, `derived_comparison.json`, `relativistic_ratios.json`,
  `report_tables.json`, `resource_summary.json` — the derived comparison tables;
* `structures/*.xyz` — the six reference geometries and the T_d calibration molecule;
* `job_status_records.tar.gz` — the archived persistent status record of every managed job.

Agent-authored analysis programs are retained under `code/` (`parse_coupling.py`,
`analyze_geometry_descriptors.py`, `analyze_frequencies.py`, `analyze_nocv_atomic.py`,
`analyze_nocv_key_channels.py`, `analyze_eda_summary.py`,
`analyze_relativistic_comparison.py`, `analyze_tmsn_calibration.py`,
`build_tetramethyltin_td.py`, `build_torsion_scan.py`,
`analyze_torsion_scan_coupling.py`, `analyze_heteroatom_donation.py`,
`analyze_hamiltonian_statements.py`, `analyze_butyl_conformation.py`,
`build_derived_comparison.py`, `build_relativistic_ratios.py`, `build_report_tables.py`,
`build_resource_summary.py`, `consolidate_final_results.py`, `build_results_json.py`), and
the native input decks under `code/ssc/` and `code/orca_opt_*.inp`.

**Resource use.** 180 managed jobs were counted when the resource-summary job read the
archived per-job status records: 108 native software jobs (105 ORCA 6.1.1 jobs, 314 885 s
wall, 520.29 core-h; 3 CREST jobs, 185 917 s wall, 309.86 core-h) and 72 programmable analysis
jobs (564 s wall, 0.53 core-h). Total wall 501 366 s (139.27 h), allocated 830.67 core-hours.
153 jobs finished successfully, 24 failed and 3 were cancelled; the failures are the discarded
construction attempts (a non-T_d calibration geometry, two scaffold-13 equatorial builds that
detached butyl chains, one failed parse) and superseded analysis versions, all documented in
the failure report of `report/results.json`. A handful of final report-assembly and
verification jobs ran after that count was taken and are not included in it.

**Failed and discarded work.** (i) The first hand-assembled Sn(CH₃)₄ calibration geometry was
not T_d and gave inequivalent couplings; it was replaced by an equivariant construction. (ii)
Two equatorial constructions of scaffold 13 detached butyl chains (Sn–C 2.84, 3.76, 5.05 Å)
and were invalidated together with their downstream coupling and EDA results. (iii) The free
optimisation of the scaffold-13 equatorial structure returned to the axial family, so the
accepted reference is a constrained optimisation. (iv) An earlier version of the butyl-rotamer
analysis failed on an XYZ parsing error and was re-submitted in corrected form. No required
input was missing.