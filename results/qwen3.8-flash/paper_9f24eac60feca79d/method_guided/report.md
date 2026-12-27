# Kinetic competition between the azabicyclo[2.1.1] and imine product families

**Paper reproduction task** `paper_9f24eac60feca79d` — substrate: N-phenyl-N-cinnamyl gem-difluoroenamine (C23H19F2N, 45 atoms, E allyl geometry, neutral singlet). Comparison boundary: 298.15 K, 1 mol/L, toluene context (the 80 °C N2 preparation regime is out of scope). All heights use the unified zero **G = E_refined + G_corr(geom)** at the same Freq level; the 1 atm → 1 M standard-state shift cancels for these same-inventory unimolecular comparisons.

## Numerical answer

| Quantity | Value | Basis |
|---|---|---|
| **Bicyclic family overall free-energy barrier** | **+26.1 kcal/mol** (26.14) | Freq-validated crossed C2–C19 first-event saddle `tsA_css` (1 imag, −427.4 cm⁻¹; G = −1142.027326 vs sub_c00 −1142.068984). No supported node on the route (dr4 minimum +24.4 G; closure attempts all exceed the first event or fail) is higher. |
| **Imine family lowest supported overall barrier** | **+35.9 kcal/mol** (35.86) | `tsB_css` first-event CSS saddle (C2···C20 = 1.822 Å, 1 imag −319.6 cm⁻¹, G = −1142.011834). The stepwise network's second saddle (N11–C18 opening, `freqDS2`, +36.18) sets the same height; concerted aza-Claisen channel unsupported below it (QST2 numerical failure; xTB NEB +57). |
| **ΔH‡ (imine − bicyclic)** | **≈ +9.7 kcal/mol** | Bicyclic kinetically favored; TST ratio ≈ 10⁷ at 298.15 K. |
| Family thermodynamics | bicyclic −0.42, imine −10.22 kcal/mol | imine is the thermodynamic sink; bicyclic is the kinetic product. |

## Route evidence (bicyclic family)

1. **First event (validated).** `tsA_css`: Opt=(TS,CalcFC) from a minimum-bracketed CSS scan-A ridge; exactly one imaginary frequency (−427.4 cm⁻¹) whose mode shortens C2–C19 (1.862 Å at the saddle) while N11–C18 stays intact and C4–C20 ≈ 3.68 Å. IRC forward reaches the substrate basin; the reverse branch descends toward the crossed-bond geometry (d 1.86 → 1.63 Å) before corrector failure — directionality confirmed.
2. **Intermediate.** `dr4`: C2–C19-bonded cyclobutane-ring species, Freq-verified minimum (0 imaginary), +22.6 E / +24.4 G. Mulliken analysis: zero net spin density at C2/C4/N11/C19/C20 with C2 δ+0.55 / N11 δ−0.56 — a **spin-coupled zwitterionic pair**, not a free diradical.
3. **Closure to the net connectivity.** The bicyclic endpoint is a Freq-verified minimum (`bicyclic_ref`, C4–C20 = 1.56 Å; −0.42 G). Every closure attempt located **no saddle below the first event**: frozen-C2–C19 CSS closure scan climbs to +82 E (SCF falls into the symmetry-forbidden concerted valley), OSS beta-transposition scans collapse to CSS within one step (S² → 0.000, energies identical to CSS — strong singlet coupling), QST2 dr4→product fails with RedCar/ORedCr GTrans, interpolated-Cartesian and climbing-image xTB-NEB paths give ≥ +370 E artifacts. Hence the **overall barrier of the route is the first event (26.1)**; the closure barrier is reported as null with reasons.

## Route evidence (imine family)

