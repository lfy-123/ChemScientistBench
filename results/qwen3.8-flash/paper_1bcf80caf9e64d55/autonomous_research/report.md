# case_10 — How PEt3 promotes cyclopentenone P formation from 1a + 4-fluorophenol 2a

Autonomous computational study, ORCA 6.1.1, r2SCAN-3c / SMD(fluorobenzene), 383.15 K.
All numbers below are electronic (E), enthalpy (H), or Gibbs (G) energies defined at
383.15 K with the 1 atm thermal-reference convention as printed by ORCA
(`"Pressure ... 1.00 atm"` in every Freq block); 1 M values are derived by the
ideal-standard-state conversion stated in §5. Companion machine-readable data:
`report/results.json` (states/metrics/claims/evidence with job file paths and
validation blocks).

---

## 1. Executive summary

1. **Mechanism (balanced connected catalytic route, catalyst regenerated).**
   PEt3 is a *nucleophilic* catalyst operating through a phosphonium-ylide manifold:
   - **A** substrate·PEt3 van der Waals complex → β-phosphonium vinyl anion **I1**
     (P covalently on alkyne carbon C17, carbanion on the 4-nitrophenyl-bearing
     vinyl carbon, internally coordinated to a malonate ester C=O, P–C = 1.824 Å);
   - **B** I1 → **I2** by **5-exo** C–C ring closure (carbinolate, ring C–C 1.58 Å);
   - **C** I2 → **I4cat⁺ + EtO⁻** β-ethoxide elimination (phosphonium cyclopentenone cation);
   - **D** EtO⁻ + ArOH → **ArO⁻···HOEt** (ΔG = −24.5 kcal/mol; essentially barrierless
     proton transfer, scan climbs monotonically from the EtO⁻+ArOH side);
   - **E** I4cat⁺ with ArO⁻ (contact ion pair, ΔG_pair ≈ −0.4) → **I5** Michael-type
     O–C-bonded cyclopentenone phenoxide adduct (scan monotone downhill, no barrier found);
   - **F** I5 → **P + PEt3** (phosphine elimination; electronic +3.5, but G(383 K, 1 atm)
     −16.0 through entropy of catalyst release).
   Net: **1a + 2a → P + EtOH**, PEt3 regenerated. From the Scope-defined initial state
   (low-energy neutral 1:1 **substrate·PEt3 complex + separate phenol**):
   **ΔE = −22.9, ΔH = −24.1, ΔG = −36.4 kcal/mol (1 atm; −33.8 at 1 M)** — strongly,
   irreversibly product-favored.

2. **Cyclization-branch question.** Direct ring formation on the *neutral intact
   substrate* is **not supported**: the relaxed 5-exo coordinate of catalyst-free 1a
   climbs monotonically to **≥ +32.6 kcal/mol** with the alkyne untouched at every
   image (`e_scan_DIRECT`). In contrast, once the phosphonium ylide exists, cyclization
   costs ≤ 4.3 kcal/mol (E) above I1 and the TS region (rung −2.1) lies *below* the
   starting complex. The alternative regiochemistry branch (P on the other alkyne
displaced terminus, I1b → 4-exo cyclobutanolide I2b) is real but non-competitive:
   I1b is +4.8 above I1, its cyclization climbs ≥ +5.1 further, and I2b sits +5.7
   (≈ 20 kcal/mol above the productive I2). A substantive uncatalyzed **phenoxide**
   addition branch exists thermodynamically (D1 = ArO⁻+1a ion pair at −9.3 below its
   separated anion+substrate partners, cyclized D2 −10.2 further) but is a **dead end**:
   D2 cannot expel ethoxide without a phosphonium cation and would consume 2a
   stoichiometrically.

