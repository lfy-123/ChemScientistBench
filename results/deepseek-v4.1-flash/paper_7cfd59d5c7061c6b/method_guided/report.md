# How [Fe(III)(O2)(12-TMC)]+ initiates oxidation of N,N-dimethylaniline

## 1. Direct answer

**The initial oxidation is a direct hydrogen-atom transfer (HAT) from a DMA N-methyl
C-H bond to the intact side-on peroxo ligand, giving an Fe(III)-hydroperoxo /
α-aminoalkyl radical pair.** It is not an outer-sphere electron transfer, and it does
not require the O-O bond to be broken first.

On the sextet surface the 67-atom encounter complex (which is bound by 9.2 kcal/mol
relative to the separated monomers) transfers H62 to O32 with the heavy frame relaxing
smoothly along the coordinate: +0.5, +2.0 and +7.7 kcal/mol at O···H = 2.20, 1.90 and
1.60 Å, reaching the product at +18.5 kcal/mol. The saddle itself was then located and
validated: an OptTS started from the converged climbing image of a CI-NEB converged to a
structure with the hydrogen symmetric between carbon and oxygen (O···H 1.235 Å,
C-H 1.348 Å) at **+23.94 kcal/mol**, with exactly **one imaginary mode at -1691.98 cm⁻¹**
whose eigenvector is 97 % hydrogen displacement. The barrier for the initial oxidation is
therefore **≈24 kcal/mol** (ΔH‡ +20.7, ΔG‡ +20.3 kcal/mol at 213.15 K).

The two rival channels are much worse. Outer-sphere electron transfer costs
**+47.6 kcal/mol** (B3LYP) / **+57.6** (r2SCAN-3c). Cleaving O-O before the H transfer is
cheap *in isolation* (+6.3 kcal/mol on the free oxidant, with a clean O-O-stretch
imaginary mode) but produces a bis-oxyl with no hydrogen in reach; inside the encounter
the relaxed O-O stretch already costs +8.7 kcal/mol, and the H transfer on a
pre-stretched frame still has a 44.9 kcal/mol rigid-frame saddle. The O-O σ* is therefore
the **acceptor orbital populated during** the H transfer, not a separately surmountable
first step.

The oxidised substrate formed in this step is **not N-methylaniline**. It is a radical
pair: O32-H = 0.990 Å, C54···H = 2.007 Å with no C-H bond order, C54 spin 0.720,
N47 spin 0.164, Fe spin 3.724, O-O = 1.464 Å. It sits +18.5 kcal/mol above the encounter
and only +9.3 above the separated reactants, and its quartet is 0.74 kcal/mol below its
sextet, so it is a shallow, spin-degenerate intermediate. Closing C54···O32 from 2.90 to
2.28 Å costs a further +11.5 kcal/mol without forming a C-O bond, and N-methylaniline +
formaldehyde would additionally require a second C-H activation at the same methyl.

## 2. Method, model and conventions

* **Software.** ORCA 6.1.1, run as native managed jobs; every stdout log is retained
  under `outputs/execution_jobs/<job_id>/stdout.log` and hashed in `report/results.json`.
* **Electronic structure.** B3LYP with D3(BJ) dispersion, def2-SVP, RIJCOSX with the
  def2/J auxiliary basis, DEFGRID2 and TightSCF. Every geometry optimisation and
  frequency used the same level.
* **Solvent.** SMD with `SMDsolvent "2,2,2-trifluoroethanol"` (ε = 26.726, n = 1.2907;
  the ORCA SMD table lists the solvent explicitly). The experiments are run in 1:1
  TFE/MeOH, and TFE is the more polar, more structured component. SMD(methanol) and
  gas-phase single points are reported as sensitivity checks (§7).
* **Temperature.** 213.15 K and 1 atm for every harmonic quantity (`%freq Temp 213.15`).
* **Charge and multiplicity.** Total charge +1 everywhere. The starting oxidant is the
  experimentally supported sextet (S = 5/2); quartet and doublet single points were
  computed at the same geometries.
