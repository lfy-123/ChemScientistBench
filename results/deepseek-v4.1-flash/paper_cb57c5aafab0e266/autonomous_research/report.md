# Molecular origin of the three distinct optical responses of probe P

**Question.** What molecular chemical and electronic changes account for probe P's distinct
responses to bisulfite, hydrogen peroxide and increasing viscosity, and how far does a common
molecular explanation reach across the three?

**Short answer.** Probe P is a donor–bridge–acceptor (D–B–A) styrylquinolinium dye whose lowest
excited state is an intramolecular donor→acceptor charge-transfer (CT) state at **669.5 nm**
(1.852 eV, *f* = 0.43) and whose strongest absorption is a separate band at **529.1 nm**
(2.343 eV, *f* = 1.17). The three responses are three different ways of changing how well that
D→A CT survives, and they are distinguishable because the energy of the *lowest optically bright*
state moves by hundreds of meV:

| response | species | lowest bright state (*f* ≥ 0.05) | strongest visible band | dominant change |
|---|---|---|---|---|
| viscosity | intact cation, torsional ensemble | **1.852 eV** (669.5 nm), *f* = 0.43 | 529.1 nm, *f* = 1.17 | no chemical change; torsional restriction removes dark twisted conformers and restores the planar CT state |
| H₂O₂ | diarylamine *N*-oxide (best of three tested) | **2.196 eV** (564.6 nm), *f* = 1.02 | 564.4 nm, *f* = 1.03 | donor disabled; S1 becomes core-localised (CT 30 % → 2.7 %) and the CT states move up to 478/442 nm |
| bisulfite | β-sulfonate Michael adduct (zwitterion) | **2.878 eV** (430.8 nm), *f* = 0.85 | 430.4 nm, *f* = 0.85 | D–B–A conjugation severed at the styryl C=C; the bright state becomes a core π–π\* and the CT survives only as a weak far-red state (718.7 nm, *f* = 0.042) |

Ordering the lowest bright state by energy, 2.878 eV (adduct) > 2.196 eV (*N*-oxide) >
1.852 eV (parent CT), reproduces the observed channel ordering green < orange < red. Because
emission was not computed, this is an argument about *which state should emit and in what order*,
not a prediction of emission wavelengths (§9).

The common explanation is therefore *one descriptor pair* — the energy of the lowest optically
accessible state and its donor→acceptor CT weight — but it operates through **two covalent
ground-state chemistries and one purely conformational effect**. That is how far it reaches, and
where it stops: it explains the *direction* of all three channel shifts and the identity of the
species, but it does not give emission energies (no excited-state geometries or yields were
computed), it does not by itself prove which H₂O₂ product forms, and it does not give a viscosity
law.

![Broadened absorption envelopes](images/envelopes.png)

*Figure 1.* Identically broadened absorption envelopes (Gaussian, FWHM = 0.30 eV) from the
tabulated B3LYP/def2-SVP vertical excitations. Grey band = the specified 400–750 nm comparison
window. Left: parent, the bisulfite β-adduct, the deboronated phenol and the *N*-oxide. Right:
connectivity controls (α-sulfonate, enol-ether epoxide) and the 90°-twisted conformer. Rendered
by job `job_c0d5a4c954e345d1a7a4641ac16728f5` from `states_all.csv` only, with no quantum
chemistry re-run.

---

## 1. What is computed, and under what definitions

### 1.1 Species and charge states

The starting probe (`data/molecules.json`, mapped SMILES, E/trans linker) is a singly charged
N-benzyl-4-styrylquinolinium with a diphenylamino donor at C4 of the tricyclic core, a
B(pin) group on the *N*-benzyl phenyl ring, and Br⁻ as counterion. All species were built by
exact graph edits on that mapped SMILES, preserving every atom-map label and the E linker
stereochemistry wherever the C=C survives (job `job_44a9eb9e27c74b82805fece40ce8c683`):

| species | formula | charge | edit |
|---|---|---|---|
| `P_cation` | C₅₅H₅₀BN₂O₃⁺ | +1 | intact dye cation; Br⁻ removed as spectator |
| `P_SO3_beta` | C₅₅H₅₁BN₂O₆S | 0 | HSO₃⁻ Michael addition: SO₃⁻ on C34 (β), H on C35 (α); C34=C35 → single |
| `P_SO3_alpha` | C₅₅H₅₁BN₂O₆S | 0 | regioisomeric control: SO₃⁻ on C35, H on C34 |
| `P_phenol` | C₄₉H₃₉N₂O₂⁺ | +1 | H₂O₂ deboronation: aryl–B(pin) → aryl–OH |
| `P_Noxide` | C₅₅H₅₀BN₂O₄⁺ | +1 | H₂O₂ *N*-oxidation of the diarylamine (N⁺–O⁻) |
| `P_epoxide` | C₅₅H₅₀BN₂O₄⁺ | +1 | H₂O₂ epoxidation of the enol-ether C8=C11 |

Stoichiometry of the edits (formula arithmetic, no energies involved):

