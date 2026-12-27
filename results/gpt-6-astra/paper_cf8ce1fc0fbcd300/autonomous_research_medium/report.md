# Methanol functionalization of siloxy cyclopropene S

## Main result

The neutral products are ordered **P2 < P3 < P1** in Gibbs free energy at 298.15 K in dichloromethane. For formation, the computed conditional barriers from a common cyclopropenium-cation reference are **P3 12.338, P2 12.693, and P1 16.843 kcal mol⁻¹**. Thus the nominal barrier order is P3 < P2 < P1, but P2 and P3 differ by only **+0.354 kcal mol⁻¹** when defined as ΔG‡(P2) − ΔG‡(P3). Both comparisons put P1 behind P2/P3, while the P2/P3 order reverses between formation and neutral-product stability. Treat the P2/P3 barrier ranking as near-degenerate, not as a reliable kinetic selectivity prediction.

The activation numbers are conditional capture free energies, not full barriers from neutral S. The active-state model is Cat⁺ + 2 MeOH, total charge +1 and singlet. This uses the acid-activated cyclopropenium as the common precursor and does not assign an experimental proton activity. P1 and P2 use explicit two-methanol proton-relay saddles. The P3 saddle contains one reacting methanol; a free spectator methanol is included on its TS side and cancels in the common-reference subtraction.

## Methods and pathway evidence

Mapped molecular graphs were used to preserve the supplied connectivities. Neutral conformers were screened with RDKit ETKDG/MMFF, optimized and frequency-checked with ORCA 6.1.1 at r2SCAN-3c/SMD(dichloromethane), and evaluated with wB97X-D4/def2-TZVPP single-point energies plus r2SCAN-3c thermal corrections. Transition structures were optimized with r2SCAN-3c/SMD and checked by harmonic frequencies and normal-mode assignment. The thermochemistry uses 298.15 K, a 1 M ideal-solution standard state, harmonic ZPE and thermal enthalpy, and a 100 cm⁻¹ entropy floor for the primary values; the imaginary TS mode is excluded from thermal sums. Calculations at 0 and 50 cm⁻¹ floors, r2SCAN-only neutral comparisons, multiple product conformers, and mode-displacement endpoint checks provide sensitivity and connectivity checks. No barrierless channel is assigned.

Chemical numbering and atom IDs in `data/molecules.json` are distinct. The retained mapping (chemical C1/C2/C3/O to JSON atom IDs) is S 9/5/16/4; P1 3/10/14/2; P2 7/3/14/2; P3 4/11/3/2. It preserves which ring carbon bears the methoxy oxygen in each isomer.

For P1, the two-methanol-assisted saddle has one C–O-forming imaginary mode at −179.4 cm⁻¹ and a forming C–O distance of 1.934 Å. Its product-side displacement optimizes to a proton-bound, C–O-bonded minimum at 1.532 Å with no imaginary modes. For P2, the corresponding saddle has one C–O-forming mode at −115.8 cm⁻¹ and a C–O distance of 2.058 Å; displacement toward product gives a bonded minimum at 1.493 Å, while the other sign gives a contact/dissociated minimum at 2.421 Å. These endpoints substantiate the C–O connectivity assignment. The local small-step IRCs did not establish an end-to-end link to separated Cat⁺ and methanol, so the reported values remain conditional saddle heights rather than validated global reaction paths.

For P3, a one-methanol saddle was optimized with one C–O-forming imaginary mode at −120.88 cm⁻¹ and C–O distance 1.826 Å. Mode displacement toward product reaches a validated proton-bound bonded minimum (C–O 1.617 Å; no imaginary modes). The opposite-direction endpoint is a nonbonded contact state (C–O 2.471 Å); it does not establish a connection to separated Cat⁺ + MeOH. The P3 small-step IRC also remained local. A separate two-methanol P3 saddle refinement did not converge geometrically and is excluded.

The barrier definition and arithmetic are:

- P1/P2: Cat⁺ + 2 MeOH → TS(P_iH⁺), with ΔG‡(P_i) = G(TS_i) − G(Cat⁺) − 2G(MeOH).
- P3: Cat⁺ + MeOH → TS(P3H⁺), plus a free spectator MeOH on the TS side; ΔG‡(P3) = [G(TS_P3) + G(MeOH)] − [G(Cat⁺) + 2G(MeOH)].
- Using the same composite G reference: ΔG‡(P1) = 16.8433, ΔG‡(P2) = 12.6927, ΔG‡(P3) = 12.3384 kcal mol⁻¹. Then ΔG‡(P2) − ΔG‡(P3) = 12.6927 − 12.3384 = **+0.3543 kcal mol⁻¹**; ΔG‡(P2) − ΔG‡(P1) = 12.6927 − 16.8433 = **−4.1506 kcal mol⁻¹**.

