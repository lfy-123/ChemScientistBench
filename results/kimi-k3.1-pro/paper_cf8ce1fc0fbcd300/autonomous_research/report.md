# Case 03: competing methanol functionalization of siloxy cyclopropene S

## Scope and principal conclusions

The calculations start from a **pre-activated, desilylated cyclopropenium model** derived from S; upstream photochemistry is not considered. They address the three C–O bond-forming steps and the relative Gibbs energies of the three neutral products at 298.15 K in SMD(dichloromethane). The selected model gives the following conclusions:

- **Formation-channel preference:** P2 has the lowest computed C–O formation barrier, narrowly below P3 and substantially below P1.
- **Neutral-product thermodynamics:** the stability order from lowest to highest Gibbs energy is **P2 < P3 < P1**.
- Thus the selected kinetic and thermodynamic orderings agree. If an acid/base-mediated interconversion pathway exists, redistribution toward P2 is thermodynamically downhill. No product-interconversion rate, time course, or equilibrium product ratio was computed.

The P2/P3 separation is small and method/conformer sensitive. It must not be converted into an experimental product ratio without a fuller kinetic and speciation model.

## Molecular assignment and activation model

The supplied atom map identifies C5 as the CHF2-bearing siloxy carbon, C9 as the phenyl-bearing alkene carbon, and C16 as the remaining ring CH. The activated core used for all three barrier calculations is

`[C+:5]1([CH:6]([F:7])[F:8])[C:9](phenyl)=[CH:16]1`

plus methanol. Its formula is C10H8F2+ and its optimized structure is a vibrational minimum with three ring bonds of 1.3760, 1.3798, and 1.3480 Å. This is a consistent **model of activation**, not a claim that a fully dissociated cyclopropenium ion is the dominant species in the reaction flask.

A direct graph-isomorphism check established that the previously named `QH_C9attack` intermediate and P1H are the same constitution. Therefore:

| Product | Newly formed C–O bond | Direct adduct |
|---|---|---|
| P1 | methanol O–C9 (phenyl-bearing carbon) | P1H |
| P2 | methanol O–C5 (CHF2-bearing carbon) | P2H |
| P3 | methanol O–C16 | P3H |

No CHF2/phenyl substituent exchange is required to form P1.

All formation states have total charge +1 and multiplicity 1. The proton inventory is fixed as

`CORE(+1) + CH3OH(0) -> TS(+1) -> PnH(+1)`.

The final neutral products Pn(0) are treated separately. Their thermodynamic comparison must not be mixed directly with the charged formation states. The O-protonated substrate model I2 was also optimized as a minimum (`E = -660.4460220912 Eh`, `G = -660.319629 Eh`, no imaginary frequencies), but the S-to-I2-to-CORE activation sequence and final deprotonation kinetics were not computed. Because acid concentration and proton activity are unspecified, the calculations do not supply an absolute experimental proton-transfer free energy.

## Computational model

Primary calculations used Gaussian 16 C.01:

- ωB97XD/def2-SVP;
- SMD(dichloromethane);
- tight SCF and geometry optimization;
- ultrafine integration grid;
- analytic vibrational frequencies;
- 298.15 K, 1 atm Gaussian thermochemistry;
- unscaled rigid-rotor/harmonic-oscillator thermal contributions.

Neutral products have charge 0, multiplicity 1; formation complexes and transition states have charge +1, multiplicity 1. Electronic energy `E` is the final SCF energy including the SMD contribution. `H` and `G` are Gaussian's printed sums of electronic and thermal enthalpy/free energy. Relative values use 627.509474 kcal mol−1 per hartree.

The standard state is Gaussian's ideal-gas 1 atm harmonic thermochemical convention, with no additional concentration correction. No quasi-harmonic low-frequency treatment was applied. Product energies use the lowest of three DFT-optimized conformers per product rather than a Boltzmann-averaged conformational ensemble. GFN2-xTB was used only for initial conformer screening, not for final energy conclusions.

## Transition-state and path validation

The accepted saddles have one imaginary frequency dominated by relative motion of the attacked ring carbon and methanol oxygen:

| Channel | Imaginary frequency (cm−1) | TS C–O (Å) | IRC bond-forming endpoint C–O (Å) |
|---|---:|---:|---:|
| P1, C9 attack | −182.528 | 1.7628 | 1.5885 after endpoint optimization |
| P2, C5 attack | −215.497 | 1.9076 | 1.5858 after endpoint optimization |
| P3, C16 attack | −237.050 | 1.9139 | 1.5664 after endpoint optimization |

All three bidirectional IRC calculations terminated normally and reported `Reaction path calculation complete`. Each reached a PnH-like adduct on the bond-forming side and a noncovalent core–methanol minimum on the other side. Endpoint optimizations converged with no imaginary frequencies. Independent optimization of the three extracted core fragments converged to the same cyclopropenium minimum within 1 microhartree in Gibbs energy, confirming the common precursor identity after correcting local atom mappings.

An alternative P1 stationary point from a 2.15 Å starting displacement had an imaginary frequency of −37.4263 cm−1, C–O = 1.5783 Å, and a relative C–O projection of only 0.0028. Its imaginary mode is not C–O bond formation, so it was rejected for the P1 barrier. Earlier nonconverged scans, failed TS optimizations, and the failed IRC from the earlier P2 candidate were retained as diagnostics and were not used for the reported barriers.

## Formation activation energies

The primary common reference is infinitely separated, independently optimized CORE and methanol:

- `Gref = G(CORE) + G(MeOH) = -583.983704 - 115.571872 = -699.555576 Eh`.
- `Eref = -699.6898541134 Eh`.

For channel `n`,