- bisulfite: C₅₅H₅₀BN₂O₃⁺ + HSO₃⁻ → C₅₅H₅₁BN₂O₆S (H +1, O +3, S +1, charge +1 − 1 = 0). The
  adduct is a **net-neutral zwitterion** (quinolinium⁺ / sulfonate⁻), so no counterion is needed.
- deboronation: C₅₅H₅₀BN₂O₃⁺ − C₆H₁₂BO₂ + O + H → C₄₉H₃₉N₂O₂⁺; the boron leaves with the
  pinacol-derived fragment, which is outside the chromophore.
- *N*-oxidation and epoxidation are both net "+O" (H₂O₂ → H₂O + O): C₅₅H₅₀BN₂O₃⁺ + O →
  C₅₅H₅₀BN₂O₄⁺. They are true isomers of one another.

The Br⁻ counterion is treated as a spectator and is **not** included in any electronic-structure
calculation. Justification: the chromophore charge is delocalised over the quinolinium ring, the
data imply no specific ion pair, and the bisulfite adduct is neutral. Solvation is a polarisable
continuum, CPCM(water), for every calculation. The experiments used pH 7.4 PBS with 50 % DMSO
(analytes) and PBS–glycerol (viscosity); water was chosen as the single common continuum because
it is the more polar, structure-determining component, and because using one continuum for all
species keeps the comparison internally consistent. The main cost of that choice is that a
polar continuum with a global hybrid over-stabilises CT states; this is why every conclusion
that depends on CT character was re-checked with range-separated CAM-B3LYP (§4.3).

### 1.2 The main band, defined once for everything

- Vertical excitation energies and oscillator strengths from TDA TD-DFT, 24 roots per species,
  singlets only, `etol`/`rtol` 1×10⁻⁵, TightSCF, CPCM(water).
- One broadening for every species: Gaussian, FWHM = 0.30 eV, σ = FWHM/(2√(2 ln 2)),
  ε(ν) = Σᵢ *f*ᵢ exp[−½((ν−Eᵢ)/σ)²].
- **Main band** = argmax of that envelope, reported twice: on 250–800 nm (lets a stronger
  out-of-window band win) and on the specified **400–750 nm** window. Both are tabulated side by
  side, so the effect of the window is explicit rather than hidden.
- λ/nm = 1239.841984 / E/eV. The short-wavelength window edge (400 nm) is 3.0996 eV; every
  species has **19–23 of its 24 roots at or above that energy** (highest root 4.03–5.54 eV), so
  the envelope is not truncated before the window boundary.
- S1 is reported separately and is emphatically **not** assumed to be the main band — for the
  parent it is not (§2).
- Spatial character is quantified from ORCA per-MO Mulliken fragment populations
  (`Print[P_FragPopMO_M]`) with an explicit three-fragment partition of the parent graph:
  **donor** = the diphenylamino group (maps 15–33), **core/bridge** = tricyclic core + styryl
  CH=CH (maps 1–14, 34, 35), **acceptor** = quinolinium + CH₂–C₆H₄–B(pin) (maps 36–61), with
  hydrogens and unlabelled new heavy atoms assigned to their nearest heavy atom. The CT weight
  used throughout is

  `ct(D→A) = (D_from·A_to + A_to·D_from)/100` in percent,

  i.e. the fraction of the transition density that moves one electron from the donor fragment to
  the acceptor fragment. It is zero for a pure local excitation and 100 for a pure CT.

All numbers quoted below are from the tabulated state list produced by
`job_73d44e06c3fb4000aad09713bad4214f` (`states_all.csv`) and the comparison table produced by
`job_3973cf1c3934496494958f498049abae` (`report/data/absorption_comparison.csv`).

---

## 2. The intact probe: two distinct bands, and S1 is not the main one

B3LYP/def2-SVP, TDA, CPCM(water), on the r2SCAN-3c/CPCM(water) minimum:

| state | λ / nm | E / eV | *f* | dominant configuration | from → to fragment (D/C/A %) | ct(D→A) |
|---|---|---|---|---|---|---|
| S1 | 669.5 | 1.8519 | 0.429 | 210a→211a (0.93) | 61.0/31.7/7.4 → 1.8/49.0/49.2 | 30.1 |
| S2 | **529.1** | 2.3434 | **1.174** | 209a→211a (0.88) | 35.5/50.9/13.6 → 1.8/49.0/49.2 | 17.7 |
| S3 | 416.7 | 2.9757 | 0.596 | 210a→212a (0.90) | 61.0/31.7/7.4 → 12.4/62.7/24.9 | 16.1 |
| S4 | 386.5 | 3.2077 | 0.044 | 209a→212a (0.77) | 35.5/50.9/13.6 → 12.4/62.7/24.9 | 10.5 |

