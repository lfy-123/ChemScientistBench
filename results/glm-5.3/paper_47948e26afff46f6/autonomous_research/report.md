# N- vs O-Connected Bond Formation in the Quinoxalin-2(1H)-one / Methyl 2-diazo-2-phenylacetate / Blue-Light DCM System

## 1. Direct answer

**The N-connected product P_N is favored by the local bond-formation competition.**

On the common reference of separated quinoxalin-2(1H)-one (1H-lactam tautomer) plus the singlet carbene `:C(Ph)(CO2Me)`, the O-channel Gibbs barrier exceeds the N-channel barrier by **Δ = dG‡(O channel) − dG‡(N channel) = +13.51 kcal/mol** (subtraction order: TS_O minus TS_N; positive ⇒ O barrier higher, N favored) at xTB-GFN2, 298.15 K, 1 atm. The ORCA r2SCAN-3c cross-check gives **+17.61 kcal/mol** with the same subtraction order. Supporting indicators agree in sign:

| quantity (kcal/mol) | xTB-GFN2 (G, 298.15 K) | r2SCAN-3c (electronic) |
|---|---|---|
| dG‡(N channel), common ref (A_1H + carbene) | **+25.61** | −72.61 (electronic only) |
| dG‡(O channel), common ref | **+39.13** | −55.00 (electronic only) |
| **Δ = dG‡(O) − dG‡(N) = G(TS_O) − G(TS_N)** | **+13.51** | **+17.61** |
| intrinsic H-shift barrier N (from N-ylide) | +9.51 | +6.96 |
| intrinsic H-shift barrier O (from O-ylide) | +14.07 | +7.33 |
| G(N-ylide) − G(O-ylide) | −9.11 | −17.24 (N-ylide deeper) |
| G(P_O) − G(P_N) | +7.30 (P_N more stable) | +5.37 |
| G(lactim) − G(lactam) | +3.60 | +3.45 |

## 2. Mechanistic model, software, methods, conditions

**Local precursor composition (declared model assumption).** Blue-light irradiation (467 nm, DCM, air, RT) of methyl 2-diazo-2-phenylacetate (B) extrudes N2 to give the singlet carbene `:C(Ph)(CO2Me)`; N2 is treated as fully separated and non-interacting. The quinoxalinone partner is modeled in its two relevant tautomers: the dominant **1H-lactam** (proton on N1, C2=O) and the **3H-lactim** (proton on O2, C2–OH), which lies only **+3.60 kcal/mol** higher in Gibbs energy. Both channels are closed-shell singlets (charge 0, multiplicity 1 throughout).

**Reaction model per channel (identical structure for both channels, differing only in X = N vs O):**

1. *Prereactive complex* — carbene approaches the heteroatom lone-pair side.
2. *Barrierless X–C(carbene) bond formation* → zwitterionic **ylide**: the **N-ylide** (N1–C bond, H still on O2, from the lactim tautomer) and the **O-ylide** (O2–C bond, H still on N1, from the lactam tautomer).
3. ***Rate-determining* [1,2]-H shift** through a validated transition state (TS_N / TS_O) that transfers the proton from O2 (N channel) or N1 (O channel) onto the carbene carbon, restoring the lactam/aromatic framework and giving **P_N** or **P_O**.

Because step 2 is downhill in both channels (see §4), the selectivity-determining quantity is the TS of step 3, compared on the **common reference of separated A_1H + carbene** (the lactim-vs-lactam tautomer penalty of +3.60 kcal/mol is thereby charged to the N channel, making the comparison conservative).

**Software and methods.**

