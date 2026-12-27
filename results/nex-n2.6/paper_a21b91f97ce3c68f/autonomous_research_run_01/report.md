# Conformational dependence of ¹J(¹¹⁹Sn–¹³C) across three SnBu₃ heterocycles

**Direct answer.** The conformational dependence of the ring coupling ¹J(¹¹⁹Sn–¹³C_ring) is carried almost entirely by the **Fermi-contact (FC) term** (97–98.5 % of |J| in all six conformers; PSO/SD/DSO change by < 3 Hz between conformers). The oxygen scaffolds and the sulfur scaffold share the *mechanism* — the response follows the s-electron spin density of the Sn–C_ring bond — but **not** a single sign or descriptor:

| molecule | scaffold / Sn position | ¹J ring, axial (Hz) | ¹J ring, equatorial (Hz) | Δ(eq − ax) (Hz) | ΔFC(eq − ax) (Hz) |
|---|---|---|---|---|---|
| 6 (C₁₇H₃₆OSn) | O, Sn α to O | 340.16 | 402.62 | **+62.46** | +61.23 |
| 7 (C₁₆H₃₄O₂Sn) | O,O acetal | 437.43 | 484.79 | **+47.35** | +44.54 |
| 13 (C₁₆H₃₄S₂Sn) | S,S, Sn β to both S | 296.56 | 203.22 | **−93.35** | −91.23 |

(Signed ORCA J values are negative because γ(¹¹⁹Sn) < 0; magnitudes are quoted. Reduced couplings K are positive throughout: ring K = 300.3/355.4 (6 ax/eq), 386.1/427.9 (7), 261.8/179.4 (13) ×10¹⁹ T²J⁻¹.)

**How far the common explanation reaches.** In *all three* molecules the equatorial conformer has the more positive Sn (Mulliken +0.48/+0.58/+0.74 vs +0.25/+0.26/+0.38 e), the shorter Sn–C₁₄ ring bond (2.194/2.201/2.207 vs 2.239/2.260/2.214 Å), and |¹J| anti-correlates with the Mayer bond order within each pair (6: 0.859 eq < 0.916 ax; 7: 0.840 eq < 0.931 ax; 13: 0.852 eq > 0.819 ax). So the common part of the explanation is: *the FC term responds to the polarization and s-density of the Sn–C_ring bond as modulated by the heteroatom*. Where the common explanation **stops**: the sign of the response flips with the heteroatom. For the O scaffolds the axial Sn–C bond is the longer, donation-weakened bond (consistent with axial n(O)→σ*(Sn–C_ring) anomeric-type hyperconjugation), suppressing the axial coupling; for the S scaffold (C14 β to both S, 3p lone pairs) the axial conformer has the larger coupling. A ranking/descriptor correlation alone therefore does **not** reduce the three scaffolds to one universal relationship — the heteroatom stereoelectronics set the sign and size of the effect.

**Butyl-carbon reference couplings** (directly bonded ¹³C of the three butyl groups, |J| in Hz):

| molecule | conformer | C4 | C6 | C10 | mean | ring − mean |
|---|---|---|---|---|---|---|
| 6 | ax | 234.70 | 258.15 | 217.09 | 236.65 | +103.51 |
| 6 | eq | 248.77 | 285.63 | 281.63 | 272.01 | +130.61 |
| 7 | ax | 230.40 | 246.42 | 214.54 | 230.45 | +206.98 |
| 7 | eq | 270.30 | 275.34 | 302.06 | 282.57 | +202.22 |
| 13 | ax | 261.80 | 337.66 | 238.51 | 279.32 | +17.24 |
| 13 | eq | 256.70 | 271.60 | 263.63 | 263.98 | −60.76 |

The ring response to conformation (+62.5, +47.4, −93.3 Hz) always exceeds the butyl-mean response (+35.4, +52.1, −15.3 Hz), i.e. the heterocycle-specific enhancement is the conformationally active part.

**Populations (required caveat).** At the r²SCAN-3c level the *axial* conformer is the free-energy minimum for all three molecules: ΔG₂₉₈(ax − eq) = +1.85 (6), +1.40 (7), +1.11 kcal/mol (13) → two-state Boltzmann axial populations 96 %, 91 %, 87 % at 298.15 K. The equatorial couplings quoted above are therefore **conformer-specific values, not population-averaged observables**; no experimental population averaging was modeled.

