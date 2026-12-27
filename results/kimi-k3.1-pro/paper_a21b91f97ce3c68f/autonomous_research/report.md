# Conformational electronic factors in Sn–C coupling of heterocycles 6, 7 and 13

## Executive answer

The complete neutral singlet SnBu3 derivatives were calculated without removing any n-butyl chain. The **common response-level factor** is the Fermi-contact (FC) term: it dominates most axial-to-equatorial changes of the ring Sn–C14 bond and of the three butyl Sn–C bonds. The **common numerical trend is not universal**. For the explicitly matched chair endpoints used here, the ring coupling becomes more negative for 6 and 13, but less negative for 7. The butyl mean becomes more negative in all three, with very different sizes. A single Sn–C-length, Mayer-order, Löwdin-charge or localized-bond-population rule does not explain these observations.

The supported electronic interpretation is therefore a **conformation-dependent FC spin-polarization response involving the entire tetra-coordinate Sn bonding framework**, modulated by the heteroatoms and by local geometry. It is not a demonstrated universal hyperconjugative donor–acceptor mechanism. The Pipek–Mezey bond populations and population analyses are diagnostic descriptors, not a decomposition of FC into individual donor–acceptor pathways.

These are single-conformer gas-phase responses, not Boltzmann-averaged NMR predictions.

## Methods and conventions

### Molecular identity and endpoint design

* 6: C17H36OSn, 55 atoms; 7: C16H34O2Sn, 53 atoms; 13: C16H34S2Sn, 53 atoms.
* Sn is mapped atom 5; ring carbon is C14; directly bonded butyl carbons are C4, C6 and C10. ORCA uses zero-based indices 4, 13, 3, 5 and 9, respectively.
* Charge 0 and multiplicity 1 were used throughout. All original atoms and atom identities were retained.
* Initial complete explicit-H chair structures were generated with RDKit and screened with GFN2-xTB 6.7.1. The unconstrained initial 7 "equatorial" structure underwent a ring flip. Consequently, final comparisons use a new, explicitly matched set: an intact SnBu3 group was rigidly moved between local tetrahedral axial and equatorial directions at C14 on the same chair. GFN2-tight relaxation restrained the chair and Sn local orientation. This produces controlled endpoints, **not proven unconstrained free-energy minima**.
* The local axis diagnostic changes from about 0.78–0.80 (axial) to 0.61–0.64 (equatorial). No covalent bond was lost under the explicit connectivity audit. Residual butyl-rotamer relaxation remains, particularly for C4 in 13, and is a limitation on a pure ring-orientation causal attribution.

### Response calculations

ORCA 6.1.1, PBE0, all-electron scalar-relativistic **X2C**, x2c-TZVPall-s, x2c/J, AutoAux, TightSCF, DefGrid3, RIJCOSX, `%rel PictureChange 2 end`, and gas phase. The output explicitly confirms scalar-relativistic X2C in RKB, response of the unitary decoupling matrix, point nuclei, and `YES(X2C)` for coupling-property integrals. This is not inferred from the basis name. No self-consistent spin–orbit treatment was used.

`ssall` was requested for isotope 119Sn and isotope 13C at atoms 4, 6, 10 and 14. `SpinSpinAtomPairs {4 *}` selects Sn ORCA index 4 against all requested nuclei. `SpinSpinRThresh 3.0`; reduced couplings were printed. Mayer and Löwdin analyses and Pipek–Mezey occupied-orbital localization were included.

Tables use ORCA signs: \(g_n(^{119}\mathrm{Sn})=-2.095\) and \(g_n(^{13}\mathrm{C})=+1.405\). Thus J is negative for the observed couplings and reduced K is positive. **J is in Hz; K is in \(10^{19}\,\mathrm{T\,J^{-2}}\); no empirical scaling was applied.** K is not obtained here by rescaling the table of J; all K values and components come directly from ORCA. Total J is isotropic. SD/FC has zero isotropic value but is retained in the full parsed tensor output. Non-FC below means DSO + PSO + SD + SD/FC.