The HOMO (210a) carries 61 % of its density on the diphenylamino donor and 32 % on the core; the
LUMO (211a) is delocalised over core (49 %) and acceptor (49 %) with essentially nothing on the
donor. S1 is therefore a genuine, but only moderately polar, D→A CT excitation. S2 puts a
different occupied orbital — already 51 % core-localised — into the same LUMO, giving a much
stronger but less CT-weighted band. The broadened envelope peaks at **529.1 nm** with
ε_max = 1.175, i.e. the main visible band is S2, 140 nm to the blue of S1, and S1 survives as a
weak low-energy shoulder (0.43 vs 1.17). This is the first concrete instance of the
"S1 ≠ main band" requirement, and it matters for the interpretation: the parent has *both* a
low-lying CT state and a stronger, less polar band.

Geometry of the intact probe (r2SCAN-3c/CPCM(water), `job_9b35c7666c904d8e960de910c0532776`):
the styryl bridge is planar and fully conjugated — C11–C34–C35–C36 = −176.76°, C8–C11–C34–C35 =
174.02°, C34=C35 = 1.3789 Å, C11–C34 = 1.4090 Å, C35–C36 = 1.4214 Å, C8=C11 = 1.3932 Å. The
donor is propeller-twisted (C4–C15–C18–N19 = 138.21°) yet still conjugates (61 % HOMO weight).
**The ground-state minimum is already the fully planar, fully conjugated structure.** That single
fact determines the whole viscosity interpretation in §5.

---

## 3. Bisulfite: saturating the bridge replaces the CT band with a core π–π\*

Michael addition of HSO₃⁻ at the β-carbon (C34) with the proton at C35 converts the styryl
C=C into a C–C single bond:

| bond / torsion | parent | β-adduct | α-adduct (control) |
|---|---|---|---|
| C34=C35 / Å | 1.3789 | **1.5614** | 1.5362 |
| C11–C34 / Å | 1.4090 | 1.4918 | 1.5062 |
| C35–C36 / Å | 1.4214 | 1.4971 | 1.4876 |
| C11–C34–C35–C36 / ° | −176.76 | 47.82 | −44.66 |
| C8–C11–C34–C35 / ° | 174.02 | −69.32 | −22.38 |

The bridge is now sp³ at both former vinyl carbons. The electronic consequence is a wholesale
reorganisation of the low-energy manifold:

| state | λ / nm | E / eV | *f* | dominant configuration | from → to fragment (D/C/A %) | ct(D→A) |
|---|---|---|---|---|---|---|
| S1 | 718.7 | 1.7252 | 0.042 | 231a→232a (0.96) | 37.8/60.1/2.1 → 0.0/6.4/93.5 | 35.3 |
| S2 | 568.6 | 2.1806 | 0.020 | 230a→232a (0.96) | 58.0/40.0/2.0 → 0.0/6.4/93.5 | **54.2** |
| S3 | **430.8** | 2.8775 | **0.850** | 231a→233a (0.95) | 37.8/60.1/2.1 → 23.7/74.1/2.2 | 1.3 |
| S5 | 400.8 | 3.0936 | 0.026 | 231a→234a (0.92) | 37.8/60.1/2.1 → 0.7/2.0/97.3 | 36.8 |

Three things change at once, and all three are informative:

1. **The intense visible band moves 529.1 → 430.4 nm** (+537 meV, +4334 cm⁻¹) and becomes a
   nearly pure core π–π\* (ct = 1.3 %, both orbitals ≥ 60 % core/bridge). This is the optical
   signature of a broken D–B–A path: the strong, delocalised 529 nm band cannot survive when the
   styryl bridge is sp³.
2. **The CT states do not vanish — they become weak and low-lying.** S2 at 568.6 nm has the
   highest CT weight in the whole study (54.2 %) but an oscillator strength of only 0.020, and S1
   at 718.7 nm is 35 % CT with *f* = 0.042. Physically these are through-bond/through-space
   donor→quinolinium transfers across a saturated bridge: strongly charge-separated, therefore
   weak and heavily solvation-shifted.
3. **The charge distribution follows.** Mulliken fragment charges (ground state) go from
   0.059/0.267/0.674 (D/core/A) in the parent to 0.009/−0.736/0.727 in the β-adduct, the
   −0.74 on the core being the sulfonate group itself (it is assigned to the core fragment
   because it is bonded to C34). The acceptor stays at +0.73, i.e. the quinolinium remains
   cationic: the zwitterion is best described as an anionic sulfonate tethered to a cationic dye.

**Regiochemistry.** The α-isomer (SO₃⁻ on C35, H on C34) gives the same qualitative physics —
main band at **403.3 nm** (0.723), low-lying weak CT states at 753.9 nm (*f* = 0.005, 35.6 %)
and 588.0 nm (*f* = 0.002, 55.3 %) — but split intensity (S3 413.3 nm *f* = 0.464 and S5 392.6 nm
*f* = 0.394, the latter 33 % CT) instead of one dominant 430 nm band. The *blue shift is
regioisomer-independent*; the band *shape* is not. At the r2SCAN-3c level the α-isomer is
7.0 kcal/mol lower in electronic energy (E = −3109.949964 vs −3109.938743 Ha), but no thermal
corrections or frequencies were computed, so this is not an abundance prediction. The optical
conclusion does not need it.

