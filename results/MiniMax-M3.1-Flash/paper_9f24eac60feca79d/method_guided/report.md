# Kinetic competition between the bicyclic azabicyclo[2.1.1]hexane and the imine from the N-allyl gem-difluoroenamine

## 1. Direct answer

**The bicyclic azabicyclo[2.1.1]hexane family is the kinetically favoured product family under the defined thermal model.** Using the same starting-state zero, the same molecular inventory, and the same 298.15 K / 1 M toluene comparison boundary for both routes:

| quantity | value | definition |
|---|---|---|
| H(bicyclic family) | **25.45 kcal/mol** | overall free-energy barrier from the optimized E-allyl enamine; highest node = the IRC-validated C4–C20 radical-closure saddle |
| H(imine family) | **40.37 kcal/mol** | lowest supported overall free-energy barrier; the IRC-validated concerted aza-Claisen saddle |
| H(imine) − H(bicyclic) | **+14.92 kcal/mol** | positive ⇒ the imine route has the higher barrier |
| same difference, closed-shell description of the intermediate | **+8.77 kcal/mol** | preference is unchanged by the electronic-state choice |

The preference is **kinetic, not thermodynamic**: both families are downhill relative to the substrate (bicyclic product −2.36 kcal/mol, lower imine isomer −8.55 kcal/mol), so the selectivity comes from the barrier difference, not from product stability.

No experimental product ratio, yield or identity-matched rate data was used at any point; the prediction is derived only from computed barriers.

## 2. Chemistry, method and model

**Starting material (supplied).** E-allyl N-phenyl-N-cinnamyl gem-difluoroenamine,
`FC(F)=C(c1ccccc1)N(c2ccccc2)CH2CH=CH(c3ccccc3)` — C23H19F2N, 45 atoms including H, neutral, closed-shell singlet.

**Atom map used throughout this report** (substrate map namespace; ORCA 0-based heavy-atom index = map − 1):

| map | element | role | map | element | role |
|---|---|---|---|---|---|
| C2 | C | enamine sp² carbon bearing CF₂ | N11 | N | enamine nitrogen |
| C4 | C | enamine carbon bonded to the C5 phenyl | C18 | C | N–CH₂ of the allyl |
| C18 | C | N–CH₂ | C19 | C | allyl carbon |
| C20 | C | allyl carbon bonded to the C21 phenyl | | | |

**Products compared (both supplied families).**
*Bicyclic:* `FC1(F)C2CN(c3ccccc3)C1(c1ccccc1)C2c1ccccc1` — azabicyclo[2.1.1]hexane, C23H19F2N.
*Imine:* `C=CC(c1ccccc1)C(F)(F)C(=Nc1ccccc1)c1ccccc1` — two C=N configurations were examined (isomer A, the lower one, and its E/Z partner isomer B, built by mirroring the N-aryl across the C4=N11 line of the optimized isomer A).

**Electronic-structure model** (ORCA 6.1.1, backend `orca`):

* geometry optimisation and harmonic frequencies: `! M062X def2-SVP SMD(toluene) TightSCF TightOpt Freq`, charge 0, multiplicity 1 (3 for the triplet);
* refined electronic energies: `! M062X def2-TZVP SMD(toluene) TightSCF SP` single points on the same optimised geometries (def2-TZVP, not def2-TZVPP; no dispersion model added to M06-2X);
* open-shell singlet (OSS) by unrestricted broken-symmetry DFT (`%scf HFTyp UKS / FlipSpin <radical centre> / FinalMs 0.0`), closed-shell singlet (CSS) by restricted solution with SCF stability analysis (`STABPerform true`), triplet by unrestricted multiplicity 3;
* saddles by `OptTS` (`%geom Calc_Hess true, MaxIter 120`), validated by exactly one negative Hessian eigenvalue, TS mode 0, an independent frequency calculation, and a two-sided intrinsic reaction coordinate (IRC) with monitored internal coordinates;
* restricted relaxed scans (`%geom Scan`, and `Simul_Scan` for the two-coordinate scan) used only as coordinate scans — their maxima are restricted-surface maxima, **not** free saddles;
* Mayer bond orders and Mulliken atomic spin populations from the same outputs.

**Free-energy convention** (as prescribed by `computational_route.md`):