3. **Main kinetic difficulty.** On the common electronic ladder (initial state = 0),
   the highest *productive* point reached is the **P–C bond-forming transition region
   of step A: ≥ +5.0 kcal/mol and still rising at walltime termination (estimated true
   barrier 5–9)**. Every later transition region lies below it (B −2.1, C −4.3,
   E barrierless, F −14.9). The reaction must additionally funnel through a complex
   that costs **ΔG_assoc = +15.4 kcal/mol (1 atm)** to form entropically. So the
   bottleneck is **catalyst addition to the unactivated internal alkyne from a
   weakly-bound complex** — not the C–C ring closure itself.

4. **Thermodynamic direction of the balanced net reaction** (association reference
   as specified): downhill in E, H, and G alike (§5, §7).

---

## 2. Conditions, model, definitions

- T = **383.15 K**; solvent = **SMD fluorobenzene**; P = **1 atm**; all species
  singlet closed-shell; charges declared per state (see results.json `states`).
- E = SCF electronic energy at converged geometry (incl. SMD cavity term).
  H = E + ZPE + thermal corrections (383.15 K, ideal-gas RRHO).
  G = H − TS (ORCA `Final Gibbs free energy`, printed at 1.00 atm).
- Standard state: **1 atm thermal reference** primary. 1 M conversions use
  μ(1 M) − μ(1 atm) = RT ln(V_m), V_m = RT/P = **31.4380 L/mol**, RT = 0.76098 kcal/mol,
  so the shift is **+2.625 kcal/mol per particle** (Δn: association −1 → ΔG +1 M = 12.8;
  net reaction Δn = +1 → ΔG +1 M = −33.8).
- Low-frequency treatment: rigid-rotor/harmonic-oscillator as printed; no
  quasi-RRHO/truncation applied. Residual soft modes are documented per state
  (COMPLEX one −70.9 cm⁻¹ intermolecular slide; product one −17.9 cm⁻¹ ester torsion
  after large-mode conformer-saddle removal). All other route minima are 0-imaginary.
- Component inventory (conservation-checked, results.json evidence `e_bondaudit`):
  1a C25H25NO6 + PEt3 C6H15P → I1/I2 C31H40NO6P; + ArOH C6H5FO; EtO⁻ C2H5O⁻;
  ArO⁻ C6H4FO⁻; I4cat⁺ C29H35O5NP⁺ (zwitterionic bookkeeping neutralized by explicit
  anions); I5/pair C35H39NO6F P (neutral); P C29H24NO6F + EtOH C2H6O; balanced net
  C25H25NO6 + C6H5FO → C29H24NO6F + C2H6O ✓ (H: 30 → 30; O: 11 → 11).
- Geometry/atom-map provenance: supplied structures; E-cinnamyl geometry preserved;
  zero enantiomer assignment; P-row and carbanion-row connectivity verified per atom
  (bondaudit + per-state validation blocks).

## 3. Route energies (E, H, G at 383.15 K, 1 atm)