At the 0/50/100 cm⁻¹ entropy floors, P2−P3 barriers are +0.288/+0.153/+0.354 kcal mol⁻¹, respectively; P2−P1 are −3.995/−3.789/−4.151 kcal mol⁻¹. The P2/P3 order is nominally consistent across these floors, but the difference is much smaller than plausible uncertainty from method, conformer and reaction-model choice. Only one composite method was used for the barriers.

## Neutral product thermodynamics and redistribution

At the primary 100 cm⁻¹ floor, the neutral-product differences are:

- G(P2) − G(P3) = **−2.5521 kcal mol⁻¹**
- G(P1) − G(P2) = **+7.1374 kcal mol⁻¹**
- G(P1) − G(P3) = **+4.5852 kcal mol⁻¹**

These are neutral-product Gibbs energies and are kept separate from the charged P_iH⁺ capture states. The three differences are from the same composite method, solvent, temperature and standard state. The ordering is also obtained with the tested r2SCAN-only comparison and across the 0/50/100 cm⁻¹ entropy treatments, though the gaps vary.

Consequently, formation and stability broadly disfavor P1 relative to P2/P3, but they do not give the same full ordering: the capture barriers put P3 slightly below P2, while neutral stability favors P2 over P3 by 2.55 kcal mol⁻¹. If exchange among neutral products is chemically accessible, these thermodynamics support redistribution from P1 toward P2 and P3, and from P3 toward P2. They do not establish that exchange occurs, how quickly it occurs, or any time course, equilibrium ratio or product distribution. The stated MeOH/TMSCl conditions are acidic, but the acid concentration and proton activity were not specified; no experimental selectivity is inferred.

## Evidence files

- Neutral energies, state ledger and connectivity audit: [neutral_comparison.json](../outputs/neutral_comparison.json), [state_energy_ledger.json](../outputs/state_energy_ledger.json), [connectivity_validation.json](../outputs/connectivity_validation.json).
- P1/P2 TS input decks, optimized geometry references, frequency/mode evidence and common-reference barrier table: [P1 native input](../outputs/execution_jobs/job_ca75b215114f439dbd35c0ddc6c54271/input.inp), [P2 native input](../outputs/execution_jobs/job_ea51e73546c74101a08999c0df1608c6/input.inp), [P1/P2 mode analysis](../outputs/execution_jobs/job_0fa8a81f5ced41b79932f05731e62d4c/outputs/modes.json), [P1/P2 barrier comparison](../outputs/execution_jobs/job_1b7b62e0532e42c19928df496ec993c2/outputs/formation_comparison_A12.json).
- P1/P2 endpoint geometries and vibrational/connectivity audit: [endpoint states](../outputs/execution_jobs/job_1299cf3249854d6ebe31eb58c147bfc4/outputs/ts_downhill_endpoint_states.json).
- P3 saddle and activation analysis: [P3 TS input](../outputs/execution_jobs/job_952a6faee48a4b62a51841288b6cc66d/input.inp), [P3 TS thermochemistry and frequencies](../outputs/execution_jobs/job_e4be2b268d6c4f959e525d56e2c56b8c/outputs/P3H_TS_thermo.json), [P3 composite barrier](../outputs/execution_jobs/job_e8962357f3464e1ebb0a5d8034e98a17/outputs/P3_refined_activation.json), [P3 product-side endpoint](../outputs/execution_jobs/job_985129175a414db09e18903c9b214140/outputs/P3H_F_endpoint_thermo.json).
- Managed arithmetic and sensitivity aggregation: [final_energy_audit.json](../outputs/execution_jobs/job_d15627a122904b7fb5c4550018d3e44f/outputs/final_energy_audit.json).
- Full structured evidence and unresolved scope: [results.json](results.json).

Native ORCA logs, input XYZ files and geometries are retained under the corresponding `outputs/execution_jobs/<job_id>/` folders. The structured submission records their specific paths and validation outcomes.