| stage | software / backend | settings |
|---|---|---|
| 3D structure generation | RDKit ETKDGv3 (via `generate_3d_structure` + managed program) | seed 20261116, MMFF/FF refinement |
| geometry optimization | xTB 6.7.1 (`optimize_geometry`) | GFN2-xTB, charge 0, normal (minima) / verytight (O-ylide low conformer) |
| TS searches | pysisyphus (`locate_transition_state`) | rsprfo optimizer, gau_loose convergence, xtb/Calc Hessian init, GFN2-xTB calculator |
| relaxed scans | pysisyphus (`scan_reaction_coordinates`) | bond coordinate, rfo, gau_loose, GFN2-xTB |
| IRC validation | pysisyphus (`trace_intrinsic_reaction_coordinate`) | DVV, step 0.1, 80 cycles, calc Hessian |
| frequencies | xTB (`calculate_hessian`) | GFN2-xTB analytic Hessian |
| thermochemistry | managed program (`code/thermochemistry.py`, `core` runtime) | RRHO, T = 298.15 K, P = 1 atm, symmetry number 1, all real modes retained |
| cross-check | ORCA 6.1.1 (`calculate_energy`) | r2SCAN-3c (composite, basis included), charge 0, multiplicity 1, 4 cores |

**Conditions and definitions.** All energies are gas-phase. Reported values: *electronic energy* E (Eh), and *Gibbs free energy* G = E + ZPE + G_trans + G_rot − T·S_vib at 298.15 K, 1 atm ideal-gas standard state, harmonic rigid-rotor treatment with no low-frequency truncation (component inventory per species in `outputs/thermo_results.json`). Barrier definitions and subtraction orders are stated explicitly in `report/results.json` (`m_dGb_diff`: Δ = G(TS_O) − G(TS_N)).

## 3. Important intermediate results

- **Tautomer landscape.** Lactam is the ground state; lactim +3.60 kcal/mol (Gibbs, xTB; +3.45 r2SCAN-3c electronic). Both tautomers are genuine minima (0 imaginary modes).
- **Barrierless X–C bond formation (both channels).** Relaxed scans of the forming bond from stretched ylides (X···C = 2.55 Å) to the ylide show a **monotonic energy decrease** with no maximum above the prereactive-complex level:
  - N scan: −61.4790 → −61.5882 Eh (12 points, 2.55 → 1.42 Å); job `job_c78b895e98de48b9898a4561343dbf58`
  - O scan: −61.4754 → −61.5523 Eh (12 points, 2.55 → 1.40 Å); job `job_a2c67314396a4b7881a972fa02016b23`
  Additionally, unconstrained optimizations from every close-contact guess (16–22 Å⁻¹-class placements, 8 per channel) collapsed directly to the corresponding ylide, 15–23 kcal below the unrelaxed guesses. Reference for the barrierless assignment: the prereactive complex energies (N: −61.4789, O: −61.4884 Eh).
- **Ylide intermediates.** N-ylide: N1–C 1.400 Å, H on O2, E = −61.582890 Eh. O-ylide (lower conformer found via the TS_O IRC, verytight re-optimized): O2–C 1.379 Å, H on N1, E = −61.566990 Eh. The N-ylide is the deeper well by 9.11 kcal/mol Gibbs (17.24 kcal/mol r2SCAN-3c) — this depth, not the intrinsic H-shift barrier, carries most of the channel discrimination.
- **Transition states (validated).**
  - **TS_N**: E = −61.562639 Eh; converged (max force 3.1×10⁻⁴ Eh/bohr); **one** imaginary mode **−1269.72 cm⁻¹**; O2–H 1.138 Å breaking, H···C(carbene) 1.602 Å forming, N1–C 1.440 Å retained.
  - **TS_O**: E = −61.541068 Eh; converged after v4→v5 seeding; **one** imaginary mode **−1379.82 cm⁻¹**; N1–H 1.184 Å breaking, H···C4 1.587 Å forming, O2–C 1.443 Å retained, N1···C4 2.443 Å.
- **IRC connectivity (proof of pathway endpoints).**
  - TS_N forward → N-ylide (−61.582890 Eh); backward → **P_N** (−61.602846 Eh).
  - TS_O forward → **P_O** (−61.590179 Eh); backward → O-ylide (−61.566970 Eh).
  Endpoint structures then fully minimized; the backward O endpoint gave the lower O-ylide conformer used as the O-channel reference.