```
G(state) = E_el(def2-TZVP) + [ G(def2-SVP) − E_el(def2-SVP) ]      (298.15 K, harmonic/RRHO)
H_r      = max_k [ G(k) − G(start) ]                                (start = optimized substrate)
```

The 1 atm → 1 M standard-state correction is applied **once**:

```
c_gas  = p/(RT) = 1 atm / (0.082057366080960 L atm mol⁻¹ K⁻¹ × 298.15 K) = 0.040874 mol/L
ΔG_std = RT ln(c_solution/c_gas) = (1.987204259e-3 kcal mol⁻¹ K⁻¹ × 298.15 K) × ln(1/0.040874)
       = 0.592485 × 3.197260 = +1.8943 kcal/mol
```

Every state compared here is a single neutral molecule of the same formula, so this correction is identical for all of them and cancels in every state difference reported below; it is added once to a reaction free energy, never once per barrier.

**Boundary.** The free-energy comparison is made at **298.15 K, 1 M in toluene** (SMD(toluene) continuum), which is distinct from the 80 °C preparation temperature; the two are not mixed.

**Execution environment.** All scientific work ran as observable managed jobs: 100 jobs in `outputs/execution_jobs/` (56 native ORCA jobs succeeded, 8 predefined-action jobs succeeded, 13 programmable-analysis jobs succeeded, 4 native jobs failed, 5 analysis jobs failed, 6 action submissions were rejected at the validation boundary, 8 native jobs were cancelled after their diagnostics were captured). Total measured CPU time ≈ 2.19×10⁶ s user + 8.7×10⁴ s system; peak process-group RSS 54.2 GB. Every number in this report and in `report/results.json` is parsed from a native ORCA log at run time by the managed analysis program `code/analyze_free_energies.py` (final run: job `job_d2942d43648b4c2880e88b178be2ef4f`, submission key `free_energy_analysis_v8`); no value is transcribed by hand or hard-coded.

## 3. Computed energetics

Composite free energies, G = E_el(TZVP) + [G(SVP) − E_el(SVP)], relative to the substrate:

| state | G (Eh) | ΔG vs start (kcal/mol) | electronic E_el(TZVP) vs substrate (kcal/mol) |
|---|---|---|---|
| substrate (Gibbs zero) | −1141.958104 | 0.00 | 0.00 |
| bicyclic product | −1141.961862 | **−2.36** | −6.34 |
| imine isomer A | −1141.971728 | **−8.55** | −8.72 |
| imine isomer B (E/Z) | −1141.965516 | −4.65 | −5.23 |
| diradical, open-shell singlet | −1141.933527 | +15.42 | +14.65 |
| diradical, closed-shell singlet | −1141.907742 | +31.60 | +30.31 |
| diradical, triplet | −1141.933813 | +15.24 | +15.10 |
| first C2–C19 saddle (CSS, candidate only) | −1141.952289 | +3.65 | +2.88 |
| **C4–C20 closure saddle (OSS)** | **−1141.917539** | **+25.45** | +24.17 |
| **aza-Claisen saddle** | **−1141.893769** | **+40.37** | +39.47 |

Arithmetic (Hartree → kcal/mol, factor 627.5094740631):

```
G(start)  = E_el(TZVP) + [G(SVP) − E_el(SVP)]
          = (−1142.271689159) + [(−1140.69174605) − (−1141.00533157)] Eh
          = −1142.271689159 + 0.31358552 Eh = −1141.958103639 Eh

ΔG(closure saddle)  = (−1141.917539287 − (−1141.958103639)) × 627.5094740631 = +25.4545 kcal/mol
ΔG(aza-Claisen TS) = (−1141.893768804 − (−1141.958103639)) × 627.5094740631 = +40.3707 kcal/mol

H(bicyclic) = max(+15.42 [diradical], +25.45 [closure saddle], +3.65 [candidate first-bond saddle]) = 25.45 kcal/mol
H(imine)    = max(+40.37 [aza-Claisen saddle])                                              = 40.37 kcal/mol
H(imine) − H(bicyclic) = 40.3707 − 25.4545 = +14.9162 kcal/mol

local closure step   = (−1141.917539287 − (−1141.93352706)) × 627.5094740631 = +10.03 kcal/mol
first bond (to diradical) = (−1141.93352706 − (−1141.958103639)) × 627.5094740631 = +15.42 kcal/mol
closed-shell variant: H(bicyclic) = max(+31.60 [CSS diradical], +25.45 [closure saddle]) = 31.60 kcal/mol
                       H(imine) − H(bicyclic) = 40.3707 − 31.6027 = +8.7680 kcal/mol
```