All six final outputs have the required atom count, converged SCF and normal termination. Values are reported to the ORCA print resolution of 0.001 Hz; K is printed to 0.001 in its tabulated unit. A fixed-geometry DefGrid2/NoRI/NoCOSX sensitivity calculation changed total J by 1.888–3.405 Hz (maximum 3.405 Hz). It was slower, so it was not used for the main set. It supplies a limited numerical sensitivity check, not an uncertainty estimate or a basis/functional convergence study.

## Total J and reduced K

### Total J (Hz)

| Scaffold/form | Ring C14 | Butyl C4 | Butyl C6 | Butyl C10 | Butyl arithmetic mean |
|---|---:|---:|---:|---:|---:|
| 6 axial | -348.919 | -144.183 | -166.940 | -142.196 | -151.106 |
| 6 equatorial | -399.817 | -224.579 | -246.688 | -220.433 | -230.567 |
| 7 axial | -509.225 | -178.135 | -184.211 | -160.309 | -174.218 |
| 7 equatorial | -475.284 | -198.037 | -195.425 | -213.328 | -202.263 |
| 13 axial | -205.278 | -229.103 | -220.838 | -212.076 | -220.672 |
| 13 equatorial | -212.283 | -226.197 | -242.299 | -238.001 | -235.499 |

### Total reduced K (\(10^{19}\,\mathrm{T\,J^{-2}}\))

| Scaffold/form | Ring C14 | Butyl C4 | Butyl C6 | Butyl C10 | Butyl arithmetic mean |
|---|---:|---:|---:|---:|---:|
| 6 axial | 307.999 | 127.274 | 147.362 | 125.520 | 133.385 |
| 6 equatorial | 352.927 | 198.241 | 217.757 | 194.581 | 203.526 |
| 7 axial | 449.504 | 157.243 | 162.607 | 141.508 | 153.786 |
| 7 equatorial | 419.543 | 174.812 | 172.506 | 188.309 | 178.542 |
| 13 axial | 181.203 | 202.234 | 194.939 | 187.204 | 194.792 |
| 13 equatorial | 187.387 | 199.669 | 213.882 | 210.088 | 207.880 |

The means are arithmetic means of the three explicitly resolved butyl carbons in one conformer. They are neither ensemble means nor measurements of symmetry-equivalent nuclei.

## Axial-to-equatorial contrasts and response decomposition

The difference convention is **equatorial minus axial**. “Signed ΔJ” and “Δ|J|” are kept separate.

### Ring Sn–C14 bond

| Scaffold | Signed ΔJ (Hz) | Δ|J| (Hz) | ΔFC (Hz) | Δnon-FC (Hz) | ΔDSO / ΔPSO / ΔSD (Hz) | ΔK |
|---|---:|---:|---:|---:|---:|---:|
| 6 | -50.898 | +50.898 | -62.411 | +11.513 | -0.007 / +3.419 / +8.101 | +44.928 |
| 7 | +33.941 | -33.941 | +28.005 | +5.937 | -0.006 / +0.255 / +5.688 | -29.961 |
| 13 | -7.005 | +7.005 | -9.460 | +2.454 | -0.001 / -0.513 / +2.968 | +6.184 |

FC drives the sign of the ring change in each scaffold. Total J is not interchangeable with FC: for 6 the non-FC terms offset 11.513 Hz of the FC change. SD is especially important in the ring bonds; DSO is almost unchanged.

### Individual directly bonded butyl carbons

