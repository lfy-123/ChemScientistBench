# Competition in the methanol functionalization of siloxy cyclopropene S: formation of P1, P2 and P3

## Direct answer

**Formation preference and product stability favor the same outcome: P2.** The three neutral constitutional
isomers obey the Gibbs free-energy ordering **P2 < P3 < P1** (B3LYP-D4/def2-SVP, 298.15 K, gas phase,
harmonic RRHO):

| quantity | definition | value |
|---|---|---|
| ΔG(P2 − P3) | G(P2) − G(P3) | **−3.84 kcal/mol** |
| ΔG(P1 − P2) | G(P1) − G(P2) | **+9.69 kcal/mol** |
| ΔG(P1 − P3) | G(P1) − G(P3) | **+5.85 kcal/mol** |

Methanol capture of the cyclopropenyl-cation core of S is **barrierless for all three C–O connectivities**:
every relaxed point along the O···C approach lies 5.8–17.1 kcal/mol *below* the separated cation + methanol
asymptote. The upper brackets on the capture activation requirement (at O···C = 1.8 Å) are −5.81 (P1
channel), −12.91 (P2 channel) and −10.37 (P3 channel) kcal/mol relative to that asymptote. The
activation-energy differences are **ΔE‡(P2 − P3) = −2.54 kcal/mol** (E_ch2(1.8 Å) − E_ch3(1.8 Å)) and
**ΔE‡(P2 − P1) = −4.36 kcal/mol** (E_ch2(1.8 Å) − E_ch1(2.1 Å)), both favoring the P2 approach coordinate.
Because all three channels are barrierless, kinetic discrimination is weak; the computed energies support
**redistribution toward P2** (P1, P3 → P2) through the common, freely interconverting cationic pool, with
P2 acting as the thermodynamic sink. No exchange rates, time courses or equilibrium ratios were computed,
and none can be inferred from these energies alone.

## Mechanistic model (activation model and proton inventory)

Under the acidic MeOH/TMSCl medium (3 equiv MeOH, 5 mol% TMSCl, CH2Cl2, room temperature; acid
concentration and proton activity unspecified), the siloxy leaving group of S is scavenged as a silyl
ether. The proton inventory is modeled explicitly: the reactive intermediate is the **cyclopropenyl cation
M⁺** (C10H7F2⁺), obtained from S by removing the PhMe2SiO group together with one proton. M⁺ was located
as a genuine aromatic 2π cation minimum (ring: C=C 1.348 Å, C–C 1.392/1.395 Å; all frequencies real).

Each product then arises by methanol capture at one of the three ring carbons of M⁺:

- **channel P1** — O of MeOH attacks the ring carbon that bears phenyl in S → C(OMe)(Ph) connectivity of P1
- **channel P2** — O attacks the ring carbon that bears CHF2 in S → C(OMe)(CHF2) connectivity of P2
- **channel P3** — O attacks the vinylic CH carbon → CH(OMe) connectivity of P3

Capture is followed by C–O bond formation and proton transfer to the medium; the proton-transfer step is
not explicitly computed (its energetics depend on the unspecified acidity).

## Action sequence, software and parameters

1. **Structure generation** — RDKit ETKDG (seed 20261120) + MMFF relaxation for S, MeOH, TMSCl, P1, P2, P3
   and auxiliary byproducts (PhMe2SiOH, TMSOMe, TMSF), managed program `code/build_models.py`,
   `code/build_aux.py`, `code/build_aux2.py` (runtime `core`).
2. **xTB screening** — GFN2-xTB optimizations of all species (Action `optimize_geometry`, backend `xtb`,
   batch `batch_046b1a3c...`), used to seed DFT and as an independent ordering cross-check.
3. **DFT geometries** — B3LYP-D4/def2-SVP (def2/J auxiliary), `Opt TightSCF`, ORCA 6.1.1 native jobs
   (8 cores each) for S, P1, P2, P3.