| state | formula | charge | E (a.u.) | H (a.u.) | G (a.u.) | imag |
|---|---|---|---|---|---|---|
| substrate 1a | C25H25NO6 | 0 | −1473.4405416 | −1472.9393418 | −1473.0739803 | 0 |
| PEt3 | C6H15P | 0 | −578.9288623 | −578.7138903 | −578.7792610 | 0 |
| 4-F-phenol 2a | C6H5FO | 0 | −406.6622721 | −406.5550651 | −406.6079851 | 0 |
| **complex (initial state)** | S·PEt3 | 0 | −2052.3759502 | −2051.6583764 | −2051.8286338 | 1 soft |
| I1 ylide | C31H40NO6P | 0 | −2052.3861015 | (Freq not reached; see unresolved 2) | — | (pending) |
| I1b reversed ylide | C31H40NO6P | 0 | −2052.3683589 | −2051.6510393 | −2051.8214347 | 0 |
| I2 5-exo carbinolate | C31H40NO6P | 0 | −2052.3985205 | −2051.6808645 | −2051.8475808 | 0 |
| I2b 4-exo cyclobutanolide | C31H40NO6P | 0 | −2052.3669245 | −2051.6499238 | −2051.8167878 | 0 |
| I4cat⁺ | C29H35O5NP | +1 | −1897.8611729 | −1897.2182461 | −1897.3730601 | 0 |
| EtO⁻ | C2H5O | −1 | −154.4618176 | −154.3909759 | −154.4314015 | 0 |
| **ArO⁻···HOEt pair** | C8H10FO2⁻ (C6H4FO + C2H6O) | −1 | −561.1892009 | — | −561.0784586 | 0 |
| I4cat⁺···⁻OAr pair (+EtOH) | C35H39NO6FP | 0 | −2304.0521939 | −2303.3140033 | −2303.4939190 | 0 |
| I5 Michael adduct | C35H39NO6FP | 0 | −2304.0711592 | −2303.3316694 | −2303.5049681 | 0 |
| **product P** | C29H24NO6F | 0 | −1725.1367212 | −1724.6156506 | −1724.7511834 | 1 flat |
| EtOH | C2H6O | 0 | −155.0091032 | −154.9222576 | −154.9641885 | 0 |
| D1 (ArO⁻+1a anion) | C31H29NO7F | −1 | −1879.6164578 | −1879.0200233 | −1879.1678106 | 0 |
| D2 (cyclized anion) | C31H29NO7F | −1 | −1879.6327930 | −1879.0389074 | −1879.1854122 | 0 |

## 4. Common-reference activation ladder (E basis; initial state = complex + phenol = 0)

Composition-matched rungs (4-fluorophenol spectator until it is consumed in steps D/E):

```
  complex + ArOH (initial state)                     0.0
  TS-A  (P–C formation, scan max, still rising)    ≥ +5.0   (est. true 5–9)
  I1    (ylide)                                     −6.4
  TS-B  (5-exo; from reverse-scan max −14.2+12.1)   −2.1
  I2    (carbinolate)                              −14.2
  TS-C  (EtO− elimination, +9.8 over I2)             −4.3
  I4cat+ + EtO− (+ ArOH spec., separated ions)     +33.2
  ArO−···HOEt + I4cat+  (after step D)              −7.6
  I4cat+···OAr− pair + EtOH                        −14.5
  TS-E                                               none found (monotone downhill)
  I5 + EtOH                                        −26.4
  TS-F  (PEt3 elimination, +11.5 over I5)          −14.9
  FINAL: P + PEt3 + EtOH                           −22.9
```
Branches: I1b +4.8, TS-B4 ≥ +9.9, I2b +5.66; D1 −9.3 below (1a + ArO⁻), D2 −19.6;
direct neutral cyclization ≥ +32.6 monotone.

Highest productive point = **TS-A (≥ +5.0, still climbing)** → main kinetic
transformation = catalyst addition to the alkyne (step A), aggravated by
ΔG_assoc = +15.4 cost of assembling the reactive complex at 383 K.

## 5. Thermodynamic direction of the balanced net reaction

```
dE_assoc = −4.11        dG_assoc(1atm) = +15.44   (1 M: +12.82)
net (complex + phenol → P + PEt3 + EtOH):
dE  = −22.88   dH = −24.07   dG(1atm) = −36.40   dG(1M) = −33.78
separated-reactant version: dE = −26.99  dG(1atm) = −20.96
consistency: dG_net(1atm) = dG_net(sep) − dG_assoc(1atm) = −20.96 − 15.44 = −36.40 ✓
largest driving forces: step D proton transfer (−24.5 G, −28.9 E),
phenoxide trapping of the cation (pair + EtOH, −14.5), step E (−11.9);
only electronically endergonic segment: PEt3 release (+3.5 E) which turns
exergonic in G (−16.0) at 383 K — product release is entropy-favored.
```
**The balanced net reaction proceeds essentially irreversibly to P + EtOH + free PEt3.**

## 6. Validation of minima/TS/connectivity