`ΔG‡n = G(TS_n) − Gref`, and `ΔE‡n = E(TS_n) − Eref`.

| Channel | TS G (Eh) | ΔG‡ (kcal/mol) | ΔE‡ (kcal/mol) | ΔG‡ from its own IRC complex (kcal/mol) |
|---|---:|---:|---:|---:|
| P1 | −699.531034 | 15.4003 | 1.9047 | 12.4184 |
| P2 | −699.544207 | 7.1342 | −6.8103 | 3.4764 |
| P3 | −699.543355 | 7.6688 | −4.8800 | 4.4252 |

The negative P2/P3 electronic barriers relative to isolated species reflect strong association of the cation and methanol; they are not negative Gibbs barriers and are not evidence for a barrierless experimental process.

The requested activation-Gibbs differences, with explicit subtraction order, are

- `ΔG‡(P2) − ΔG‡(P3) = 7.134155 − 7.668793 = −0.534638 kcal/mol`.
- `ΔG‡(P2) − ΔG‡(P1) = 7.134155 − 15.400338 = −8.266182 kcal/mol`.

For comparison, the channel-specific IRC-complex reference gives P2−P3 = −0.948794 and P2−P1 = −8.942010 kcal/mol. The common-reactant and complex-referenced models preserve the same channel ordering, while demonstrating reference/conformer sensitivity.

## Neutral-product thermodynamics

The three products were optimized independently as neutral singlets; all accepted product minima have zero imaginary frequencies.

| Product | Selected conformer | E (Eh) | G (Eh) |
|---|---|---:|---:|
| P1 | P1c0 | −699.2800834594 | −699.136472 |
| P2 | P2c0 | −699.2919251669 | −699.146841 |
| P3 | P3c0 | −699.2882932131 | −699.144437 |

Explicit differences are

- `G(P2) − G(P3) = −1.508533 kcal/mol`.
- `G(P1) − G(P2) = +6.506646 kcal/mol`.
- `G(P1) − G(P3) = +4.998113 kcal/mol`.

Consequently P2 is the most stable and P1 the least stable neutral product in this model. The protonated products remain a separate charged series: P1H = −699.532190 Eh, P2H = −699.545402 Eh, and P3H = −699.542322 Eh in Gibbs energy. Those values are not substituted for the neutral-product comparison.

### Basis sensitivity

Fixed-geometry ωB97XD/def2-TZVP SMD(DCM) single points were combined with the def2-SVP thermal corrections. This sensitivity model preserves P2 < P3 < P1 but reduces the P2/P3 gap:

- basis-corrected `G(P2) − G(P3) = −0.747991 kcal/mol`;
- basis-corrected `G(P1) − G(P2) = +6.425097 kcal/mol`;
- basis-corrected `G(P1) − G(P3) = +7.173088 kcal/mol`.

These are not reoptimized def2-TZVP Gibbs energies. The change of the P2/P3 gap from about 1.51 to 0.75 kcal/mol is a specific reason to avoid a strong quantitative selectivity claim.

## Kinetic versus thermodynamic interpretation

Within the computed model, P2 is favored both by the lowest formation barrier and by the lowest neutral-product Gibbs energy. P3 is second in both comparisons. Thermodynamically, P1→P3 and P3→P2 are downhill, so the overall supported redistribution direction is toward P2 if a mechanism for interconversion is available.

This conclusion does **not** establish that redistribution actually occurs on the experimental timescale. No product-exchange transition states, acid/base relay kinetics, equilibrium constants, explicit activity model, or time-dependent product ratios were computed. Likewise, MeOH 3.0 equiv and TMSCl 5 mol% set the chemical context but were not converted into an absolute kinetic rate law; the calculations do not include three explicit methanol molecules or an explicit TMSCl/chloride catalytic ensemble.

## Limitations and retained unresolved points

1. TS face/conformer sampling is not exhaustive. The P2/P3 gap is therefore a computed model preference, not a robust experimental product ratio.
2. Harmonic thermochemistry and lowest-conformer selection are used throughout; no quasi-harmonic correction was applied.
3. S desilylation/activation, explicit TMSCl/chloride/silane leaving-group speciation, and final deprotonation barriers remain outside the reported C–O activation model.
4. Larger-basis TS calculations and alternate-functional TS sensitivity were not performed.
5. Failed scans and TS attempts are retained in `results.json` as diagnostic evidence and are not presented as converged pathways.

## Evidence organization

`results.json` contains the complete state inventory, numerical metrics, subtraction definitions, claims, limitations, and native input/output paths. The principal machine-readable derived summaries are:

- product thermochemistry: `outputs/execution_jobs/job_733d74e03ee1448ba2561d0328508ec8/outputs/product_energy_comparison.json`;
- formation barriers: `outputs/execution_jobs/job_afa1b8bd5b814775b4350a17d5fed5c2/outputs/formation_barrier_comparison.json`;
- basis sensitivity: `outputs/execution_jobs/job_dc62b61d62ee43678d62668827ee950d/outputs/product_basis_sensitivity.json`;
- P1/P2/P3 TS native outputs: `outputs/execution_jobs/job_f5474737a5974e7b8f62977f6bb76093/stdout.log`, `outputs/execution_jobs/job_f03658cbe85a4c4eacc9ac1824e741b8/stdout.log`, and `outputs/execution_jobs/job_e319cf10e96641e889684e9d1a724a36/stdout.log`;
- P1/P2/P3 IRC native outputs: `outputs/execution_jobs/job_2d432903889444118887a27a0c05bbe3/stdout.log`, `outputs/execution_jobs/job_490d764c21194fd2a2be9a05c8b5360e/stdout.log`, and `outputs/execution_jobs/job_ae286e09b4344a709cefcf72cf9b5e32/stdout.log`.
