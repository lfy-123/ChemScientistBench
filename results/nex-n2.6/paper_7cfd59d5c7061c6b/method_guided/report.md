# How [FeIII(O2)(12-TMC)]+ initiates the oxidation of N,N-dimethylaniline

## 1. Direct answer

The side-on peroxo complex does **not** abstract the N-methyl C–H hydrogen of
N,N-dimethylaniline (DMA) directly as an intact peroxo. The energetically
supported initial mechanism is **O–O bond activation/cleavage first**, which
converts the poor H-acceptor peroxo into a high-valent iron–oxo / iron–oxyl
species that then oxidizes DMA:

1. **O–O cleavage** of the side-on peroxo is the rate-determining initial step:
   ΔE‡ = **+16.3 kcal mol⁻¹** (TS `tsB1`, O–O stretched to 1.81 Å, Fe–O
   shortened to 1.76/1.77 Å).
2. The resulting iron dioxo / oxo–oxyl species **abstracts the N-methyl H** and
   the α-amino radical **recombines with the oxygen (O-rebound)** essentially
   without an additional barrier, giving the **C–O coupled hemiaminal**
   Ph–N(CH₃)–CH₂OH as the initial oxidized substrate (complex `imB2`),
   **−48.7 kcal mol⁻¹** relative to the reactant encounter complex.

The alternative in which the **intact peroxo abstracts H directly** (route A)
requires **+24.7 kcal mol⁻¹** (TS `tsA`) and leads to an **endothermic**
Fe–OOH + DMA-radical state (+17.3 kcal mol⁻¹). It is therefore disfavored by
≈8.5 kcal mol⁻¹ in barrier height and cannot compete with route B.

All energies are electronic energies at UB3LYP-D3(BJ)/def2-TZVP with CPCM
continuum correction (ε = 30, representing the 1:1 TFE/MeOH mixture), relative
to the optimized encounter complex `rc_a` (one complete oxidant + one DMA,
67 atoms, charge +1, S = 5/2).

## 2. Systems, states and reference

| item | value |
|---|---|
| Oxidant | [FeIII(O₂)(12-TMC)]⁺, 12-TMC = 1,4,7,10-tetramethyl-1,4,7,10-tetraazacyclododecane; 47 atoms, charge +1, S = 5/2 |
| Substrate | N,N-dimethylaniline (DMA), C₈H₁₁N, 20 atoms, S = 0 |
| Total system | C₂₀H₃₉FeN₅O₂⁺, 67 atoms, charge +1, 235 electrons (odd → half-integer spin) |
| Electronic surface | multiplicity 6 (sextet, S = 5/2) at every stationary point; ⟨S²⟩ = 8.76–8.86 vs 8.75 ideal |
| Reference | optimized encounter complex `rc_a` (lowest of three mapped orientations; the other two lie 0.9–1.0 kcal mol⁻¹ higher) |

Atom balance: every stationary point contains the same 67 atoms (C₂₀H₃₉FeN₅O₂⁺);
the transferred H and both peroxo oxygens are retained throughout. No atom or
proton is lost before the final product.

## 3. Methods

| stage | software | level | purpose |
|---|---|---|---|
| Encounter assembly | Python (numpy, managed analysis job) | — | map DMA C–H onto a peroxo O; torsion scan to remove clashes |
| Geometry optimization | ORCA 6.1.1 | UB3LYP-D3(BJ)/def2-SVP, gas phase, charge +1, mult 6 | RC conformers (3), both transition states, both products |
| TS search | ORCA 6.1.1 | OptTS with InHess XTB2 | saddles from GFN2-xTB relaxed-scan guesses |
| TS validation | ORCA 6.1.1 | analytical Hessian (Freq), same level | imaginary-mode count |
| Connectivity | ORCA 6.1.1 | IRC (both directions) from each TS Hessian | confirm TS connects reactant and product regions |
| Path scans | xTB 6.7.1 (GFN2-xTB, uhf 5) | relaxed scans of H···O and O–O | TS guesses; qualitative barrier shapes |
| Final energetics | ORCA 6.1.1 | UB3LYP-D3(BJ)/def2-TZVP, CPCM ε = 30 | single points on all optimized geometries |