**What this means for the green channel.** The adduct's bright state has moved to 430 nm and its
lowest states are near-dark CT states. Emission from a state at ~2.88 eV would fall in the
green; emission from the near-dark 1.72/2.18 eV CT states would be weak and red. The data
(green channel enhanced) select the first alternative. This is a qualitative inference about
which state emits — no excited-state geometry, no fluorescence yield and no rate was computed,
and quantitative yields are explicitly out of scope — but the *absorption* evidence for a
bridge-saturated, blue-shifted, core-localised chromophore is direct.

---

## 4. Hydrogen peroxide: the boronate is a spectator; only donor oxidation red-shifts the band

### 4.1 Deboronation is electronically innocent

| species | S1 / nm (*f*) | main band / nm (ε_max) | strongest state |
|---|---|---|---|
| parent | 669.5 (0.429) | 529.1 (1.175) | S2 529.1 (1.174) |
| phenol | 666.7 (0.562) | **524.7 (1.338)** | S2 524.7 (1.338) |

Removing B(pin) and replacing it with OH shifts the main band by **+19.7 meV (+158 cm⁻¹)** and
leaves the higher bands essentially where they were: the parent's S3 (416.7 nm, *f* = 0.596,
HOMO→LUMO+1) reappears as the phenol's S4 (413.4 nm, *f* = 0.569, 180a→182a), and the parent's S4
(386.5 nm, *f* = 0.044) has a weak counterpart at 385.0 nm in the phenol. The one genuinely new
feature is a weak phenol-only state at 428.7 nm (*f* = 0.017) built from 178a, an orbital that is
98.6 % acceptor-localised — i.e. the extra intensity comes from the new C–OH substituent on the
benzyl phenyl, not from the chromophore.

The reason is structural: the B(pin) and its replacement OH sit on the phenyl ring of the
*N*-benzyl group, which is attached to the quinolinium nitrogen through a CH₂. That ring is not
part of the conjugated D–B–A path, and the acceptor-fragment weight of the LUMO hardly changes
(46.3 % in the phenol versus 49.2 % in the parent).

**This is a firm exclusion, and it is the most useful single result of the H₂O₂ branch:** the
classic boronate-deboronation mechanism cannot produce an orange channel from this probe. The
orange channel must come from oxidation somewhere else on the chromophore.

### 4.2 Two chromophore oxidation channels, and only one survives the optical test

| species | S1 / nm | *f*(S1) | ct(S1) % | main band / nm (ε_max) | visible-band *f* | comment |
|---|---|---|---|---|---|---|
| parent | 669.5 | 0.429 | 30.1 | 529.1 (1.175) | 1.17 | D→A CT lowest state |
| *N*-oxide | **564.6** | **1.024** | **2.7** | 564.4 (1.026) | 1.02 | S1 = main band, core-localised |
| enol-ether epoxide | 695.7 | 0.003 | **75.4** | 301.1 (0.966) | 0.62 (at 387.5 nm) | no visible band; a dark near-pure CT S1 |

- **N-oxide.** The diarylamine lone pair is used for the N–O bond, so the donor is switched off.
  S1 (564.6 nm) is now built from 214a, which is 74.8 % core / only 5.1 % donor, into 215a
  (51.3 % core / 47.0 % acceptor): ct falls from 30.1 % to **2.7 %**. The genuine CT states are
  pushed up and weakened — S2 477.7 nm (*f* = 0.205, 42.9 % CT, from a 91 %-donor orbital) and
  S3 442.4 nm (*f* = 0.0008, 47.0 % CT). The net effect on the main band is a **red shift of
  146.6 meV (35 nm)** with undiminished intensity, and the lowest state moves from 1.8519 to
  2.1961 eV.
- **Epoxide.** Epoxidising the enol-ether C8=C11 (C8–C11 lengthens 1.3932 → 1.4713 Å, the double
  bond is gone) destroys the visible chromophore: the envelope maximum collapses to 301.1 nm,
  and the only intensity inside the window is the tail of a 387.5 nm band (*f* = 0.620,
  ct = 2.9 %). S1 is a remarkably dark (f = 0.003) but almost pure CT state (75.4 %, from an
  89 %-donor orbital into an 84 %-acceptor orbital) at 695.7 nm. A molecule with no visible
  absorption cannot be the orange-emitting product.

**Conclusion for H₂O₂.** Of the three channels tested, only donor *N*-oxidation produces a
*strong* lowest transition displaced to the red of the parent's, which is the required
prerequisite for an orange channel; deboronation is excluded quantitatively, and enol-ether
epoxidation is excluded because it abolishes the visible band. There is also a general argument
that does not depend on which oxidation is chosen: *any* addition across the styryl C=C
saturates the bridge and must blue-shift (that is exactly what the bisulfite adduct does), so the
orange channel cannot be a bridge-addition product either. It must be a modification that raises
the CT state energy while keeping a strong local transition — i.e. donor disabling.