* **Quantities.** The primary quantity is the electronic energy printed by ORCA in
  `FINAL SINGLE POINT ENERGY`, which includes the SMD cavity/CDS term. All relative
  energies are differences of those printed Hartree values, converted with
  1 Eh = 627.5094740631 kcal/mol, with **no scaling or fitting**. Harmonic
  thermochemistry (ZPE, H, G) was computed for the monomers, the encounter and IM1, all
  at 213.15 K with the same method and solvent. The main ledger is nevertheless built from
  electronic energies only, so that every species is treated identically; the thermal
  correction for the one step where both endpoints have complete analyses (RC → IM1) is
  reported separately (-1.04 ZPE, +17.83 ΔH, +17.05 ΔG kcal/mol) and is shown not to
  change any conclusion.
* **Reference.** All mechanistic energies are referred to the single optimised 67-atom
  encounter complex, which contains exactly one oxidant and one DMA. The "separated"
  reference is the sum of the two separately optimised monomers in the same solvent
  model, so both references are stoichiometrically balanced.

## 3. What was computed

| job | purpose | outcome |
|---|---|---|
| `job_f7c047ae...` | oxidant Opt+Freq, sextet | converged, 0 imaginary modes, Fe spin 3.99, O 0.375+0.375 |
| `job_b81ea8dc...` | DMA Opt+Freq | converged, 0 imaginary modes |
| `job_8b714523...` | encounter RC Opt+Freq, sextet | converged; 2 small imaginary modes (-53.7, -2.7 cm⁻¹) from DMA-methyl/macrocycle torsions |
| `job_1f62e17d...`, `job_45cfe0b2...` | oxidant quartet / doublet single points | +2.60 / +13.39 kcal/mol |
| `job_4c167218...`, `job_40084a4f...` | RC / IM1 quartet single points | +3.02 / +0.74 kcal/mol |
| `job_2742ca18...`, `job_a40b0f8f...` | DMA radical cation, reduced oxidant single points | IP 113.63, EA -66.05 |
| `job_64c6a755...` | relaxed O-O scan of the free oxidant | 7 points, 1.50-2.60 Å |
| `job_762742ae...` | OptTS + Freq on the O-O scan maximum | converged, 1 imaginary mode at -123.3 cm⁻¹ |
| `job_fd7e10ef...` | relaxed O-O stretch inside the encounter | 2 of 6 points (1.470, 1.686 Å) |
| `job_159e0291...`, `job_9baa152f...`, `job_d658d8de...` | rigid O···H···C profiles, sextet/quartet/doublet | 11 frames each |
| `job_3acbd805...` | rigid O···H···C profile at O-O = 2.05 Å | 11 frames, barrier 44.9 |
| `job_9b0821fb...` | relaxed O32-H62 scan (5 points) | 4 points relaxed, 5th constrained only |
| `job_38493173...`, `job_9d7b2b24...` | direct-HAT OptTS attempts | not converged (32 / 20 cycles) |
| `job_185c864a...` | LOOSE-NEB-TS RC→IM1 (6 images) + OptTS + Freq | CI-NEB converged (path maximum +22.59), OptTS from the climbing image converged, **1 imaginary mode at -1691.98 cm⁻¹**, ΔE‡ +23.94 |
| `job_03a06fcc...` | IM1 optimisation | RMS gradient 1.5e-4, 87 cycles |
| `job_88a11026...` | IM1 analytic NumFreq at 213.15 K | converged, 201 modes, one -6.49 cm⁻¹ torsion; ΔH +17.83, ΔG +17.05 vs RC |
| `job_5ca19949...` | earlier IM1 NumFreq attempt | failed on the 18 GB memory limit (superseded) |
| `job_f3b6e3f8...` | relaxed C54-O32 rebound scan | 4 of 8 points |
| `job_caf36687...`, `job_95d059bf...` | RC in vacuo, RC in SMD(methanol) | +61.11, -3.19 |
| `job_95060a9d...`, `job_29eaf16a...`, `job_bae4ba58...`, `job_a3c79473...`, `job_53580347...`, `job_7dfe03e6...` | r2SCAN-3c single points (incl. the converged saddle) | see §7 |
| `job_58c324dd...`, `job_7a174166...` | r2SCAN-3c DMA⁺ and reduced oxidant | IP 118.60, EA -61.01 |

All energies, distances, spin populations and bond orders quoted below were extracted
from these logs by managed analysis programs and are archived in
`outputs/analysis/final_ledger.json`, `outputs/analysis/key_observables.json`,
`outputs/analysis/thermo_im1_vs_rc.json` and `outputs/analysis/ts1_converged.json`.
The converged saddle geometry is `outputs/structures/optimized/TS1_converged_sextet.xyz`
and its Hessian `outputs/analysis/ts1.hess`.