## 4. Mechanism and connectivity evidence

### 4.1 Bicyclic family — crossed [2+2] with C2–C19 / C4–C20

* **Intermediate.** The first C2–C19 bond converts the enamine C2=C4 π bond and the allyl C19=C20 π bond into two benzylic radical centres at C4 and C20. The resulting 1,4-diradical is a converged minimum (0 imaginary frequencies, "THE OPTIMIZATION HAS CONVERGED") with `<S²> = 1.0195` (def2-SVP) / `1.0183` (def2-TZVP) and spin sum 0.
* **Closure saddle** (`code/orca/ts_closure_ts/geom.xyz`): OptTS converged, **exactly one** negative Hessian eigenvalue (TS mode 0, λ = −0.08260619 Eh), an independent frequency calculation at the same geometry gives exactly one imaginary mode (−444.75 cm⁻¹) with `<S²> = 0.5360`, and the mode extends C4–C20 (2.447 Å) while C2–C19 (1.516 Å) and N11–C18 (1.483 Å) are retained.
* **IRC** (`outputs/execution_jobs/job_007f7ce41e874492b4c2d9ab505fadc0/stdout.log`, "THE IRC HAS CONVERGED" in both directions; monitored C2–C19, C4–C20, N11–C18):

  | branch | iterations | C2–C19 (Å) | C4–C20 (Å) | N11–C18 (Å) | ΔE vs saddle (kcal/mol) | side reached |
  |---|---|---|---|---|---|---|
  | backward | 39 | 1.52 → 1.52 | 2.31 → **1.65** | 1.49 → 1.48 | −24.10 | **bicyclic** |
  | forward | 9 | 1.52 → 1.52 | 2.58 → 2.67 | 1.48 → 1.48 | −1.83 | **diradical** |

  The saddle therefore connects the 1,4-diradical to the bicyclic connectivity.
* **First bond-forming step is not a validated barrier.** Two first-order saddles were located from the C2–C19 scan image (closed-shell `job_2d7362a756394904a997bc6f1441d418`, open-shell `job_8c295de28aff40e8bc530c0a12cfca24`); both have one negative eigenvalue, but at the saddle C2–C19 = 3.552 / 3.538 Å and the imaginary mode is a rigid torsion of the C2=C4 unit against the C4–C5 aryl ring (largest displacements on F, the C5 aryl carbon and C4) — **not** C2–C19 bond formation. No IRC was run on them; they are reported as candidate heights only (+3.65 kcal/mol for the closed-shell one).

### 4.2 Imine family — concerted aza-Claisen

* **Saddle** (`code/orca/ts_aza_ts/geom.xyz`): OptTS converged, exactly one negative Hessian eigenvalue (TS mode 0, λ = −0.01620025 Eh); an independent frequency calculation gives exactly one imaginary mode (−243.65 cm⁻¹). Geometry: C2–C20 1.756 Å (forming), N11–C18 1.554 Å (breaking), C4–N11 1.344 Å, C18–C19 1.457 Å.
* **IRC** (`outputs/execution_jobs/job_7479fc6c80844791a132dfbf1439e0cf/stdout.log`, "THE IRC HAS CONVERGED" in both directions; monitored C2–C20, N11–C18, C18–C19):

  | branch | iterations | C2–C20 (Å) | N11–C18 (Å) | C18–C19 (Å) | ΔE vs saddle (kcal/mol) | side reached |
  |---|---|---|---|---|---|---|
  | backward | 5 | 1.50 → 1.63 (formed) | 1.62 → 1.64 (stretching) | 1.43 | −0.05 | **imine-like** |
  | forward | 42 | 2.01 → **2.87** (broken) | 1.49 → 1.48 | 1.48 → 1.50 | −27.25 | **substrate-like** |

  The saddle connects the enamine side with the imine side of the aza-Claisen coordinate.

### 4.3 Restricted scans (restricted surfaces, not free saddles)

Referenced to the def2-SVP SMD-corrected **electronic** energy of the reference state (the ORCA "Actual Energy" scan entries are electronic energies, not free energies):