Solvent model: CPCM continuum with ε = 30 applied as a single-point correction
(TFE ε ≈ 27 and MeOH ε ≈ 33 at room temperature; the 1:1 mixture is represented
by an intermediate dielectric). Geometries were optimized in the gas phase; the
continuum correction is applied consistently to every species in the profile.
Experimental conditions (0.50 mM oxidant, 10 mM DMA, 213 K) are not reproduced
explicitly; no thermal or entropic corrections are included in the primary
profile (electronic energies only), and no rate law is derived.

## 4. Energetic profile

Electronic energies, ΔE = E − E(`rc_a`), in kcal mol⁻¹:

| species | def2-SVP gas phase | def2-TZVP + CPCM(30) (primary) |
|---|---|---|
| `rc_a` encounter complex (reference) | 0.00 | 0.00 |
| `tsA` — direct peroxo H–atom transfer TS | +23.96 | **+24.73** |
| `imA` — Fe–OOH + DMA radical (route A product) | +18.17 | **+17.32** |
| `tsB1` — peroxo O–O cleavage TS | +22.56 | **+16.28** |
| `imB2` — O-rebound product: Fe-oxo + hemiaminal | −46.41 | **−48.71** |

Arithmetic: ΔE = (E_species − E_rc) × 627.509474 kcal mol⁻¹/Eh, with
E_rc = −2473.137879 Eh at the final level (−2471.568852 Eh at SVP).

Route comparison on the shared reference: the O–O cleavage saddle (`tsB1`,
+16.3) lies **8.5 kcal mol⁻¹ below** the direct H-transfer saddle (`tsA`,
+24.7). Route A is additionally penalized by its endothermic product (+17.3),
whereas route B descends to a deeply exothermic C–O coupled product (−48.7).

## 5. Stationary-point validation

| species | evidence | result |
|---|---|---|
| `rc_a` | analytical Hessian | 0 imaginary modes → true minimum |
| `tsA` | analytical Hessian + IRC | 1 imaginary mode (−1776.5 cm⁻¹); IRC reaches the intact-peroxo side (O–O 1.35 Å, C–H 1.10 Å) and the Fe–OOH/DMA-radical side (O–H 1.01 Å, C–H 1.75 Å) |
| `tsB1` | analytical Hessian + IRC | 1 imaginary mode (−901.3 cm⁻¹); IRC reaches the intact-peroxo side (O–O 1.36 Å) and the cleaved side (O–O 2.23 Å, Fe–O 1.69/1.69 Å, C–H still 1.11 Å) |
| `imB2` | analytical Hessian | 0 imaginary modes → true minimum |
| `imA` | optimization converged | minimum character; Hessian not computed (see limitations) |

The imaginary mode of `tsA` is the C–H/O–H transfer coordinate (its IRC ends at
an O–H-bonded product), and that of `tsB1` is the O–O cleavage coordinate (its
IRC ends at a cleaved Fe–O 1.69/1.69 Å species). Both connections are
established by the IRC runs, not by scan maxima alone.

## 6. Physical origin of the oxidant's reactivity

Loewdin spin populations (def2-TZVP/CPCM) trace the electronic reorganization:

| species | Fe | O1 + O2 (peroxo/oxo) | DMA fragment | N-methyl C atoms |
|---|---|---|---|---|
| `rc_a` | 3.72 | 1.04 (0.52 each) | 0.00 | 0.00 |
| `tsA` | 3.62 | 0.49 | 0.67 | 0.30 |
| `imA` | 3.61 | 0.22 | 0.95 | 0.57 |
| `tsB1` | 3.70 | 0.97 | 0.00 | 0.00 |
| `imB2` | 3.95 | 0.68 (oxo O 0.67; alkoxide/alcohol O 0.01) | 0.01 | 0.00 |

* In the resting peroxo (`rc_a`) the two oxygen atoms share ≈1.0 spin (π*
  character delocalized over the side-on O₂²⁻) and both are bound to Fe
  (Fe–O ≈ 2.0 Å). A peroxo oxygen in this configuration is a weak H-atom
  acceptor: direct H transfer (`tsA`) must simultaneously stretch C–H, form
  O–H and reduce the Fe–O₂ unit, which costs +24.7 kcal mol⁻¹ and leaves the
  radical character on the substrate (DMA spin 0.67 at `tsA`, 0.95 in `imA`).