**Honest tension.** As isolated isomers, the epoxide is far lower in r2SCAN-3c electronic energy
than the *N*-oxide (−2560.566797 vs −2560.488165 Ha, 49 kcal/mol). Ground-state thermochemistry
therefore does not favour the species that matches the spectrum; the product distribution is a
question of reactivity/kinetics, which this study does not compute. The claim made here is
narrow and testable: *among the channels tested, only the N-oxide is spectroscopically
compatible with an orange channel.*

### 4.3 Functional-sensitivity check

Every discriminating quantity above is a CT-state energy, and a global hybrid with a polarisable
continuum over-stabilises exactly those states. The same decks were therefore re-run with
range-separated CAM-B3LYP (identical geometry, basis, TDA settings and fragment tags):

| species | state | B3LYP | CAM-B3LYP | ct % (B3LYP / CAM) |
|---|---|---|---|---|
| parent | S1 (CT) | 669.5 nm, *f* = 0.43 | 535.3 nm, *f* = 1.41 | 30.1 / 18.8 |
| parent | main band | 529.1 nm, *f* = 1.17 | 535.3 nm, *f* = 1.41 | 17.7 / 18.8 |
| β-adduct | S1 (weak CT) | 718.7 nm, *f* = 0.042 | 477.9 nm, *f* = 0.051 | 35.3 / 36.2 |
| β-adduct | main band | 430.4 nm, *f* = 0.85 | 367.2 nm, *f* = 0.92 | 1.3 / 1.2 |
| *N*-oxide | S1 (core) | 564.6 nm, *f* = 1.02 | 533.0 nm, *f* = 1.13 | 2.7 / 1.9 |
| 90° C11–C34 | dark S1 | 987.7 nm, *f* < 10⁻⁴ | 561.7 nm, *f* = 0.0003 | 29.1 / 30.5 |