4. **DFT frequencies** — analytic Hessians (`Freq`, 10 cores) at the optimized geometries; all species have
   zero imaginary frequencies. Thermochemistry at 298.15 K, 1 atm, harmonic RRHO (ORCA standard).
5. **Cation model** — M⁺ built by removing the silyl leaving group (with one proton) from optimized S;
   `Opt Freq` at B3LYP-D4/def2-SVP, charge +1, closed shell.
6. **Reactive complexes** — S + MeOH pre-complexes assembled with a managed placement script
   (`code/build_complexes.py`); unconstrained xTB relaxation of RC1 drifted into unphysical arene
   chemistry, so the pathway model switched to the cationic capture step.
7. **TS attempts** — OptTS runs from two guess families (jobs `job_1e93ff...`, `job_334a7f...`,
   `job_062492af...`) did not converge; a relaxed `%geom Scan` also stalled at the first step. The
   activation model therefore uses **relaxed constrained optimizations** along O···C at 3.0, 2.6, 2.3, 2.1
   and 1.8 Å for each channel (constraint `B targetC O dist C`, XTB2 initial Hessian).
8. **Adduct check** — unconstrained optimizations from the 2.1 Å points relaxed back to the ion–dipole
   complex (O···C ≈ 2.6–3.0 Å), confirming that no covalent oxonium minimum lies below the capture complex
   at this level.
9. **Final assembly** — managed analysis `code/final_analysis.py` producing `outputs/final_metrics.json`.

## Important intermediate results

### Formation pathway energies (cationic capture, B3LYP-D4/def2-SVP)

Reference (asymptote): E(M⁺) + E(MeOH) = (−583.905135 + −115.568191) Eh = **−699.473326 Eh**.

| O···C distance | channel P1 (E rel. asymptote) | channel P2 | channel P3 |
|---|---|---|---|
| 3.0 Å | −17.10 kcal/mol | −16.16 | −16.06 |
| 2.6 Å | −15.24 | −17.12 | −15.29 |
| 2.3 Å | −11.67 | −16.34 | −14.38 |
| 2.1 Å | −8.55 | −15.15 | −12.94 |
| 1.8 Å | −5.81 | −12.91 | −10.37 |

All values are **negative** (below the separated reactants) at every distance: methanol capture of the
cyclopropenyl cation has no enthalpic barrier above the cation + methanol asymptote for any of the three
C–O connectivities. Ion–dipole complexes are 16–17 kcal/mol deep. The P2 approach coordinate stays lowest
throughout; P1 rises most steeply (loss of benzylic-type stabilization as the ring distorts:
ring bonds at 1.8 Å: ch1 1.425/1.435/1.322 Å vs ch3 1.345/1.425/1.401 Å).

### Formation reaction energies (neutral, balanced closed-shell stoichiometry)

Reaction: **S + MeOH → Pi + PhMe2SiOH**

| product | ΔE(el) | ΔG(298 K) |
|---|---|---|
| P1 | +14.00 kcal/mol | +9.86 kcal/mol |
| P2 | +3.63 kcal/mol | +0.16 kcal/mol |
| P3 | +7.70 kcal/mol | +4.01 kcal/mol |

ΔG differences between the channels equal the neutral product ΔG differences because the reference
reactants and byproduct are common: P2 is essentially thermoneutral, P3 is +4.0 and P1 is +9.9 kcal/mol
uphill. A GFN2-xTB cross-check independently reproduces the ordering (P1 +8.70, P3 +2.57 kcal/mol
relative to P2).

### Arithmetic