| Scaffold | Carbon | Signed ΔJ (Hz) | Δ|J| (Hz) | ΔFC (Hz) | Δnon-FC (Hz) |
|---|---|---:|---:|---:|---:|
| 6 | C4 | -80.396 | +80.396 | -80.766 | +0.371 |
| 6 | C6 | -79.748 | +79.748 | -80.881 | +1.133 |
| 6 | C10 | -78.237 | +78.237 | -78.453 | +0.215 |
| 7 | C4 | -19.902 | +19.902 | -19.864 | -0.039 |
| 7 | C6 | -11.214 | +11.214 | -11.227 | +0.014 |
| 7 | C10 | -53.019 | +53.019 | -54.581 | +1.563 |
| 13 | C4 | +2.906 | -2.906 | +3.621 | -0.715 |
| 13 | C6 | -21.461 | +21.461 | -22.441 | +0.981 |
| 13 | C10 | -25.925 | +25.925 | -25.525 | -0.400 |

Butyl-mean signed ΔJ / Δ|J| values are -79.460 / +79.460 Hz (6), -28.045 / +28.045 Hz (7), and -14.827 / +14.827 Hz (13). Mean ΔFC values are -80.033, -28.557 and -14.782 Hz, respectively. In 13 the C4 sign opposes C6/C10; a mean alone conceals that heterogeneity. Full per-bond DSO/PSO/FC/SD and all K components are in `outputs/execution_jobs/job_aa5ad2eb2fe94ea5863070211ed430e7/outputs/matched_six_x2c_parsed.json`.

## Electronic hypotheses tested across scaffolds

### H1 — FC is the common leading response term: retained with qualifications

For the ring bond, ΔFC has the same sign as Δtotal and is the largest signed contribution in every scaffold. For nine butyl bonds, FC also captures essentially the whole change. This is direct operator-resolved evidence. It does not by itself identify which occupied/virtual orbital interaction causes the FC change.

### H2 — a universal bond-contraction/bond-order explanation: rejected

Ring Sn–C14 distances contract by 0.0970, 0.0405 and 0.0312 Å for 6, 7 and 13. Yet 7 has a smaller |J|, opposite to 6 and 13. Ring Mayer orders change by -0.0292, -0.0288 and +0.0272, again without a common monotonic relation to ΔJ. Butyl bonds provide another counterexample: 7 C4 lengthens by 0.0065 Å and its Mayer order falls slightly while |J| rises by 19.902 Hz. Neither distance nor Mayer order is a universal causal descriptor.

### H3 — a common whole-Sn polarization response: supported only as a qualified descriptor

The Sn Löwdin charge becomes more positive by +0.0320, +0.00793 and +0.00742 e for 6, 7 and 13. All three butyl means become more negative, while the ring change reverses for 7. This is consistent with framework-wide electronic reorganization and shows that the butyl bonds are not passive spectators. It is **not sufficient** to explain the ring sign reversal: similar small positive Sn-charge shifts accompany opposite ring responses. Atomic charges are representation-dependent and are not spin-density transfer coefficients.

### H4 — one localized-bond population controls coupling: rejected

The C/Sn populations of the Pipek–Mezey ring bond change as follows (axial → equatorial): 6, 0.646556/0.426183 → 0.662935/0.371408; 7, 0.657935/0.396621 → 0.726950/0.331259; 13, 0.624733/0.379154 → 0.642993/0.365384. The Sn population falls in all three, while ΔJ is negative for 6/13 and positive for 7. The large C-population shift in 7 identifies a scaffold-specific redistribution but does not establish a causal pathway. Localized orbitals are unitary representations of the same occupied density; these numbers are not a FC pathway decomposition.

### H5 — an oxygen/sulfur-independent magnitude trend: rejected

Axial ring |J| is much larger for 7 (509.225 Hz) than for 6 (348.919 Hz) or 13 (205.278 Hz). The equatorial shifts differ not only in size but also in sign. Oxygen substitution is therefore not a perturbation that can be transferred unchanged from 6 to 7, and 13 does not interpolate them. The acetal-like 1,3-dioxane environment produces a strong scaffold dependence of the baseline and response. This is an observed computational dependence, not proof that one particular lone-pair donation interaction is responsible.

## Explanatory reach