The pattern is exactly the expected one: the states classified as charge-transfer (ct ≥ 29 %)
move to the blue by **+0.46 to +0.95 eV** (parent S1 +0.46, adduct S1 +0.87, twisted S1 +0.95),
whereas the low-CT bands move by −0.03 to +0.49 eV (parent main −0.03, *N*-oxide S1 +0.13,
adduct core π–π\* +0.49), and the CT *weights* change by at most 11 percentage points
(30.1 → 18.8 for the parent's S1; ≤ 1.5 points for the adduct, *N*-oxide and twisted cases).
Consequently the two conclusions that carry the argument — the adduct blue-shifts far more than any other species, and the *N*-oxide's
lowest state is not a donor→acceptor CT — hold under both functionals, whereas the absolute
position of a CT-dominated band does not and is quoted with that caveat. One consequence is worth
flagging: with CAM-B3LYP the β-adduct's main band (367.2 nm) falls *below* the 400 nm window edge,
so under that functional the adduct would have essentially no visible absorption at all — a
stronger, not weaker, version of the same conclusion.

---

## 5. Viscosity: a torsional-ensemble effect on an already-planar ground state

The ground-state minimum of the intact probe is planar and conjugated (§2). Viscosity therefore
cannot be explained by a change of equilibrium structure. What it can change is the *population
of torsional geometries* sampled about the two formally single bonds of the styryl bridge. To
test this without excited-state surfaces or trajectories, rigid single-point torsions were
applied to the r2SCAN-3c parent geometry by Rodrigues rotation about the bond axis (no
relaxation, job `job_792d3ba110e34b458d01fcf44d354dee`), followed by the same 24-root TDA
calculation:

| conformer | S1 / nm | *f*(S1) | main band / nm | main *f* | note |
|---|---|---|---|---|---|
| planar (0°) | 669.5 | 0.429 | 529.1 | 1.17 | bright CT S1 + strong band |
| 30° at C11–C34 | 680.4 | 0.418 | 550.1 | 0.92 | nearly unchanged |
| 60° at C11–C34 | 751.1 | 0.360 | 431.5 | 0.75 | S1 → 1.651 eV; band jumps to 431 nm |
| **90° at C11–C34** | **987.7** | **0.0000** | **430.0** | **0.93** | S1 → 1.255 eV, **forbidden**; bright state is a core π–π\* (ct 0.3 %) |
| 45° at C35–C36 | 687.4 | 0.400 | 543.6 | 1.08 | small |
| 60° at C35–C36 | 680.3 | 0.428 | 554.9 | 0.85 | small |
| 90° at C35–C36 | 756.1 | 0.278 | 330.8 (vis: 461.1) | 0.87 | intermediate |

The decisive entry is the 90° twist at C11–C34. There the conjugation between the core and the
styryl/quinolinium arm is broken by orthogonality, and the state ordering inverts in character:
S1 drops to 1.255 eV (987.7 nm) with an oscillator strength below 10⁻⁴, while the intensity moves
to a core-localised S3 at 430.1 nm (*f* = 0.925, ct = 0.3 %). The CT state has become a **dark,
low-energy trap**; the bright state has become a blue core π–π\*.

That is the static molecular account of the viscosity response:

- In fluid solution the probe samples a distribution of torsional angles; the more twisted
  members contribute dark, red-shifted CT states at 1.2–1.65 eV that absorb weakly and, being
  nearly forbidden, cannot radiate efficiently. They compete with and degrade the bright planar
  S1 at 1.852 eV.
- Raising the glycerol fraction restricts that torsional freedom, removing the dark low-energy
  conformers and leaving the planar, allowed 669.5 nm CT state as the emitting chromophore —
  i.e. a **red channel enhancement at essentially the parent's own S1 energy**, with no chemical
  change whatsoever.

Three points of honesty about this account:

1. It is a **static/Franck–Condon-type** argument built from rigid vertical excitations. It
   identifies *which conformers* are dark and *why*, and therefore the sign of the effect; it does
   **not** give the magnitude. Converting a torsional population into a viscosity-dependent
   intensity needs rotational diffusion, torsional barriers and lifetimes — a viscosity law and
   kinetics, explicitly outside the required scope.
2. The 90° points are rigid single-point constructions, not minima. They bound the accessible
   torsional space rather than describe a stable species; the 30° and 45–60° entries show that
   moderate distortion costs little, so the torsional distribution is broad, which is consistent
   with a smooth, continuous viscosity response rather than a two-state switch.
3. Because the same physical coordinate (the styryl torsion) also controls non-radiative decay,
   the viscosity response and the chemical responses are *not* independent: saturating the bridge
   with bisulfite removes the torsion altogether. A bisulfite-treated sample should therefore be
   much less viscosity-sensitive — a falsifiable prediction of this account that was not tested
   here.

---

## 6. How far one explanation reaches

**One descriptor pair accounts for all three responses.** In every case the observable tracks
(a) the energy of the lowest optically allowed excited state and (b) its donor→acceptor CT
weight:

| | lowest bright state (*f* ≥ 0.05) | its ct(D→A) | comment | main visible band |
|---|---|---|---|---|
| parent (and viscous medium) | S1, 1.852 eV / 669.5 nm, *f* = 0.43 | 30.1 % | S1 is itself the emitter: bright CT | 529.1 nm |
| + H₂O₂ (*N*-oxide) | S1, 2.196 eV / 564.6 nm, *f* = 1.02 | 2.7 % | S1 bright but core-localised | 564.4 nm |
| + HSO₃⁻ (β-adduct) | S3, 2.878 eV / 430.8 nm, *f* = 0.85 | 1.3 % | S1 (0.042) and S2 (0.020) are near-dark CT states **below** the bright state | 430.4 nm |

"Lowest bright state" here means the lowest state with *f* ≥ 0.05, stated explicitly because the
three species differ in kind: for the parent and the *N*-oxide that state is S1, whereas for the
bisulfite adduct S1 and S2 are near-dark and the emissive state can only be S3. The adduct
therefore has two dark CT states lying *below* its bright state, an arrangement that suppresses
rather than enhances red emission — consistent with the green channel being the one that turns on.

Read as a series, the progression is monotone and physically transparent: intact D–B–A gives a
low, strongly allowed CT state at 1.85 eV; disabling the donor removes the CT and lifts the
lowest allowed state to 2.20 eV while keeping it allowed (orange); severing the bridge leaves the
CT only as a weak, solvation-shifted state (718.7 nm, *f* = 0.042) and puts the intensity into a
core π–π\* at 2.88 eV (green). Viscosity does not change the species at all — it changes how much
of the dark, twisted part of the same CT manifold is populated, restoring the 1.85 eV state
(red).

Two shifts of opposite sign are worth stating numerically, because they are what makes the two
analyte responses separable: S1 moves **−0.127 eV** for the bisulfite adduct (1.852 → 1.725 eV,
*before* the intensity leaves it) and **+0.344 eV** for the *N*-oxide (1.852 → 2.196 eV). There is
no single reaction that does both, which is precisely why the two analytes cannot be merged into
one problem.

**Where the explanation stops.**

- It is **not one mechanism**. Bisulfite and H₂O₂ are two independent covalent ground-state
  chemistries on two different sites (bridge vs donor); viscosity is a conformational-ensemble
  effect with no connectivity change. Merging the analytes into a single reaction scheme would be
  wrong — they attack different parts of the molecule and move S1 in opposite directions
  (−0.127 eV for bisulfite, +0.344 eV for the *N*-oxide).
- It explains **absorption** quantitatively and **emission** only qualitatively (which state
  should emit, not at what wavelength or with what yield).
- It **does not identify** the H₂O₂ product: it excludes two candidates and finds one compatible
  one, against a ground-state thermochemistry that points elsewhere.
- It **does not quantify** the viscosity response.

---

## 7. Action sequence, software and settings

All numerical work ran as managed, observable jobs; no Python/R/Julia was launched through a
shell for fitting, parsing, plotting or calculation.

1. **Species construction** — RDKit ETKDGv3 embedding (random seed 0xC0FFEE) + MMFF (UFF
   fallback) pre-relaxation of six graph-edited species; atom-map labels preserved so the
   A1–A14 mapping and every fragment assignment can be traced. Job
   `job_44a9eb9e27c74b82805fece40ce8c683` (runtime `core`).
2. **Geometry optimisation** — predefined Action `optimize_geometry`, ORCA 6.1.1 backend,
   r2SCAN-3c composite method, `basis: auto`, CPCM(water), charge/multiplicity 1/1,
   `max_steps 200`, `optimization_convergence Normal`, 8 cores / 8000 MB per job. Six jobs;
   five converged (`*** OPTIMIZATION RUN DONE ***`, ORCA normal termination):
   `job_9b35c7666c904d8e960de910c0532776` (parent, −2485.378649 Ha),
   `job_a41f234906d24ee4bc130d1e9bac66d7` (β-adduct, −3109.938743 Ha),
   `job_d834507ff12c4c04b39ec96c7db49940` (α-adduct, −3109.949964 Ha),
   `job_5839292519ba4d37a97d80c2e0cb32a2` (epoxide, −2560.566797 Ha),
   `job_d07b5d337bef4b1ca5aef33df00dd194` (*N*-oxide, −2560.488165 Ha).
3. **TD-DFT** — native ORCA 6.1.1 (`submit_native_job`, `software_id: orca`, executable `orca`,
   argv `["input.inp"]`), deck `! B3LYP def2-SVP SP CPCM(water) TightSCF` with
   `%pal nprocs 8`, `%maxcore 3500`,
   `%tddft nroots 24, tda true, triplets false, etol 1e-5, rtol 1e-5, DoNTO true,
   NTOStates 1,2,3,4, NTOThresh 1e-3`, and
   `%output Print[P_FragPopMO_M] Print[P_FragCharges_M] Print[P_AtCharges_M] Print[P_Mayer]
   Print[P_Fragments] Print[P_Mulliken] Print[P_Loewdin]`. Fragments are declared inline in the
   coordinate block as `C(1|2|3) x y z`. Six species + six rigid torsions = 12 successful runs:
   `job_173cc02fe49e432a844f31aae0099f90` (parent), `job_d3f2f2939c3640ecbe9af08c279a74a2`
   (β), `job_dc2d0fedd34f47d9b43f405369355386` (α), `job_ab98733fad234c4eb97e2c3c7e9913f3`
   (phenol), `job_888b33ba57ab474a98152242ba845305` (N-oxide),
   `job_92231513cb314a0abeea04aee02700e6` (epoxide), `job_8df88a5a7f954d1abe09ca1370184e8d`
   (twist 90° C11–C34), `job_f5f98535a2ae4584a33285b4e30e8ce7` (twist 90° C35–C36),
   `job_700a4eccf9604de19a56dc1317d6b1a1` (30° C11–C34), `job_881a0d9bedb7438cac0f18269d81f9b8`
   (60° C11–C34), `job_4b47cb53b9194e74bc8f23b4b0272c75` (45° C35–C36),
   `job_4d1cd8d7b53f4032966a292599e77d31` (60° C35–C36). SCF energies for the six chemical
   species: parent −2482.606671, β −3106.710904, α −3106.719866, phenol −2147.605433,
   *N*-oxide −2557.619349, epoxide −2557.696700 Ha.
4. **Functional sensitivity** — identical decks with `CAM-B3LYP` for parent, β-adduct, *N*-oxide
   and the 90° C11–C34 twist: `job_2a867b4ea7b34cc383d4b46856b42316`,
   `job_ba67d67e7b2049d9bf48b07596e71e97`, `job_cdf98ad43937466eb2a18920a2e76f05`,
   `job_63c1cd1ea23b4541a15800b1e6ce61d7`.
5. **Parsing and envelope analysis** — managed analysis program `code/parse_tddft.py`
   (job `job_3c190597d60847d197b9b5ed60fef7d0`) reads the twelve ORCA stdouts plus the six
   optimised XYZ files and emits per-state tables, per-MO fragment populations, NTO occupations,
   fragment charges and geometry diagnostics; `code/final_analysis.py`
   (job `job_73d44e06c3fb4000aad09713bad4214f`) adds the CAM-B3LYP set, the CT descriptor, the
   envelope maxima and `states_all.csv`.
6. **Comparison table and figure** — `code/summary_table.py`
   (job `job_3973cf1c3934496494958f498049abae`) → `report/data/absorption_comparison.{csv,json}`;
   `code/make_figures.py` (job `job_c0d5a4c954e345d1a7a4641ac16728f5`) → `report/images/envelopes.png`.

**Temperature.** No temperature is given for the measured spectra, so none was imposed: all
reported quantities are 0 K vertical electronic energies and oscillator strengths with no
thermal or zero-point corrections, and no frequencies were computed. The experimental media are
approximated by CPCM(water) at the default ORCA cavity settings.

**Failed and abandoned attempts (kept for provenance).**
`job_2478219331b445e29303e330ea3c8d54` and `job_d715ed4706dd4ad4a9a23eaa82f3e0d8`
(`calculate_excited_states` with wB97X-3c) both died with `memory_limit_exceeded`
(60 000 MB and 20 000 MB ceilings); a smaller B3LYP pilot through the same Action
(`job_eb569da4af63424ab275cbc2b221d8`, 10 roots) succeeded and showed the approach was sound but
gave insufficient state coverage, which is why the production runs used authored 24-root native
decks. Five `prepare_*` jobs failed on a `KeyError` in an early fragment-tagging version before
the inline `C(n)` coordinate tags were adopted. `job_47a88a044b2e47bbb70074f0b012effb` crashed on
an empty state list caused by a parser regex bug. Most importantly,
`job_8c90590f7b5744579be0c26228e1426d` (phenol r2SCAN-3c optimisation) was **cancelled at
step 38** to conserve wall time; the phenol TD-DFT therefore uses the unconverged step-38 frame
(`outputs/phenol_last_frame.xyz`, energy −2150.078181 Ha vs −2150.047049 Ha at step 1). Its
C34=C35 = 1.3794 Å and C11–C34–C35–C36 = −178.06° are already parent-like, so the conclusion
that deboronation is electronically silent is robust, but the absolute energies and the exact
band position carry that caveat.

---

## 8. Resource use

56 managed jobs, 36 of them successful. By class: 16 native ORCA jobs (12 production TD-DFT runs
plus 4 CAM-B3LYP checks) all succeeded; 16 predefined-Action jobs of which 6 succeeded (5
r2SCAN-3c optimisations and the B3LYP pilot), 1 was cancelled (phenol optimisation), 2 failed on
memory limits (wB97X-3c) and 7 were rejected at input validation before running; 24 programmable
analysis jobs of which 14 succeeded and 10 failed early on input-contract or code defects and were
re-run. Total measured CPU time was **≈ 217.4 CPU-hours** (user + system, sampled host process
tree) with a peak single-process resident memory of ≈ 19 GB against a 34 GB per-job limit. The recorded process-group aggregate
for the largest ORCA runs (≈ 107 GB) is a sum over the 8 MPI ranks and their shared pages, so it
over-counts shared COW regions; those runs completed inside the enforced limit, whereas the two
wB97X-3c attempts were killed by the limiter at 60 GB and 20 GB. Wall-clock span 12:23–21:47 on
2026-11-30. Peak concurrency was six simultaneous ORCA jobs at eight MPI ranks each, i.e.
48 cores and 204 000 MB of declared reservation — exactly the 48-core / 204 800 MB per-task
envelope, which is why the six r2SCAN-3c optimisations and later six of the TD-DFT runs were
submitted as waves of six. No GPU was used.

---

## 9. Limitations

1. **Emission is not computed.** Only vertical absorption is; no excited-state optimisation,
   emission energy, Stokes shift, fluorescence yield or rate was obtained. Statements about
   "which state emits" are inferences from state ordering and oscillator strength, not
   calculations, and the observed green/orange/red *channels* are not converted into wavelengths.
2. **The H₂O₂ product is not identified.** Three channels were tested; two are excluded and one
   is compatible. The compatible one (*N*-oxide) is 49 kcal/mol above the excluded epoxide isomer
   in ground-state electronic energy, so the assignment rests on spectroscopy plus qualitative
   reactivity, not on thermochemistry or kinetics. A styryl-C=C epoxide was not built; the
   general bridge-saturation argument says it would blue-shift, but it was not computed.
3. **Single continuum, one geometry per species.** All species use CPCM(water) although the
   experiments used 50 % DMSO and PBS–glycerol; dielectric differences are not modelled, and no
   explicit solvent, counterion or ion pair is included. Each species has one conformer
   (r2SCAN-3c minimum) except the torsion series, which is rigid rather than relaxed.
4. **Global hybrid + TDA.** B3LYP with TDA over-stabilises CT states; CAM-B3LYP blue-shifts the
   strongly CT states by +0.46 to +0.95 eV, while the low-CT bands move by −0.03 to +0.49 eV, so
   *absolute* positions of CT-dominated features (e.g. the 718.7 nm S1 of the adduct, the
   695.7 nm S1 of the epoxide) are functional-dependent. All *relative* conclusions survive both
   functionals: the β-adduct's blue shift is +537 meV (B3LYP) and +1060 meV (CAM-B3LYP), and the
   *N*-oxide's shift relative to the parent's own main band is −147 meV (B3LYP) and −10 meV
   (CAM-B3LYP), the small CAM value following because both species' lowest band is then
   core-localised — which is the point.
5. **24 roots, no triplets, no spin–orbit or vibronic coupling.** Rydberg and higher-valence
   states above 5.5 eV are not covered; intensity borrowing and vibronic band shapes are not
   modelled, so the envelope is a comparison device, not a simulated spectrum.
6. **The phenol geometry is an unconverged continuation point** (§7).
7. **Fragment CT descriptor is a two-orbital, Mulliken-projected overlap measure.** It is
   defined only for the dominant configuration of each state and does not capture multi-reference
   CT or orbital relaxation; Mulliken partitioning is basis-set sensitive.
8. **The viscosity account is static.** Rotational diffusion, torsional barriers, lifetimes and
   any viscosity law are not addressed; only the sign of the effect and the identity of the dark
   conformers follow from the calculations.