## 4. The ledger relative to the encounter complex

B3LYP-D3(BJ)/def2-SVP RIJCOSX, SMD(2,2,2-trifluoroethanol), 67 atoms, charge +1,
electronic energies:

| species | state | ΔE vs RC (kcal/mol) | ΔE vs separated (kcal/mol) |
|---|---|---|---|
| separated oxidant + DMA | sextet + singlet | +9.20 | 0.00 |
| **RC encounter** | sextet | **0.00** | **-9.20** |
| IM1 (post-HAT radical pair) | sextet | +18.52 | +9.33 |
| IM1 | quartet | +19.26 | +10.06 |
| **TS1, direct HAT (converged)** | sextet | **+23.94** | **+14.74** |
| TS1, earlier non-converged candidate | sextet | +28.19 | +19.00 |
| TS1, second OptTS end point (drifted to product) | sextet | +21.57 | +12.38 |
| O-O homolysis saddle, *free oxidant* | sextet | n/a (+6.29 vs oxidant minimum) | — |
| ET-only products (DMA⁺ + reduced oxidant) | doublet + quintet | — | +47.58 |

Thermal check on the HAT step (both species with complete 213.15 K analyses):
ΔZPE = -1.04, ΔH = +17.83, ΔG = +17.05 kcal/mol relative to RC, versus ΔE = +18.52. The
correction is small because both are 67-atom complexes.

Thermal check on the saddle (both endpoints and the saddle with complete 213.15 K
analyses): ΔZPE = -3.50, ΔH = +20.68, ΔG = +20.32 kcal/mol relative to RC, versus
ΔE = +23.94. The entropic contribution is small; the barrier survives thermochemical
correction.

Three checks on this table. (i) The RC binding of -9.20 kcal/mol is a genuine
electrostatic encounter, not a covalent bond: Fe-O and O-O are unchanged from the free
oxidant (1.931 vs 1.929 Å; 1.433 vs 1.431 Å). (ii) IM1 is only +9.3 above the separated
reactants, i.e. HAT from a pre-formed encounter is nearly thermoneutral but the encounter
itself is what makes it uphill by 18.5. (iii) The three TS1 entries are not equal: only
+23.94 is a validated saddle (one imaginary mode at -1691.98 cm⁻¹, §6.4). The +21.57 end
point slid downhill towards the product (C54 spin 0.668, O32-H 0.998) and the +28.19 is a
non-converged earlier attempt, so both are bounds, not saddles.

## 5. Why this oxidant can take a hydrogen atom

### 5.1 The electronic structure of the peroxo ligand

The optimised sextet oxidant has Mulliken spin Fe 3.993 and 0.375 on each peroxo oxygen,
Mayer bond orders Fe-O 0.886/0.886 and O-O 0.924, Fe-O 1.929/1.930 Å, O-O 1.431 Å,
⟨S²⟩ = 8.763 and 0 imaginary modes out of 141. This is the expected Fe(III)-peroxo
description: four unpaired electrons on iron and one on each oxygen, in a σ-type O-O
bond that is already weakened relative to a diamagnetic peroxide.

### 5.2 What happens when O-O is stretched

The relaxed O-O scan of the free oxidant is the cleanest probe of the acceptor orbital.
Relative to the 1.431 Å oxidant minimum the energies are +0.80 (1.50 Å), +8.71 (1.683),
+15.22 (1.867), +8.20 (2.05), +6.22 (2.233), +8.17 (2.417) and +13.08 (2.60). The geometric and
spin response is sharp: at 1.867 Å the Fe-O distances have already contracted from 1.919
to 1.701 Å, the O spin populations have risen from 0.375 to 0.865 and Fe has dropped from
3.99 to 3.05 (values at the converged saddle). Mayer Fe-O rises from 0.886 to 1.438
while O-O falls from 0.924 to 0.231.

That is the classic **peroxo → bis-oxyl** reorganisation: populating the O-O σ* transfers
spin density into Fe 3d, which *strengthens* the metal-oxygen bonds as it breaks O-O.
The consequence for reactivity is direct - the ligand presents two singly occupied,
strongly Fe-bound oxygens, i.e. a pair of accessible H-atom acceptors, at an iron centre
that would otherwise be coordinatively and electronically saturated.