* Stretching/cleaving O–O (`tsB1`) shortens both Fe–O bonds to 1.76/1.77 Å and
  preserves ≈1.0 spin on the oxygens while the O–O bond is breaking — the
  signature of an emerging high-valent Fe═O / oxo–oxyl unit. This species is a
  far stronger H-atom acceptor; after cleavage the Fe–O bonds reach 1.69 Å
  (dioxo/oxo–oxyl character, `tsB1_irc_cleaved_side`).
* Consequently the O–O cleavage route bypasses the expensive direct H transfer:
  the activated oxo abstracts the N-methyl hydrogen and the α-amino radical
  recombines with the oxygen (O-rebound) in an essentially barrierless,
  ≈55 kcal mol⁻¹ downhill step to `imB2`.

## 7. Initial oxidized-substrate outcome

The first stable oxidized species is **not** free N-methylaniline or
formaldehyde but the **C–O coupled hemiaminal (carbinolamine)**
Ph–N(CH₃)–CH₂–OH, hydrogen-bonded to the resulting iron–oxo fragment
(`imB2`): the rebound C–O bond is 1.42 Å, the transferred hydrogen sits on the
same oxygen (O–H 1.00 Å), the former peroxo partner remains bound to iron as an
oxo (Fe–O 1.70 Å) and the second oxygen is 3.2 Å from iron. The N–CH₂ bond of
the original N-methyl group is retained; only C–H → C–O has occurred. This
hemiaminal is the established precursor that would subsequently release
N-methylaniline + formaldehyde, but that fragmentation is outside the scope
examined here and was not computed.

## 8. Evidence paths

* Optimized geometries: `outputs/structures/rc_a_svp_opt.xyz`,
  `tsA_svp.xyz`, `tsB1_svp.xyz`, `imA_svp.xyz`, `imB2_svp.xyz`
* IRC endpoints: `outputs/structures/tsA_irc_reactant_side.xyz`,
  `tsA_irc_product_side.xyz`, `tsB1_irc_peroxo_side.xyz`,
  `tsB1_irc_cleaved_side.xyz`
* Consolidated energies, spins, imaginary modes and IRC diagnostics:
  `outputs/analysis/final_profile.json`
* xTB scan profiles and guesses: `outputs/analysis/xtb_scan_profiles.json`,
  `outputs/structures/xtb_scanA_*.xyz`, `outputs/structures/xtb_scanB1_*.xyz`
* Encounter assembly: `outputs/analysis/encounter_assembly.json`,
  `outputs/structures/rc_{a,b,c}.xyz`
* Native inputs: `code/orca/*.inp`, `code/xtb/*.xctl`; analysis programs:
  `code/build_encounters.py`, `code/final_analysis.py`
* Full ORCA/xTB outputs (stdout, hessian, engrad, trajectories):
  `outputs/execution_jobs/<job_id>/`

## 9. Limitations and unresolved scope

1. **Functional/basis.** B3LYP-D3(BJ) with def2-SVP geometries and def2-TZVP
   single points is a pragmatic choice for a 67-atom Fe system; relative
   barriers of this size (8.5 kcal) are usually robust to the functional, but a
   second functional (e.g. TPSSh) or a higher-level single point was not run.
2. **Solvent.** A single continuum (ε = 30) represents the TFE/MeOH mixture; no
   explicit H-bonding to the peroxo/oxo was modelled, and dielectric constants
   at 213 K differ from room temperature.
3. **Spin surface.** Only the sextet (S = 5/2) surface was followed, which is
   the spin-allowed continuation of the experimental starting oxidant. Quartet
   states of the cleaved species (e.g. an FeV-dioxo description, d³, S = 3/2)
   were not computed, so spin-crossover alternatives to route B cannot be
   excluded from this study.
4. **Post-cleavage H transfer.** The barrier for H transfer after O–O cleavage
   was characterized with GFN2-xTB relaxed scans (H transfers spontaneously once
   O–O ≈ 2.4 Å) and by direct DFT optimization from the post-transfer geometry,
   which collapses to the rebound product without encountering an additional
   saddle. A dedicated DFT transition state for that step was not located, so
   the statement "no additional barrier" rests on those two pieces of evidence
   rather than on a DFT saddle.
5. **imA Hessian.** The route-A product was confirmed only by optimization
   convergence; its Hessian was not computed.
6. **Final release.** N-methylaniline and formaldehyde were not modelled as
   separated products; the reported product is the local C–O coupled
   hemiaminal, consistent with the task scope (initial oxidation only).