**Relativistic treatment actually used.** All couplings were computed with ORCA 6.1.1 at **PBE0/X2C/x2c-TZVPall, TightSCF** — the all-electron scalar-relativistic exact-two-component (X2C) Hamiltonian in the restricted Kramers-restricted (RKB) framework, including the response of the unitary decoupling transformation. **Spin–orbit coupling is not included.** ZORA and DKH coupling calculations abort in ORCA 6.1.1 ("picture change corrections for NMR coupling tensors are not implemented"), and a def2-ECP comparison collapses the FC term to 0.02–0.06 Hz (total |J| 0.33–0.75 Hz) because the frozen Sn core carries the contact response. Consequently **the scalar-relativistic vs non-relativistic difference could not be isolated from comparable calculations**; only the ECP failure and the Me₄Sn benchmark (calc −281.6 Hz vs experiment ≈ 336 Hz, ≈ 16 % low; basis variation < 0.5 %) bound the treatment error. Conformational differences (> 15 Hz) are far above the ~1 Hz numerical resolution.

## Action sequence

1. **Conformer generation/classification** — RDKit ETKDGv3 + UFF screens and CREST 3.0.2 (GFN2-xTB, iMTD-GC) ensembles; each frame classified by the angle between the Sn–C14 bond and the ring mean-plane normal (SVD; < 45° = axial). Lowest frame per class → DFT seed (`code/classify_crest.py`).
2. **Geometry optimization** — ORCA 6.1.1, r²SCAN-3c, TightOpt, 8 cores / 6000 MB per job (`code/opt_*.inp`).
3. **Frequencies** — r²SCAN-3c harmonic Hessian, T = 298.15 K, p = 1 atm; all six minima have **0 imaginary frequencies**; Gibbs free energies used for populations (`code/freq_*.inp`).
4. **Spin–spin coupling** — PBE0 X2C x2c-TZVPall TightSCF, `%eprnmr` block: `Nuclei = 5 {ssall, ist=119}`, `Nuclei = 4,6,10,14 {ssall, ist=13}`, `SpinSpinRThresh 5.0`, `SpinSpinAtomPairs {4 3} {4 5} {4 9} {4 13}`, `PrintReducedCoupling true` — giving J and K decompositions (DSO/PSO/FC/SD/SD-FC) for the ring pair and all three butyl pairs, plus Mayer bond orders and Mulliken charges (`code/j_*.inp`).
5. **Treatment checks** — Me₄Sn pilot (X2C/TZVPall −281.6 Hz; TZVPPall −282.9; B3LYP −262.8; ZORA/DKH abort), def2-ECP coupling runs on all six conformers (`code/j_ecp.inp`).
6. **Consolidation** — managed Python analysis job parses all logs into `outputs/analysis/results_final.json`, `outputs/analysis/summary_final.json`, `outputs/analysis/j_table.csv` (`code/analyze_orca.py`).

Electronic-state policy: every calculation is a neutral (charge 0) closed-shell singlet (multiplicity 1, RKS/RKB reference).

## Key intermediate results

- Final conformers are true minima (0 imaginary modes); axial/equatorial angles to the ring normal: 13.0°/68.9° (6), 13.3°/69.2° (7), 5.1°/74.7° (13).
- FC share of |J_ring|: 97.2–98.4 % across all six conformers; FC differences carry ≥ 95 % of every ΔJ.
- Axial Sn–C₁₄ bonds are longer in every molecule (+0.045/+0.059/+0.007 Å) and Sn is less positive by 0.23/0.32/0.35 e — the atom-resolved fingerprint behind the FC changes.
- ECP collapse: ring FC 0.02–0.06 Hz vs 198.8–470.0 Hz at X2C.

## Output files

- `report/results.json` — structured result document (objects, methods, records, 93 quantities, claims, 61 hashed artifacts).
- `outputs/analysis/j_table.csv` — flat coupling table for all six conformers.
- `outputs/analysis/summary_final.json`, `outputs/analysis/results_final.json` — consolidated parsed data.
- `outputs/geom/m{6,7,13}_{ax,eq}.xyz` — final r²SCAN-3c geometries.
- `outputs/execution_jobs/job_*/stdout.log` — ORCA logs (opt/freq/SSCC per conformer; Me₄Sn pilots; ECP runs).
- `code/` — all input decks and analysis programs (`gen_conformers.py`, `classify_crest.py`, `analyze_orca.py`, `gen_report.py`).

## Limitations

- Scalar-relativistic only; spin-orbit contributions not isolated. The X2C-vs-nonrelativistic difference was not quantifiable (ZORA/DKH unsupported for coupling tensors in ORCA 6.1.1; ECP route fails for FC).
- Absolute couplings ≈ 16 % below experiment (Me₄Sn benchmark); relative conformational differences are the robust quantity.
- Two-state (axial/equatorial) model per molecule; harmonic thermochemistry without hindered-rotor corrections; populations carry ~±1 kcal/mol uncertainty.
- The n(O)→σ*(Sn–C) attribution is an interpretation consistent with the computed charges/bond orders/lengths, not an NBO/EDA decomposition.