A defensible common explanation reaches only to the **response mechanism class**: conformation changes the FC-mediated spin-polarization response of all four Sn–C bonds; PSO and SD can materially modify the ring total; DSO is effectively constant. Its quantitative reach is scaffold- and bond-specific. Ring C14 must be distinguished from C4/C6/C10: their shifts can oppose one another, as in 7, and individual butyl chains can oppose one another, as in 13.

No orbital-pair deletion, NLMO/NLMO-like FC decomposition, frozen-substituent calculation or matched scan isolating one donor–acceptor interaction was available in the X2C response implementation used here. Accordingly, claims of a specific universal hyperconjugation pathway would exceed the evidence. The best-supported conclusion is the falsification of simple universal descriptors plus direct FC response evidence.

## Reproducibility and managed-job provenance

Final response jobs, all ORCA 6.1.1/PBE0/X2C at the same settings:

* 6 axial: `job_e0508ecb700f46cf841f42400ada4fb8`; output `outputs/execution_jobs/job_e0508ecb700f46cf841f42400ada4fb8/stdout.log`.
* 6 equatorial: `job_8b056b539ac6446b924f62e7d37a93db`; corresponding `stdout.log`.
* 7 axial: `job_dcf31ff89ed049aaa3a8339e8655f440`; corresponding `stdout.log`.
* 7 equatorial: `job_07e81de79cfd4dd584d09f333bc5c251`; corresponding `stdout.log`.
* 13 axial: `job_abce2f835bd34f3ab609b333a078d143`; corresponding `stdout.log`.
* 13 equatorial: `job_fa438a2e25dc42049da417ddd725012b`; corresponding `stdout.log`.

Final input decks and coordinates are under `outputs/execution_jobs/job_551d084154914f22a6d5146c4d9a50d9/outputs/`. The six matched xTB jobs are `job_a7a39c1a1adb46acb328337364f84ad5`, `job_c8d14ae9d8554fde9f04a5352f7f1ba4`, `job_01766703ddab4ce09a83727af687da48`, `job_09ac46932d2a4e8dbc79f35c69d80df5`, `job_b26938dfd84a49fc904aded82d5da5b3`, and `job_d2000ce6272c4407ad169e7c662ed127`. The identity/geometry audit is `job_a0ddba6fa5394030a521cf0c39c25daa`. Parser: `job_aa5ad2eb2fe94ea5863070211ed430e7`; analysis: `job_87aedb0eb72b4a2faa14f7e6cb4e12d6`; protocol sensitivity: `job_0303f10e20a84537bd404318da97fa0b`. Reusable code is `code/prepare_samechair_controls.py`, `code/prepare_matched_response_decks.py`, `code/audit_explicit_geometries.py`, `code/parse_x2c_sscc.py`, and `code/analyze_matched_couplings.py`.

Earlier 19-atom structures with stripped H atoms and their ORCA pilot are invalid for this question and excluded. ZORA and DKH2 attempts were abandoned because their requested NMR picture-change corrections were not implemented by the installed ORCA version. Initial unmatched 6/7/13 calculations are retained only as sensitivity/provenance material, not mixed into the final contrasts. Several geometric construction iterations failed identity/connectivity checks or xTB SCF and were excluded. No private references or ground truth were used.

## Limitations

1. Controlled endpoints are not fully unconstrained optimized minima; residual butyl-rotamer changes remain. The calculations establish response for those geometries, not a pure isolated axial/equatorial electronic coordinate.
2. No exhaustive conformer sampling, vibrational frequencies, thermodynamic populations, temperature dependence or population-averaged J was established.
3. Gas-phase neutral singlet results only; no solvent model or environmental calibration.
4. Scalar-relativistic X2C is actual and confirmed, but the relativistic contribution was **not isolated** because no matched nonrelativistic response calculation was completed. No self-consistent spin–orbit coupling was included.
5. DFT functional, basis-set and geometry-model errors were not quantified. The 3.405-Hz protocol check is only one numerical sensitivity probe.
6. Population descriptors do not prove electronic causation, and no direct orbital-pair FC pathway decomposition was obtained.
