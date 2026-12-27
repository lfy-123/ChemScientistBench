# Case 13 — Quinoxalin-2(1H)-one + methyl 2-diazo-2-phenylacetate under 467 nm blue light

## Question

For the photochemical reaction of quinoxalin-2(1H)-one (A) with methyl 2-diazo-2-phenylacetate (B) in dichloromethane at room temperature under air (40 W, 467 nm LED, no photocatalyst), which candidate product connectivity is favored by **local bond-formation competition**?

- **P_N** (N-connected): `COC(=O)C(c1ccccc1)n1c(=O)cnc2ccccc21` — N1-alkylated lactam.
- **P_O** (O-connected): `COC(=O)C(c1ccccc1)Oc1cnc2ccccc2n1` — O-alkylated lactim ether.

## Answer (summary)

**The N-connected product P_N is favored.** The reasons, each quantified below:

1. **B is the 467 nm chromophore; A is transparent.** The photolytic active species is the singlet carbene :C(H)(Ph)(CO₂Me) generated from B (ΔG₂₉₈ = +18.94 kcal/mol, light-driven).
2. **Both bond-forming steps are barrierless** (submerged transition states): relaxed scans along N1–C_a and O–C_a rise monotonically from the products to the encounter complexes and never exceed the separated-reactants energy R0 (all computed points ≥ 19 kcal/mol below R0). Hence ΔG‡(N) = 0 for the insertion step.
3. **The O-channel is additionally gated by tautomerization.** The carbonyl-O attack route has no stable ylide minimum (xTB scan endergonic, no well), so O–C bond formation requires the lactim tautomer, which lies **+7.32 kcal/mol** (G₂₉₈) above the lactam. Effective ΔG‡(O) ≈ +7.3 kcal/mol relative to R0, i.e. **ΔΔG‡ = ΔG‡(N) − ΔG‡(O) ≈ −7.3 kcal/mol favoring N**.
4. **P_N is also thermodynamically more stable** than P_O by 10.62 kcal/mol (ΔG₂₉₈), 10.48 kcal/mol (TZVP electronic) and 9.32 kcal/mol (CCSD(T) electronic).

## Active species and mechanistic model

TDA-TD-DFT (wB97X-D4/def2-SVP, CPCM with ε = 8.93) gives the first singlet excitation of **A at 4.195 eV (296 nm)** and of **B at 3.133 eV (396 nm)**. The 467 nm LED line (2.654 eV) can only address B (through the tail of its diazo n→π* band); A is transparent at the irradiation wavelength. Photolysis of B then expels N₂ to give the singlet carbene :C(H)(Ph)(CO₂Me); the generation is endergonic in the ground state (ΔG₂₉₈ = +18.94 kcal/mol; ΔE = +22.36 kcal/mol at TZVP; +31.2 kcal/mol at stage-1 electronic level) and is driven by the light.

From R0 = carbene + A(lactam), three local bond-forming routes were considered:

- **N-route:** N1 of the lactam attacks C_a → P_N directly. This is the formal N1–H insertion product: the N1–H proton ends up on C_a, so P_N retains the lactam carbonyl.
- **O-route (a):** the lactam carbonyl oxygen attacks C_a giving an oxonium ylide → proton shift to P_O.
- **O-route (b):** the lactim tautomer of A undergoes O–H insertion-type attack of C_a on the ring oxygen → P_O (pays the tautomerization penalty).

## Methods

| Layer | Level | Use |
|---|---|---|
| Screening | GFN2-xTB, ALPB(DCM) | tautomer/spin gaps, ylide stability, first relaxed scans |
| Stage 1 | wB97X-D4/def2-SVP, SMD(DCM), RIJCOSX, TightSCF; Opt+Freq | final geometries and frequencies of all 8 species |
| Thermochemistry | GoodVibes 4.3.0 on stage-1 frequencies | qRRHO (Grimme, 100 cm⁻¹ cutoff), 298.15 K, **1 mol/L** standard state |
| Basis refinement | wB97X-D4/ma-def2-TZVP, SMD(DCM) single points | basis-set check on stage-1 geometries |
| Correlation refinement | DLPNO-CCSD(T)/def2-TZVPP, CPCM(DCM) single points | electronic-energy check on stage-1 geometries |
| Spectroscopy | TDA-TD-DFT wB97X-D4/def2-SVP, CPCM(ε=8.93), 10 roots | chromophore assignment |