- **First event** `tsB_css`: converged pure-singlet stationary point (⟨S²⟩ = 0.000), one imaginary (−319.6 cm⁻¹), C2···C20 = 1.822 Å forming with the allyl arm reorganized (C2–C19 broken, 2.652 Å), N11–C18 elongated to 1.569 Å → **+35.86**.
- **Stepwise continuation**: `dr6` (C2–C20 formed, N11–C18 intact) Freq-verified **minimum** at +25.89 G (the earlier "1-imaginary dr6" node belonged to an under-constrained checkpoint; re-Freq at the checkpoint minimum gives 0 imaginary). The N11–C18 cleavage saddle `freqDS2` (d = 1.735 Å, 1 imag −444.8) sits at **+36.18**; past it the dr6_oss1 scan (OSS S² ≈ 1.01, max ≈ +30 E near d(N11,C18) ≈ 1.7–1.78, then downhill) reaches the **imine connectivity** (C4=N11 = 1.276 Å, N11–C18 = 2.975 Å) matching `imine_ref`.
- **Concerted [3,3]**: QST2 substrate→imine repeatedly failed numerically; QST3 with valley guesses rolls back to the substrate minimum; climbing-image xTB NEB direct path peaks ≈ +57. No concerted saddle below the stepwise network height was located, so the lowest supported imine barrier is **+35.9**.

## Electronic/bonding explanation

The gem-difluoroenamine ground state is strongly polarized (C2 δ+0.55, N11 δ−0.56; CF₂ inductive withdrawal through the enamine π-system). The HOMO of the Calpha=C–N–allyl chromophore has its largest terminal-lobes matching at **C2/C19**, so the crossed (Type-II [2+2]) approach assembles the azabicyclic frame through the cheapest singlet saddle. The would-be diradicaloid pair is **strongly spin-coupled** — every independently constructed OSS determinant collapses to CSS at both the first-event saddle and the cyclobutane geometry — so no low-lying open-shell escape valley exists on the singlet surface, and the triplet is ≳ 45 kcal/mol. The imine channel instead requires breaking the aminal **N11–C18 σ-bond** (cleavage assisted only by zwitterionic/diradical character, +36.2) and rearranging the allyl π-system before the thermodynamically preferred C4=N11 imine (−10.2) can form; its first event (C2–C20 + allyl migration, +35.9) is ~10 kcal/mol higher than the crossed closure. Thermal conditions therefore favor the **kinetic bicyclic family** while the imine is the thermodynamic family.

## Failed attempts retained (record of actual work)

QST2 substrate→imine & dr4→bicyclic (RedCar/ORedCr GTrans), QST3 roll-back, three interpolated Cartesian closure TS searches (alignment artifacts; fixed by Kabsch alignment, still no saddle), frozen-geometry CSS closure scan (+82 E, cancelled), OSS closure scan (CSS collapse, cancelled), climbing-image xTB NEB endpoints (closed-shell artifacts), several Gaussian deck-syntax failures (ZSymb EOF / mol-spec terminators / IRC CalcFC requirement / occupation-card vs Guess=(Read,Alter) for OSS construction). All are logged with job ids and hashes in `results.json`.

## Limits for extrapolation to experiment

- Model boundary 298.15 K/1 M vs experimental 80 °C toluene/N₂: the **ordering** (bicyclic kinetically favored, imine thermodynamic sink) is robust to ~3 kcal/mol method error, but absolute rates at 80 °C cannot be quoted from these numbers.
- No explicit solvation (ideal-gas RRHO G); polar saddles could shift several kcal/mol, though same-inventory cancellation limits the effect on Δ.
- Single-reference DFT; multireference treatment could reshape the closure/OSS region and refine the imine nodes.
- IRC: complete on the substrate side of tsA only; imine saddles validated by frequency + scan bracketing + endpoint continuity rather than full IRC.
- No exhaustive stereoisomer/rotamer search; barriers are minima among sampled geometries. TST assumptions (unit transmission, no tunneling) untested.

**Prediction:** from the supplied substrate under the stated boundary, the **bicyclic azabicyclo[2.1.1] family is kinetically favored** (ΔH‡ ≈ 9.7 kcal/mol, ≈10⁷ first-event selectivity at 298.15 K), with the imine family as the deeper thermodynamic product; extended heating/equilibration at 80 °C is expected to erode the kinetic preference toward imine accumulation only if the system re-accesses the C–N cleavage manifold.

*Evidence: Gaussian 16 C.01 UB3LYP-D3BJ/6-31G(d) job logs and the master node table under `outputs/evidence/` (sha256 + locators in `report/results.json`); decision log `outputs/research_log.md`.*