- ΔG(P2 − P3) = [−699.012756 − (−699.006631)] Eh × 627.5095 = **−3.84 kcal/mol**
- ΔG(P1 − P2) = [−698.997310 − (−699.012756)] Eh × 627.5095 = **+9.69 kcal/mol**
- ΔG(P1 − P3) = [−698.997310 − (−699.006631)] Eh × 627.5095 = **+5.85 kcal/mol**
- ΔE‡(P2 − P3) = [−699.493900 − (−699.489854)] Eh × 627.5095 = **−2.54 kcal/mol**
- ΔE‡(P2 − P1) = [−699.493900 − (−699.486952)] Eh × 627.5095 = **−4.36 kcal/mol**
- Formation ΔG(Pi) = [G(Pi) + G(PhMe2SiOH)] − [G(S) + G(MeOH)]

(Electronic energies and G-corrections are listed per species in `outputs/final_metrics.json` and in the
evidence entries of `report/results.json`.)

## Interpretation: competition vs. stability

- **Formation preference (kinetic bracket):** all three C–O formation paths are barrierless ion–molecule
  captures; among them, the P2 coordinate is the lowest in energy at every constrained distance. The
  ordering of the approach profiles is P2 < P3 < P1.
- **Product stability (thermodynamic):** the neutral products follow the same ordering, P2 < P3 < P1
  (ΔG up to +9.7 kcal/mol for P1).
- **Same outcome:** formation preference and product stability point to the same product, **P2** —
  the methoxy substituent ends up on the ring carbon bearing the CHF2 group, with Ph and CHF2 transposed
  relative to P1.
- **Redistribution direction:** since capture is reversible and barrierless, any P1 or P3 formed can
  re-enter the common cationic pool and be re-trapped; the computed energies support net redistribution
  **toward P2** (the thermodynamic sink). This is a statement about the *direction* supported by the
  computed thermodynamics only — exchange rates, time courses and equilibrium ratios were not computed.
  In a 5-minute window with unspecified acidity, kinetic trapping of the initially formed isomer cannot
  be excluded by these energies alone.

## Method notes, definitions and simplifications

- All reported Gibbs energies are **G = E(DFT) + G_corr(harmonic RRHO)**, 298.15 K, 1 atm ideal-gas
  standard state, gas phase (no CPCM/SMD), single conformer per species, no frequency scaling, no
  quasi-harmonic correction. Electronic energies are the final SCF energies of the converged
  optimizations/frequency jobs.
- Charged formation states (M⁺, capture complexes, charge +1) are reported separately from the
  neutral-product quantities, with a common reference (M⁺ + MeOH asymptote) defined for the capture
  profiles.
- The activation model uses relaxed constrained optimizations (upper brackets), because no converged
  OptTS saddle could be located (see unresolved). The barrierless assignment is supported by a computed
  profile: every point of every channel lies below the defined asymptote reference.
- Atom mapping between the supplied `data/molecules.json` atom IDs and the calculation geometries was
  established from the mapped SMILES (S: C5=idx4, C6=idx5, C9=idx8, C16=idx15 heavy-atom indices in RDKit
  parse order); an early off-by-one mapping produced a misdirected complex and was corrected and re-run.

## Files

- `report/results.json` — structured models, states, metrics, claims, evidence, unresolved
- `outputs/final_metrics.json` — all metrics with definitions (managed analysis output)
- Geometries: `outputs/dft_opt/*.xyz` (S, P1, P2, P3), `outputs/dft_freq/*.xyz` (M⁺, MeOH, PhMe2SiOH,
  TMSOMe, TMSF), `outputs/constrained/C{1,2,3}_d{30,26,23,21,18}.xyz` (capture profiles),
  `outputs/xtb_opt/*.xyz` (xTB screening)
- Logs: `outputs/dft_freq/*.out`, `outputs/dft_opt/*.out`, `outputs/constrained/*.log`,
  `outputs/adducts/*.log`
- Native inputs: `code/orca_inputs/*.inp`
- Analysis programs: `code/build_models.py`, `code/build_complexes.py`, `code/constrained_rc.py`,
  `code/build_ts.py`, `code/build_ts2.py`, `code/build_ts3.py`, `code/build_aux.py`,
  `code/build_aux2.py`, `code/final_analysis.py`