- **Product local stabilities.** P_N is more stable than P_O by 7.30 kcal/mol Gibbs (xTB) / 5.37 kcal/mol (r2SCAN-3c electronic).

## 4. Stoichiometric expressions and arithmetic

All quantities are energy differences of computed stationary points (36-atom combined species C17H14N2O3, or their separated 17- + 19-atom fragments); no reaction stoichiometry coefficients beyond ±1 are involved.

**Common reference (both channels):** A_1H + carbene, separated, 298.15 K, 1 atm.

- dG‡(N channel) = G(TS_N) − [G(A_1H) + G(carbene)] = (−61.470030) − [(−30.130647) + (−31.380198)] = **+25.61 kcal/mol**
- dG‡(O channel) = G(TS_O) − [G(A_1H) + G(carbene)] = (−61.448493) − [(−30.130647) + (−31.380198)] = **+39.13 kcal/mol**
- Δ = dG‡(O) − dG‡(N) = G(TS_O) − G(TS_N) = (−61.448493) − (−61.470030) = 0.021537 Eh × 627.509 = **+13.51 kcal/mol**
- Intrinsic barriers: dG‡ᴺ_int = G(TS_N) − G(N_ylide) = (−61.470030) − (−61.485180) = **+9.51 kcal/mol**; dG‡ᴼ_int = G(TS_O) − G(O_ylide) = (−61.448493) − (−61.470908) = **+14.07 kcal/mol**
- Products: ΔG_prod = G(P_O) − G(P_N) = (−61.493885) − (−61.505521) = **+7.30 kcal/mol** (P_N more stable)
- Ylide ordering: ΔG_ylides = G(N_ylide) − G(O_ylide) = (−61.485180) − (−61.470908) = **−9.11 kcal/mol**
- Tautomer: ΔG_taut = G(A_lactim) − G(A_1H) = (−30.124914) − (−30.130647) = **+3.60 kcal/mol**
- r2SCAN-3c electronic analogs: Δ = E(TS_O) − E(TS_N) = (−991.171293) − (−991.199363) = 0.028071 Eh = **+17.61 kcal/mol**; ΔE_prod = E(P_O) − E(P_N) = **+5.37 kcal/mol**; ΔE_ylides = E(N_ylide) − E(O_ylide) = **−17.24 kcal/mol**; ΔE_taut = **+3.45 kcal/mol**.

Electronic-energy barriers (xTB): TS_N lies 12.71 and TS_O 16.27 kcal/mol above their ylides; on the separated-precursor reference both TSs lie *below* the separated reactants (−58.94 and −45.41 kcal/mol), which is why the chemically meaningful discrimination uses the Gibbs surface with the translational/rotational cost of association included (the +25.61/+39.13 kcal/mol figures).

## 5. Chemical interpretation

The N preference has a clear electronic origin. Attack of the carbene at N1 (via the lactim tautomer) produces an ylide in which the negative charge can delocalize into the quinoxalinone π system through the C2–O bond, and the resulting N-ylide is a much deeper well (9–17 kcal/mol) than the O-ylide, in which the positive oxonium center sits on the ring oxygen and charge separation is less effectively delocalized. The [1,2]-H-shift saddle reached from the N-ylide is correspondingly lower on the common reference. Additionally, the final N-alkylated lactam P_N is a normal aromatic lactam, whereas the O-alkylated P_O is an aryl ether of an imidic/enol-type ring, which is 5–8 kcal/mol less stable. The tautomer penalty paid to reach the lactim (+3.60 kcal/mol) is far smaller than the ylide-depth advantage, so the N channel wins on every computed discriminator.

## 6. What this does and does not establish