| scan | reference | profile |
|---|---|---|
| C2–C19, closed-shell | substrate | minimum at 3.59 Å, rising monotonically to **+30.39 kcal/mol** at 1.80 Å; no bracketed maximum |
| C2–C19, open-shell singlet | substrate | identical (**+30.40 kcal/mol** at 1.80 Å) |
| C2–C20 (aza-Claisen coordinate) | substrate | **+36.93 kcal/mol** at 1.917 Å, then falling to −6.07 kcal/mol at 1.60 Å — the free saddle lies off this restricted path |
| C2–C20 + N11–C18 simultaneously | substrate | **+41.32 kcal/mol** at 2.10 Å / 2.10 Å |
| C4–C20 (closure coordinate), OSS | diradical | bracketed maximum **+9.03 kcal/mol** at 2.523 Å, falling to −20.05 kcal/mol at 1.55 Å; this maximum seeded the located closure saddle |

## 5. Electronic and bonding basis of the preference

**The intermediate is a genuine 1,4-diradical, and that is what makes the second bond cheap.**

* **Stability analysis at the final optimized OSS diradical geometry** (`job_bc85d3f3c2c340f9a3f0ca9e373fd63d`): the restricted closed-shell solution has a negative stability eigenvalue, `E(0) = −0.06792660 Eh` ("The stability analysis indicates that the wavefunction is unstable"); ORCA's orbital reorientation converts it to the broken-symmetry determinant, which is then stable (all eigenvalues positive) with `<S²> = 1.018340` and `E_el(def2-TZVP) = −1142.248340775 Eh` (+14.65 kcal/mol relative to the substrate), i.e. **20.38 kcal/mol below** the restricted solution at the same geometry (−1142.215857971 Eh, +35.03 kcal/mol).
* **Independent root check** (`job_caa11c6cc04445228c8299593a603d36`): flipping the spin on the *other* radical centre (C4) at the same geometry gives `<S²> = 1.018335` and `E_el = −1142.248346482 Eh`, i.e. within **0.005 kcal/mol** of the default broken-symmetry root — one unique, stable OSS root.
* **Spin localisation** (Mulliken, def2-SVP): OSS diradical C4 **+0.582**, C20 **−0.851** (sum 0.0), with |spin| > 0.15 also on the attached aryl carbons — the unpaired electrons are benzylic and delocalised into the two phenyl rings. Triplet: `<S²> = 2.0391`, C4 +0.587, C20 +0.859 (sum 2.0). Closure saddle: `<S²> = 0.5360`, C4 +0.512, C20 −0.604.
* **Triplet is not the answer.** The substrate triplet is +102.03 kcal/mol above the singlet substrate, so no thermal triplet population matters; at the closure saddle the OSS is 1.56 kcal/mol below the closed-shell solution and 10.94 kcal/mol below the triplet.

**Consequence: the closure is a late, weakly bound transition state.** Mayer bond orders (def2-SVP, 0-based heavy-atom indices):

| bond | substrate | diradical OSS | closure saddle | bicycle product | imine A | aza-Claisen saddle |
|---|---|---|---|---|---|---|
| C2–C4 | 1.6995 | 1.0318 | 0.9577 | 0.843 | 0.9192 | 1.2157 |
| C19–C20 | 1.8501 | 1.0029 | 0.9254 | 0.908 | 0.9923 | 1.1915 |
| C2–C19 | — | 0.9998 | 1.0017 | **0.9131** | — | — |
| C4–C20 | — | (0.1965 CSS) | **0.2538** (forming) | **0.9065** | — | — |
| C2–C20 | — | — | — | — | **1.0107** | 0.8041 (forming) |
| C4–N11 | 1.049 | 1.1998 | 1.1239 | 0.9926 | **2.0138** | 1.4058 |
| C18–C19 | 1.0366 | 1.002 | 0.9485 | 1.0116 | **2.0177** | 1.0635 |
| N11–C18 | 0.9512 | 0.9254 | 0.879 | 0.9247 | (broken, 5.125 Å) | 0.7647 (breaking) |

Reading of the two mechanisms:

* **Bicycle.** Both substrate π bonds are consumed (C2=C4 1.700 → 0.843, C19=C20 1.850 → 0.908) and the N11–C18 allyl linkage is left untouched (0.925). Because both radical centres are benzylic, the second bond closes for only **10.03 kcal/mol** above the diradical, and at the saddle the C4–C20 Mayer bond order is still just 0.254 — the bond is barely formed there, which is the signature of a late transition state on an essentially downhill surface.
* **Imine.** The same two substrate π bonds must instead be traded for a fully conjugated **C4=N11 (2.014)** and **C18=C19 (2.018)** double bond, and this happens inside one constrained six-membered transition state with C2–C20 at 1.756 Å and N11–C18 at 1.554 Å simultaneously (at the saddle the N11–C18 Mayer order has already fallen to 0.765 while C2–C20 has only reached 0.804 — the C–C bond is only half formed and the C–N bond is half broken, the worst of both worlds). That three-bond reorganization costs 39.47 kcal/mol of electronic energy and 40.37 kcal/mol of free energy.

**Why the [2+2] route wins.** The first bond of the crossed [2+2] route buys a stabilized biradical that is only 15.42 kcal/mol above the substrate, and its second bond costs 10.03 more. The aza-Claisen route has no such intermediate: it must pay for the entire π-bond reshuffle in one concerted step, and the scans along that coordinate (+36.93 kcal/mol at C2–C20 = 1.92 Å, +41.32 kcal/mol for the simultaneous two-coordinate scan) are steeper than the [2+2] first-bond coordinate (+30.39 kcal/mol at C2–C19 = 1.80 Å).

## 6. Paths to the relevant outputs

Native inputs, native outputs, geometries and analysis code are retained in the workspace with hashes and locators in `report/results.json`. Principal paths:

| content | path |
|---|---|
| composite free-energy / route-barrier analysis (final) | `outputs/execution_jobs/job_d2942d43648b4c2880e88b178be2ef4f/outputs/free_energy_analysis.json` (sha256 `96c433eb98e3acb9a7eb0cd84bb9e6f9b451a13bc26c7b3139851362b928813e`) |
| analysis program | `code/analyze_free_energies.py` (sha256 `e80538b2960e93a3edf4d221b30354ad274769801d83f187f873cbd3d7deb025`) |
| optimized substrate geometry | `code/orca/final_geoms/substrate.xyz` |
| optimized bicyclic product geometry | `code/orca/final_geoms/bicycle.xyz` |
| optimized imine A / imine B geometries | `code/orca/final_geoms/imineA.xyz`, `code/orca/final_geoms/imineB_ez.xyz` |
| optimized diradical geometries (OSS / CSS / triplet) | `code/orca/final_geoms/diradical_oss.xyz`, `code/orca/final_geoms/diradical_css.xyz`, `code/orca/final_geoms/diradical_triplet.xyz` |
| radical-closure saddle geometry | `code/orca/ts_closure_ts/geom.xyz` |
| aza-Claisen saddle geometry | `code/orca/ts_aza_ts/geom.xyz` |
| closure IRC log + trajectory | `outputs/execution_jobs/job_007f7ce41e874492b4c2d9ab505fadc0/stdout.log`, `outputs/execution_jobs/job_007f7ce41e874492b4c2d9ab505fadc0/input_IRC_Full_trj.xyz` |
| aza-Claisen IRC log + trajectory | `outputs/execution_jobs/job_7479fc6c80844791a132dfbf1439e0cf/stdout.log`, `outputs/execution_jobs/job_7479fc6c80844791a132dfbf1439e0cf/input_IRC_Full_trj.xyz` |
| SCF stability analysis at the final diradical geometry | `outputs/execution_jobs/job_bc85d3f3c2c340f9a3f0ca9e373fd63d/stdout.log` |
| spin-flipped root check | `outputs/execution_jobs/job_caa11c6cc04445228c8299593a603d36/stdout.log` |
| all native ORCA logs | `outputs/execution_jobs/job_*/stdout.log` |

## 7. Stoichiometry

Both routes are **intramolecular and atom-conserving**: one molecule of C23H19F2N in, one molecule of C23H19F2N out. No catalyst, reagent, byproduct or exchanged particle is involved in either family, and no charge or proton is transferred; the net inventory of every state used in the comparison is identical (neutral singlet, 45 atoms, C23H19F2N). Hence the 1 atm → 1 M standard-state correction is identical for all states and cancels in every barrier difference.

Written as net transformations (atom map):

* bicyclic family: `C2=C4 + C19=C20 → C2–C19 + C4–C20` (N11–C18 retained), via the 1,4-diradical at C4/C20;
* imine family: `C2=C4 + N11–C18 → C2–C20 + C4=N11` with `C19=C20 → C18=C19` (the allyl π bond migrates and the C=N forms), i.e. an aza-Claisen (3,3) shift.