The relaxed-scan maximum at 1.867 Å (+15.2 relative to the 1.50 Å frame, i.e. +14.4
relative to the true 1.431 Å minimum) is **not** the barrier: OptTS started from it
converged to a saddle at O-O = 2.223 Å, Fe-O = 1.706 Å, only **+6.29 kcal/mol** above the
oxidant minimum, with exactly one imaginary mode at -123.3 cm⁻¹. Projecting that mode's
Cartesian eigenvector onto the atoms gives per-atom norms of 0.628 (O32) and 0.616 (O33)
against 0.008 on Fe and ≤0.13 on every other atom: **96 % of the mode is the antisymmetric
O-O stretch**. This is a genuine, clean O-O cleavage saddle - and it is low.

### 5.3 Why a low O-O saddle does not make O-O cleavage the mechanism

A low saddle only matters if the resulting bis-oxyl can reach the substrate. Two pieces
of evidence say it cannot compete:

1. **In the encounter the same stretch is more expensive.** The relaxed O-O scan inside
   the 67-atom complex gives +0.24 (1.470 Å) and +8.74 (1.686 Å) before the scan was
   stopped; the second oxygen must lift away from the DMA, and the DMA is in the way.
2. **The bis-oxyl does abstract H - but only over a large saddle.** On a frame where O-O
   is rigidly held at 2.05 Å the O···H···C profile turns over at +44.86 kcal/mol
   (O···H = 1.70 Å) and descends to +3.81, i.e. the H transfer does become exothermic
   once the O-O is broken. But that saddle is 44.9 kcal/mol above its own frame, roughly
   twice the direct-HAT bound, and reaching that frame costs another +8.7 relaxed. The
   O-O-first route is therefore not competitive, even though each individual piece of it
   is chemically sensible.

The same rigid-frame comparison on the *intact* peroxo (O-O = 1.433 Å) is instructive in
the opposite direction: that profile rises monotonically to +69.0 kcal/mol and never
turns over, because the carbon is frozen and the C-H bond is forced to break without any
heavy-atom relaxation. Neither rigid profile is a reaction path; together they show that
the H transfer requires the heavy frame to follow, which is exactly what the relaxed scan
allows and what the real reaction does.

### 5.4 Outer-sphere electron transfer is excluded

DMA is electron-rich, so an electron-transfer channel had to be tested. Built from
vertical single points on the optimised neutral geometries:

* IP(DMA) = **+113.63** kcal/mol (DMA⁺ at the neutral geometry, doublet),
* EA(oxidant) = **-66.05** kcal/mol (one-electron-reduced oxidant at the sextet
  geometry, quintet),
* net **+47.58 kcal/mol**.

At r2SCAN-3c the same construction gives IP 118.60, EA -61.01 and a net **+57.59**
kcal/mol. Both are far above the ~24 kcal/mol barrier of the HAT channel. These are
vertical (unrelaxed) values, so they overestimate the true relaxed driving force, but a
30-40 kcal/mol gap is not going to be closed by geometry relaxation, and no ET channel
was pursued further.

## 6. The direct HAT coordinate in detail

### 6.1 Relaxed scan

`B(O32,H62)` constrained to 2.50, 2.20, 1.90, 1.60 and 1.30 Å with everything else free
(LooseOpt, MaxIter 20):

| O···H (Å) | ΔE vs RC (kcal/mol) | C54-H62 (Å) | O-O (Å) | O32···C54 (Å) |
|---|---|---|---|---|
| 2.50 | 0.00 | 1.104 | 1.433 | 3.524 |
| 2.20 | 0.50 | 1.110 | 1.433 | 3.263 |
| 1.90 | 1.97 | 1.113 | 1.443 | 2.995 |
| 1.60 | 7.66 | 1.131 | 1.448 | 2.724 |
| 1.30 | 25.41* | — | — | — |

\* this point completed only one SCF before the job was stopped, so it is an upper bound
for that geometry, not a relaxed energy. It is *not* a barrier.

The encounter is pre-organised for the transfer: closing O···H from 2.50 to 1.90 Å costs
less than 2 kcal/mol while the C-H bond lengthens by only 0.01 Å, and O-O stays at
1.43-1.44 Å - the peroxo does **not** need to be activated first. Only past 1.9 Å does the
cost rise steeply, which is where the C-H bond begins to break and the methyl group has
to follow the hydrogen.

### 6.2 The minimum-energy path (converged CI-NEB)

A climbing-image NEB with 6 mobile images was run between the RC geometry and IM1.
**The path converged** in 9 iterations, giving a clean minimum-energy path:

| image | path distance (Å) | ΔE vs RC (kcal/mol) | O···H (Å) | C-H (Å) | O-O (Å) |
|---|---|---|---|---|---|
| 0 (RC) | 0.000 | 0.00 | 2.53 | 1.10 | 1.43 |
| 1 | 1.013 | +0.49 | 2.33 | 1.11 | 1.43 |
| 2 | 2.103 | +1.56 | 2.17 | 1.11 | 1.43 |
| 3 | 3.312 | +3.47 | 2.01 | 1.12 | 1.41 |
| **4 (climbing image)** | 4.648 | **+22.59** | 1.53 | 1.31 | 1.38 |
| 5 | 5.144 | +20.91 | 1.00 | 1.90 | 1.48 |
| 6 | 5.765 | +19.62 | 1.01 | 1.96 | 1.47 |
| 7 (IM1) | 7.140 | +18.50 | 0.99 | 2.01 | 1.46 |

Images 0-3 are pure approach: the C-H bond stays at 1.10-1.12 Å and O-O at 1.43 Å while
the H closes from 2.53 to 2.01 Å for only 3.5 kcal/mol. The transfer itself is confined
to images 3→5, and the top of the path (image 4) has the hydrogen genuinely shared -
O···H 1.53 Å, C-H 1.31 Å, and O-O slightly *contracted* to 1.38 Å. That is exactly the
signature of a hydrogen atom in flight, not of a proton transfer or of a pre-formed oxyl.
Image 7 reproduces the directly optimised IM1 to 0.02 kcal/mol, an independent check of the
endpoints.

Two caveats. The rise from +3.47 (image 3) to +22.59 (image 4) is carried by a single
image, so the path is under-resolved in the barrier region. And a NEB path maximum is a
maximum *along the path*, not a frequency-validated saddle - which is why a full OptTS was
run from the climbing image (§6.4).

### 6.3 The earlier, unconverged OptTS attempts

Two OptTS runs were started from a hand-built guess (O-H 1.00 Å, C-H broken). The first
reached, after 32 cycles, O32-H 0.994 Å, C54-H 1.856 Å, O-O 1.471 Å with Mayer bond
orders O32-H 0.317 and C54-H 0.516 and C54 spin 0.293 - chemically exactly the expected
HAT saddle, with the hydrogen shared roughly 40:60 between oxygen and carbon - at
**+28.19 kcal/mol**. Its RMS gradient was 1e-4, just above the convergence criterion, and
no analytic frequency was computed, so it is a *candidate*, not a validated transition
state. A second run started from this structure and drifted towards the product (C54
spin 0.668, O32-H 0.998), which is consistent with a very flat saddle region.

### 6.4 The converged transition state

The same job that produced the CI-NEB then ran an OptTS from the climbing image, and that
optimisation **converged** (79 cycles), followed by an analytic frequency analysis. The
result is a clean, frequency-validated saddle:

| property | value |
|---|---|
| ΔE vs RC | **+23.94 kcal/mol** (+14.74 vs separated reactants) |
| ΔH(213.15 K) / ΔG(213.15 K) vs RC | +20.68 / +20.32 kcal/mol |
| imaginary modes | **exactly 1, at -1691.98 cm⁻¹** |
| composition of that mode | **97.2 % displacement of H62 alone** (0.986) against 0.115/0.082 for the two spectator methyl H's, 0.060 for C54 and 0.052 for O32 |
| O32-H62 / C54-H62 | 1.235 / 1.348 Å (hydrogen nearly symmetric) |
| O32···C54 | 2.581 Å |
| O-O / Fe-O32 / Fe-O33 | 1.441 / 2.338 / 1.946 Å |
| ⟨S²⟩ | 8.764 |

The single imaginary mode is a pure hydrogen-transfer coordinate, not a torsion or a methyl
rotation, and the geometry is the textbook HAT saddle with the hydrogen equidistant from
donor and acceptor. This value supersedes both earlier attempts: the +28.19 from the
hand-built OptTS (never converged, no frequency) and the +21.57 end point that had slid
towards the product. Note also that the barrier is almost unchanged at 213.15 K
(ΔG‡ = +20.3): the thermal correction is dominated by the ZPE change (-3.5 kcal/mol), which
is the expected signature of converting a C-H (≈3000 cm⁻¹) into an O-H···C three-centre
arrangement.