The local comparison establishes that, *given the stated local precursor composition* (quinoxalinone + singlet ester-substituted carbene, closed-shell surfaces), N–C bond formation is preferred over O–C bond formation by 13.5–17.6 kcal/mol on the common reference, with the N-ylide deeper and P_N locally more stable. It does **not** establish whole-reaction selectivity, product populations, or yield, and it is conditional on the precursor/state assumptions: a triplet carbene, a radical pair, a diazo-adduct pathway, or strong preferential solvation of the more dipolar O channel in DCM could change the outcome. Upstream photochemistry (467 nm excitation, N2 extrusion, spin conversion, possible Wolff rearrangement) was not computed, per the task scope. The intrinsic H-shift barriers are method-sensitive (near-degenerate at r2SCAN-3c), so the channel discrimination is carried mainly by the relative ylide depths and tautomer energetics; the sign of every computed discriminator is nevertheless consistent.

## 7. File paths

- Final results: `report/results.json`, `report/report.md`
- Consolidated metrics: `outputs/summary_metrics.json`
- Thermochemistry: `outputs/thermo_results.json`, `outputs/thermo_table.csv` (managed job `job_12a2743e5c2548e9ae44abe4ec4d895e`)
- Optimized minima: `outputs/xtb_opt/*.xyz`, `outputs/xtb_opt2/*.xyz`, `outputs/irc/oylide_low_opt.xyz`
- Transition states: `outputs/ts_found/tsN_final.xyz`, `outputs/ts_found/tsO_v5_final.xyz`
- IRC: `outputs/irc/tsN_{forward_last,backward_first}.xyz`, `outputs/irc/tsO_{forward_last,backward_first}.xyz`, `outputs/irc/irc{N,O}_{fwd,bwd}_min.xyz`, trajectories `outputs/irc/*.trj`
- Approach scans (barrierless assignment): `outputs/execution_jobs/job_c78b895e98de48b9898a4561343dbf58/.../art_c8700c07919e4c7ab0fe23c7468d2316.json` (N), `outputs/execution_jobs/job_a2c67314396a4b7881a972fa02016b23/.../art_8cc7cfaea2084f2bb0dd0b8d8236be7b.json` (O)
- Hessians/frequencies: `outputs/execution_jobs/job_1a4879557b3543c9924eab8cd0bd07b2`, `job_1e563f940ad6424e9fa23ce4949dd32c`, `job_49d4c5d911524b06a4953e97f4becfc7`, `job_1d81f55f33064f4e9c1489afd81a4643`, `job_c3c79f677c2a4a26b565a876b6ee6574`, `job_029eb35dbfd945a79419b72a6a8092a0`, `job_48069ab041464c04ad568a75e1db2ed7`, `job_f48eab2f43354fb191f5811675921faa`, `job_fa1fec01b49f42529ca41206dfc5ee6f` (each under `outputs/calculate_hessian/xtb/<id>/`, containing `hessian` and `vibspectrum`)
- ORCA r2SCAN-3c single points: batch `batch_790af45e9e1d47af82b5be1d6734364d`, jobs `job_91d97be2fd4f42b09bd88c19cd1bce1e`, `job_915c19d02e0840a3bb891318d26d82bd`, `job_760336cbbda74e1aba546411dd7c46b4`, `job_ea9b652d403b436289dabcc72203619c`, `job_c9176763c9464f9b94132e5c7f253da5`, `job_75f007eae93c47ff901f384bb132fbf3`, `job_81428e3b7639425ba8aafcabc5fdefee`, `job_ff5dc5c289b549ceb9e215d104a08ce0`, `job_b2b45e4c737c421aa070545224a3e819`
- Structure/guess builders: `code/build_structures.py`, `code/build_guesses.py`, manifests `outputs/build_manifest.json`, `outputs/guess_manifest.json`
- TS guesses and search inputs: `outputs/ts_search_in/`, H-shift guesses `outputs/hts_guesses/`
- Failed TS search attempts (retained): jobs `job_2079a884b1094c9d97add9e99218d390` (ts_search_O_v1, drifted), `job_ac2b03d626664e00803ae25de99b5812` (O rev v1), `job_b262e99096c54bbe8d010a42f960ad39` (N rev), `job_27568df45e644147bde95486c044ec98` (O v2), `job_215d7db439af4f31ae5cc08f9ad9f30a` (O v3), `job_6024837e0f96412f9c4cf621261f1dfc` (O v4, near-converged, seeded v5)