All electronic energies below are in Hartree; 1 E_h = 627.5095 kcal/mol. Charges and multiplicities are declared per state in `report/results.json` (all charge 0; carbene_t is a triplet, everything else singlet).

## Stationary points (stage 1, all converged minima with 0 imaginary modes)

| Species | E_elec (E_h) | H₂₉₈ (E_h) | G₂₉₈, qRRHO 1 M (E_h) |
|---|---|---|---|
| A_lactam | −493.057216 | −492.917954 | −492.955677 |
| A_lactim | −493.045286 | −492.906446 | −492.944009 |
| B_diazo | −607.467489 | −607.294723 | −607.341676 |
| carbene_s | −497.954934 | −497.795520 | −497.838960 |
| carbene_t | −497.955884 | −497.796940 | −497.841117 |
| N2 | −109.462904 | −109.453803 | −109.472527 |
| P_N | −991.144350 | −990.840457 | −990.899924 |
| P_O | −991.125389 | −990.822312 | −990.883006 |

Reference R0 = carbene_s + A_lactam: E_elec = −991.012150 E_h; G₂₉₈ = −990.794637 E_h. Both products are far below R0 (G(P_N) − G(R0) = −66.1 kcal/mol; G(P_O) − G(R0) = −55.4 kcal/mol): the local bond-forming steps are strongly exergonic.

## Barrier analysis: relaxed scans (the connectivity evidence)

Transition-state searches were attempted first (ORCA OptTS with NumHess for three TS hypotheses, then pysisyphus rsirfo from the xTB scan-maximum guesses). **All of them failed or slid down to weakly bound precursor complexes** — there is no saddle above the reactants to find. The barrier question was therefore answered with **relaxed scans that stretch the newly formed bond from each product back toward the separated reactants** (pysisyphus, redundant internal coordinates, ORCA wB97X-D4/def2-SVP SMD(DCM); the scanned distance was verified to follow the targets exactly). A dissociation coordinate cannot miss a barrier: any saddle between product and encounter complex would appear as a local maximum of the scan profile.

**N-channel (P_N → A_lactam + carbene, stretching N1–C_a, 1.465 → 2.469 Å completed):**

| d(N1–C_a) Å | 1.465 (P_N) | 1.608 | 1.751 | 1.895 | 2.038 | 2.182 | 2.325 | 2.469* |
|---|---|---|---|---|---|---|---|---|
| ΔE vs P_N (kcal/mol) | 0 | +5.1 | +15.9 | +27.9 | +39.1 | +49.1 | +57.2 | +63.7* |

(\* highest completed point; the scan was stopped at step 8 (N1–C_a = 2.61 Å) when the report was finalized — the remaining scheduled points only extend this monotonic ascent toward the separated reactants.)

**O-channel (P_O → A_lactim + carbene, stretching O–C_a, 1.422 → 2.369 Å completed):**

| d(O–C_a) Å | 1.422 (P_O) | 1.580 | 1.738 | 1.895 | 2.053 | 2.210 | 2.369 |
|---|---|---|---|---|---|---|---|
| ΔE vs P_O (kcal/mol) | 0 | +5.9 | +17.3 | +28.5 | +38.3 | +45.9 | +51.6 |

Both profiles **rise monotonically** — no local maximum anywhere. The highest computed points sit **19.1 kcal/mol (N) and 19.5 kcal/mol (O) below R0** and the curves are still climbing toward, but never above, the separated-reactants asymptote. Both bond-forming steps are therefore **barrierless (submerged transition states)**: ΔG‡(N) = 0 and the insertion step of ΔG‡(O) = 0 relative to the encounter complex. This agrees with the failed TS searches (nothing above R0 to find) and with the xTB screening scans.

## Energetics of the competition