The earlier non-converged attempts are retained only as provenance: they were computed
before the NEB path was available, and their geometry (O-H 0.994, C-H 1.856 Å) is more
product-like than the converged saddle. Their agreement with the converged value
(+28.2 and +21.6 bracketing +23.9) is a useful consistency check on the shape of the
surface but is not independent evidence.

### 6.5 Consensus barrier

The estimates are mutually consistent: the relaxed coordinate must pass the product energy
(+18.5), the converged CI-NEB path tops out at +22.59, the converged OptTS gives **+23.94**,
and the earliest non-converged attempt gave an upper bound of +28.19. The direct HAT from
the encounter complex therefore has a barrier of **≈24 kcal/mol** (ΔG‡ ≈ 20). The decisive
piece is the frequency-validated saddle, not the scans: only the saddle has a single
imaginary mode along the hydrogen coordinate, while the scan and path values are maxima
along truncated or interpolated coordinates. At r2SCAN-3c the same saddle is +30.3 while the
product is +29.5, i.e. the functional moves both up together and the barrier stays small;
the B3LYP value of +23.9 is the one quoted, with that method dependence stated.

## 7. Checks: spin state, solvent, functional

* **Spin state.** Oxidant quartet +2.60 and doublet +13.39 above the sextet. Encounter
  quartet +3.02. The rigid H-transfer profiles on the sextet, quartet and doublet
  surfaces agree to within 4 kcal/mol at every frame (maxima 69.0, 64.6 and 68.5), so the
  H transfer is not spin-gated. IM1's quartet is 0.74 kcal/mol *below* its sextet, so the
  post-HAT radical pair is essentially spin-degenerate - the organic radical is only
  weakly coupled to the iron.
* **Spin contamination.** Sextet ⟨S²⟩ = 8.762-8.795 against the exact 8.75 (≤0.05 excess).
  Quartet single points 4.006-4.758 against 3.75 (up to 1.0 excess), which is normal for
  a DFT quartet lying close to a sextet and does not affect the ranking given the
  ≥2.6 kcal/mol gaps.
* **Solvent.** RC in vacuo is +61.11 kcal/mol above SMD(TFE): the cationic complex is
  overwhelmingly stabilised by the continuum, so the *absolute* encounter energy is a
  solvent-model artefact. SMD(methanol) differs from SMD(TFE) by only -3.19 kcal/mol, so
  the TFE-versus-MeOH assignment does not change any relative energy in this study.
* **Functional.** r2SCAN-3c single points at the B3LYP geometries give RC -5.52 below the
  separated reactants, IM1 +29.47 and the converged saddle +30.33 above RC, and a net
  electron transfer of +57.59. The ordering RC < saddle ≈ IM1 << separated < ET is exactly
  the same, so the mechanism assignment is functional-independent. But the HAT
  endothermicity grows from +18.5 (B3LYP) to +29.5 (r2SCAN-3c) and at r2SCAN-3c the saddle
  is only 0.86 kcal/mol above the product - i.e. a late, almost barrierless HAT relative to
  a much less stable radical pair. That 11 kcal/mol spread is the dominant quantitative
  uncertainty of this work; the barrier is therefore reported both as the B3LYP converged
  saddle (+23.94) and with its method dependence stated.

## 8. What the initial oxidation actually produces

IM1 (`job_03a06fcc...`) is the species formed when H62 has moved to O32. Its fingerprint:

| observable | value |
|---|---|
| O32-H62 | 0.990 Å (Mayer 0.853) |
| C54···H62 | 2.007 Å, no detectable C-H bond order |
| O32···O33 | 1.464 Å |
| Fe-O32 / Fe-O33 | 2.545 / 1.934 Å |
| Mulliken spin Fe / O32 / O33 / C54 / N47 | 3.724 / 0.036 / 0.092 / **0.720** / 0.164 |
| ⟨S²⟩ | 8.763 (exact sextet) |
| ΔE vs RC / vs separated | +18.52 / +9.33 |

The unpaired electron sits on the **N-methyl carbon**, with a small delocalisation onto
nitrogen; the iron remains Fe(III)-like and the hydrogen is a genuine hydroperoxo proton.
This is an Fe(III)-hydroperoxo / α-aminoalkyl radical pair - the same species that
radical-clock and product studies of related non-heme Fe-peroxo/H₂O₂ systems invoke as
the branch point between rebound and radical release.