## 8. Limits on extrapolation

1. **This is a model-barrier comparison, not an experimental selectivity.** The numbers are free-energy differences inside one electronic-structure model (M06-2X, SMD(toluene) continuum) at one boundary (298.15 K, 1 M). They are not experimental activation free energies and do not predict conversion or yield.
2. **The first bond-forming step of the bicyclic route has no validated free saddle.** The closed-shell OptTS located for it is a torsion mode, not a C2–C19 bond formation, and no IRC was run; the first-bond barrier is bounded only by a restricted scan (+30.39 kcal/mol at C2–C19 = 1.80 Å, no bracketed maximum). The reported H(bicyclic) = 25.45 kcal/mol rests on the diradical level (+15.42) and the validated closure saddle (+25.45). **A genuine concerted C2–C19 saddle higher than 25.45 kcal/mol would raise the bicyclic family barrier** and could narrow or reverse the 14.92 kcal/mol gap.
3. **Spin contamination is unquantified.** The open-shell singlet is not spin-pure (`<S²> = 1.0195` for the diradical, 0.5360 for the closure saddle); no variational spin projection or quasi-RRHO treatment was applied.
4. **Thermochemistry is harmonic.** RRHO at 298.15 K with the standard 1 atm ideal-gas entropy and only the stated 1 atm → 1 M correction; no quasi-harmonic or anharmonic correction.
5. **Conformer coverage is partial.** Three substrate conformers span only 0.43 kcal/mol, but the diradical, closure-saddle and aza-Claisen-saddle conformers were not systematically enumerated, so lower saddles may exist.
6. **Scope.** Only the two supplied product families were examined. The stepwise imine candidate (C2–C20 first, then N11–C18 opening) was not carried to a saddle; the E/Z-specific imine channel was not independently located; no other mechanisms were searched.
7. **Continuum solvation.** SMD treats the 80 °C preparation and the 298.15 K comparison identically and models no explicit solvent, so it cannot capture specific toluene–solute interactions, hydrogen bonding or solution entropy.
8. **Level of refinement.** The def2-TZVP energies are single points on def2-SVP geometries; no def2-TZVP optimisation was performed, so small level inconsistencies remain.
9. **Path-search tooling.** The pysisyphus and ORCA NEB-TS route-search tools failed in this environment (connectivity violations) and were replaced by IRC from located saddles; the aza-Claisen IRC backward branch ends at an imine-like geometry rather than a fully relaxed imine minimum.

## 9. Executive decision record

* Built the substrate, both product families and the intermediate candidates as explicit atom-mapped structures with RDKit in a managed analysis job, and verified the inventory C23H19F2N / 45 atoms for every geometry.
* Optimised the substrate, two further substrate conformers, both product families and the diradical in all three electronic descriptions (OSS, CSS, triplet) at M06-2X/def2-SVP with SMD(toluene); every one is a converged minimum with 0 imaginary frequencies.
* Located two first-order saddles (C4–C20 radical closure, concerted aza-Claisen) with `OptTS`, verified each with an independent frequency calculation, and validated the connectivity of each with a converged two-sided IRC.
* Ran restricted scans along C2–C19, C2–C20, C4–C20 and simultaneously C2–C20 / N11–C18 to seed the saddle searches and to bound the unresolved first bond-forming step.
* Established the electronic structure of the intermediate by SCF stability analysis and an independent spin-flipped broken-symmetry root check at the final optimized diradical geometry, and confirmed the triplet is irrelevant (substrate triplet +102.03 kcal/mol).
* Repeated the def2-TZVP single points after discovering that the first set had been run on pre-optimization input geometries; the corrected geometries are in `code/orca/final_geoms/` and only the corrected values are reported.
* Corrected the restricted-scan reference energy in the analysis program (the scan entries are electronic energies, not free energies) and added parsing of the converged IRC internal-coordinate tables.
* Rejected two earlier constructions of the E/Z imine partner (a 180° rotation about C=N is not an E/Z change) and one earlier analysis run, and retained them as documented failed/superseded records.
* Formed the composite free energies, the route barriers H_r = max_k[G(k) − G(start)], and the electronic descriptors in one managed analysis job so that every reported number is parsed from the native logs at run time; wrote `report/results.json` against `submission_schema.json` and validated it.