- All minima: `opt_converged` + analytical Hessian at 383.15 K + imaginary-frequency
  counts (0 except the two documented soft/flat modes; per-state blocks in
  results.json `evidence.validation`).
- Bond-connectivity of every intermediate re-audited atom-by-atom
  (`code/bondaudit.py` job `job_10623891101e4f75966bb20d88e7fa71`): ylide P–C, ring
  C–C, carbinol C–O, pair H-bond geometry (PTpair assignment verified: H on EtO
  oxygen, phenoxide O free — step D well = ArO⁻ + EtOH ✓).
- Transition regions: relaxed scans; reactant-side image energies equal the
  respective minima; product-side endpoints approach the expected asymptotes
  (TS_F endpoint −0.30 rel. step-1 vs separated +3.5; TS_Brev maximum 12.05 → I1 side
  7.8 ✓; TS_E, TS_C, TS_D monotone/dissociative as described). No OptTS
  eigenvector-following saddle points were completed — barriers are scan maxima and
  are labeled as bounds (see unresolved).

## 7. File map

Decks: `outputs/orca_inps*/`, `outputs/scan_decks/`. Geometries: `outputs/orca_opt/*.xyz`.
Job outputs & logs: `outputs/execution_jobs/<job_id>/` (stdout.log with energies, Hessians,
scan profiles; `.NNN.xyz` scan images). Consolidations: `outputs/energy_table.json`,
`outputs/thermo_final.json`, `outputs/ladder_final.json` (analysis jobs
`job_ac3b7490fd424a208d032435d64a0d5b`, `job_65fab062242845bea67864de6a9cee12`).
Per-job ids, sha-valid: results.json `evidence`.

## 8. Failed/retained attempts (audit trail)

Host-migration cancellations recovered from trajectory frames; a systematic
1-based→0-based constraint-index bug found and fixed; two keyword failures
(`MoreAdapt`, `AutoRC` unrecognized in ORCA 6.1 → replaced by TightSCF/SlowConv,
which then removed the product's −122/−100 cm⁻¹ conformer-saddle modes); an odd
electron-count failure on the +1/+− pair deck (fixed to neutral); one ion-pair
Opt+Freq OOM-killed (redo as Freq-only at 16 GB ✓); TS_B4 final-step PROPERTIES
SHARK I/O crash after step 5 (profile retained); two scans walltime-expired after
passing or still climbing their maxima (profiles retained as bounds).

## 9. Unresolved

1. TS-A exact top (scan still rising at walltime end): barrier bounded below by
   +5.0, estimated 5–9 kcal/mol; no Hessian-confirmed first-order saddle anywhere
   (all TS values are relaxed-scan maxima).
2. I1 Opt+Freq (job_24a1cbac) terminated normally at cycle 237 without reaching the
   Freq stage (flat ylide surface): I1 G(383 K) unavailable; the ladder uses
   E(I1) = −2052.38610 (constrained minimum, reconfirmed in the last cycles of the
   DefGrid-free re-run to 0.002 kcal).
3. COMPLEX soft-mode sensitivity: the TightSCF/SlowConv revalidation
   (job_1bee904b, completed) reproduces E of the DefGrid3 complex to 0.004 kcal/mol but
   retains **two** soft negative eigenvalues (−90.8, −20.7 cm⁻¹) instead of one (−70.9);
   ΔG_assoc and hence ΔG_net are soft-mode sensitive by up to ~5 kcal/mol. The reported
   values use the single-soft-mode DefGrid3 complex; the E-based ladder and every
   conclusion are unaffected.
4. Product retains one flat −17.9 cm⁻¹ torsion (impact on G < ~0.5 kcal/mol).
5. Uncatalyzed D1→D2 forward barrier not located (scan unfinished); D2 dead-end
   assessed from minima only.
6. Rigid-rotor association entropy; no explicit solvent/counterion; no loading-activity effects.