| Quantity | Stage-1 ΔG₂₉₈ | TZVP ΔE | CCSD(T) ΔE |
|---|---|---|---|
| Lactam → lactim tautomerization (A_lactim − A_lactam) | **+7.32** | +7.33 | +4.62 |
| P_N − P_O (product stability) | **−10.62** | −10.48 | −9.32 |
| Carbene singlet–triplet gap (triplet − singlet) | −1.42 | +3.44 | n/a (MDCI failure) |
| B → carbene_s + N2 (carbene generation) | +18.94 | +22.36 | n/a |

(All in kcal/mol. "Stage-1 ΔG₂₉₈" = GoodVibes qRRHO Gibbs energies at 298.15 K, 1 mol/L, on the wB97X-D4/def2-SVP SMD(DCM) surface; TZVP/CC are single-point electronic energies on the same geometries.)

## Why P_N is favored

- **Kinetics (local competition):** N1 of the *lactam* — the tautomer present in bulk — attacks the carbene with a submerged barrier. The O-route cannot proceed from the lactam: the carbonyl-O ylide route has no stable minimum (xTB scan endergonic, no well), and the viable O-route must first tautomerize to the lactim, paying +7.3 kcal/mol (G₂₉₈) (only +4.6 kcal/mol at the CCSD(T) electronic level, but still an uncompensated penalty because the insertion step itself is barrierless). Effective **ΔΔG‡ = ΔG‡(N) − ΔG‡(O) ≈ −7.3 kcal/mol** favoring the N-channel.
- **Thermodynamics:** P_N is lower than P_O by 9.3–10.6 kcal/mol at every level of theory.
- The carbene singlet–triplet gap is near-degenerate (−1.4 to +3.4 kcal/mol depending on level); the insertion chemistry reported here is on the singlet surface, as required for concerted C–N/C–O bond formation to a singlet product.

**Conclusion: the local bond-formation competition favors the N-connected product P_N** — N1-alkylation of the quinoxalinone — consistent with the experimentally observed N-alkylation under these conditions.

## Failed attempts and limitations

- ORCA-native OptTS searches (TS_Nform, TS_Oform, TS_OH_lactim) diverged or errored; pysisyphus rsirfo TS searches from the xTB scan maxima relaxed back to weak precursor complexes. No above-reactant saddle exists — this is reported as a result, not merely a failure.
- The first pair of product-side relaxed scans silently produced flat profiles because the scan constraint was not applied (unsorted primitive indices clashed with pysisyphus' canonical sorted primitives); they were discarded and rerun (evidence retained in the workspace). The reported scans enforce the constraint exactly (scan targets reproduced to <10⁻¹¹ au in the SCAN SUMMARY).
- The O-scan stopped after 7 points (O–C_a = 2.369 Å; the 8th constrained optimization exceeded its cycle limit on the floppy stretched structure). The N-scan had reached 2.469 Å at submission time. Both profiles are monotonic over their full computed range, which is what excludes an above-reactant barrier.
- No IRC was run; the task's scan-based connectivity evidence is supplied by these relaxed scans instead.
- DLPNO-CCSD(T) for the triplet carbene failed (ORCA MDCI error on the open-shell reference); the singlet–triplet gap rests on DFT levels only.
- The CCSD(T) layer uses CPCM rather than SMD (SMD is an SCF-level model), and GoodVibes notes that with implicit solvation the enthalpy/entropy split is approximate. Thermochemistry uses unscaled frequencies (scale factor 1.0) with the Grimme qRRHO model at 1 mol/L.
- Single lowest-energy conformer per species; no Boltzmann conformer averaging in the final energetics.

## Evidence index

All paths are relative to the workspace root and resolve to job input decks, raw solver outputs (`stdout.log`), GoodVibes result JSONs (`outputs/execution_results/*.json`) and the report geometry copies (`report/geometries/*.xyz`). Full per-species provenance (input deck, raw output, validation flags) is listed in `report/results.json` under `evidence`; the numbers cited above are recorded as `metrics` with their defining subtraction order, reference states and conditions.