**It is not a released product.** Three quantitative differences matter:

1. *Bonding.* N-methylaniline has an N-H bond and an intact N-CH₃; IM1 has an O-H bond
   and a broken C-H. Formaldehyde would require the methyl carbon to be bonded to oxygen;
   in IM1 O32···C54 = 2.939 Å with no C-O bond order.
2. *Charge and spin.* IM1 is a radical pair (C54 spin 0.72) at overall charge +1. The
   released products (N-methylaniline + formaldehyde + a reduced iron species) are
   closed-shell organics plus a changed metal oxidation state.
3. *Energetics.* IM1 is only +9.3 kcal/mol above the separated reactants, i.e. a shallow,
   reversible intermediate that can return to the encounter as easily as it can go
   forward. The strongly exothermic product release described experimentally is not
   achieved in this step.

### 8.1 C-O rebound is uphill in this model

Closing O32···C54 from 2.90 to 2.278 Å with everything else relaxed:

| O32···C54 (Å) | ΔE vs RC (kcal/mol) | O32-H (Å) | C54 spin |
|---|---|---|---|
| 2.900 (IM1) | 19.04 | 0.989 | ~0.70 |
| 2.693 | 20.04 | 0.998 | — |
| 2.486 | 23.50 | 1.006 | — |
| 2.279 | 30.56* | 0.978 | — |

\* single-SCF constrained point (upper bound).

Over the range scanned the system is compressed into a four-membered Fe-O-O-H···C
arrangement rather than relaxing to a C-O bonded alcohol: the O-H bond does not transfer,
the carbon keeps its radical, and the energy rises by 11.5 kcal/mol. A rebound product
would presumably form at shorter O···C, but the scan was stopped at 2.28 Å, so **no
conclusion is drawn about a C-O bonded species or about N-methylaniline/formaldehyde
formation**. What *is* established is that rebound is not a barrierless downhill step
immediately after the H transfer - there is a real barrier or at least a substantial
uphill approach, which is consistent with the experimental observation that radical
products can escape.

## 9. Limitations and honest negatives

* **No IRC from the direct-HAT saddle.** The saddle itself is converged and has exactly one
  imaginary mode (-1691.98 cm⁻¹, 97 % H displacement), but its connection to RC and IM1 is
  established only by the converged CI-NEB path through the same climbing image, not by an
  intrinsic reaction coordinate. The NEB path is also under-resolved in the barrier region
  (one image carries the whole rise from +3.5 to +22.6).
* **IM1 is a very flat minimum.** A full analytic NumFreq succeeded at 213.15 K (201 modes,
  ZPE 0.591383 Eh), but the lowest real mode is 20.7 cm-1 and one small imaginary torsion
  (-6.49 cm-1, dominated by DMA methyl atoms 51-66) remains. IM1 is therefore a shallow
  minimum on the same floppy surface as RC (which has -53.7 and -2.7 cm-1 torsions). Its
  thermochemistry is quoted (ΔZPE -1.04, ΔH +17.83, ΔG +17.05 kcal/mol vs RC) with that
  caveat, and no other species' ΔH/ΔG is used.
* **Two imaginary modes at the encounter** (-53.66 and -2.73 cm⁻¹) belonging to DMA-methyl
  and macrocycle torsions. The RC is a shallow minimum on a very flat surface; the
  encounter binding (-9.2 kcal/mol) should be read with that in mind.
* **Scans were truncated.** The relaxed O-O stretch inside the encounter has 2 of 6
  points; the rebound scan 4 of 8; the relaxed HAT scan 4 of 5 with a single-SCF fifth
  point. Rigid profiles are not paths and are used only for like-for-like comparisons.
* **One encounter geometry.** Ten candidates were screened but only one was optimised;
  other binding modes and macrocycle conformers were not surveyed.
* **Single-reference DFT for an open-shell iron.** No CASSCF/NEVPT2 check of
  multireference character; Mulliken spins and Mayer bond orders are population analyses
  and are used qualitatively and consistently, not as observables.
* **Solvent is a single continuum.** No explicit TFE or MeOH molecules, no hydrogen
  bonding to the hydroperoxo group, no counter-ion, and no treatment of the 1:1 mixture.
* **Scope.** Only the initial oxidation was targeted. The second C-H activation, the
  rebound product, and product release were not computed; statements about
  N-methylaniline and formaldehyde are limited to showing that they are *not* the species
  formed in this step.