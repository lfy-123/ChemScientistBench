# Catalyst structure and initial activation

## Answer

The most consistent initial-activation picture is halogen-bond stabilization of the chloride-containing isoquinolinium species formed when isoquinoline Q reacts with trichloroethyl chloroformate T. The supplied order of addition has Q and T react for 30 minutes before catalyst addition, so the calculations here test catalyst interaction with chloride as a proxy for stabilization of that activated ion pair; they do not model the Q-to-isoquinolinium activation event itself.

The clearest contrast is A versus B. They have the same constitution and formula (C18F12I2), but are the two separately prepared axial isomers. In the GFN2-xTB/ALPB(THF) screen, A's selected chloride-contact geometry has two I···Cl distances of 2.925 and 2.924 Å, with C–I···Cl angles of 173.5° and 173.5°. B's selected mono-contact geometry has one 2.842 Å contact and a second iodine 9.438 Å away, at a 50.9° C–I···Cl angle. Their prepared free-structure iodine separations are 5.586 Å (A) and 8.223 Å (B). Thus A presents a convergent, near-linear two-donor pocket, while B's prepared axial arrangement does not. The matched-conformer electronic-energy proxy favors the A contact over B by 5.58 kcal mol-1 (relative difference only; see definition below). This tracks the measured A-over-B yield difference of 9 percentage points at 1 h and 27 points at 12 h, with a 43-point maximum at 5 h. The independent DFT refinement of the A/B structures has not completed, so the energetic contrast remains a screening-level result.

C and D have a different pattern. The selected free C syn and D syn structures have I···I spans of 5.540 and 4.650 Å, respectively. Both can form a dual contact in the xTB screen: C has 2.975/2.977 Å and 173.8°/173.4°, while D has 3.010/2.998 Å and 167.2°/167.6°. Their matched-conformer chloride-contact proxies differ by only 0.21 kcal mol-1 in favor of D. This is too small, and too provisional, to explain D's 14-point lead at 3 h and 17-point lead at 12 h over C. The shorter D iodine span and compact scaffold are plausible contributors to pocket organization, but the computed contact geometry does not show a meaningful intrinsic chloride-affinity advantage. Accessibility of productive conformers, binding to the organic ion pair or other components, and steps after initial ion-pair stabilization remain possible contributors; they are not distinguished by this calculation set.

For C versus E, the chosen individual structures are C syn and E anti; these are seed conformers, not inferred population averages. E's selected mono-contact proxy is 3.09 kcal mol-1 more favorable than C syn's, but E's second iodine contact is poor (5.892 Å, 64.2°), compared with C syn's two near-linear contacts. This mixed energy/geometry evidence can explain neither an unqualified affinity ranking nor the time course: C is above E at 3–6 h by 1–5 points, E is 2 points above C at 8 h, and C is 4 points above E at 12 h. A static initial-activation comparison cannot account for this crossing and reversal. The evidence does not identify their cause.

All five catalysts exceed the uncatalyzed yield at 1 h: A +11, B +2, C +7, D +4, and E +4 percentage points. At 12 h the differences are A +33, B +6, C +15, D +32, and E +11 points (control 54%). The calculated iodine–chloride contacts offer a molecular route for catalysis by stabilizing the chloride-rich activated ion pair. The very small B enhancement and the similar single-conformer C/D chloride proxies show why this route is not a quantitative yield model: other molecular interactions and later reaction stages affect the measured time courses. These calculations do not model the background pathway or explain the time-dependent change in the control difference.

## Calculation and definitions

The activation hypothesis was tested in a dependency-ordered workflow: (1) generate atom-mapped seed structures and screen contact geometries; (2) optimize the same structures using GFN2-xTB with ALPB(THF); (3) refine selected free molecules and chloride complexes with ORCA 6.1.1, r2SCAN-3c, TightSCF, DefGrid3 and CPCM(THF), including harmonic frequencies at 193.15 K; and (4) compare matched structures and supplied time-course yields. The seed generation and screen records are in `outputs/seeds_manifest.json`, `outputs/seeds/`, and `outputs/screen_jobs.json`; the DFT decks and job receipts are in `outputs/dft_decks/` and `outputs/dft_jobs.json`.

For the screen, the reported relative contact quantity is

`R_i = E_xtb(Cat_i···Cl contact geometry) - E_xtb(Cat_i free geometry)`.

Both terms are electronic energies in Eh from GFN2-xTB/ALPB(THF), converted with 627.509474 kcal mol-1 Eh-1. The Cl- monomer energy was not included in this screen summary, so R_i is not an association energy. Only differences `R_i - R_j` are used: the omitted chloride term cancels because the same chloride reference is common to both catalysts. No zero-point, thermal, enthalpic, or entropic corrections are included. There is no association free energy and no standard-state conversion to 1 M. Structures were optimized from prepared seeds; individual conformer energies are not Boltzmann populations.

The measured reaction conditions are dry THF, nitrogen, 193.15 K, and 0.5 mol% catalyst. Q + T are mixed at -80 °C for 30 min, catalyst is added and stirred for 5 min, then ketene silyl acetal K is added. The supplied integer-percent yields have no replicate uncertainties. They are observations, not calculated outputs.

All molecular calculations used singlet states: catalysts are neutral; free chloride is -1; catalyst···chloride complexes are -1; T, THF, Q and QT are neutral, neutral, neutral and +1, respectively. Formula, charge, multiplicity, xyz geometry and atom correspondence for each screen object are recorded in `outputs/seeds_manifest.json` and `outputs/seeds/`. Atom indices are zero-based and follow the seed SMILES order; the appended chloride atom is included in the complex's atom map. A and B are separate prepared axial identities. C syn/anti, D syn/anti and E anti are individual selected structures and do not establish solution conformer populations.

The ORCA D syn···Cl- dual-contact optimization completed normally, converged, and has zero imaginary perturbations in its final frequency analysis. Its geometry and full calculation are retained in `outputs/execution_jobs/job_5783434eae8345f5a7f4181ae2234daa/`. This validates that selected compact D contact as a local minimum at r2SCAN-3c/CPCM(THF), not its population or association free energy. The free D syn match and most catalyst/complex DFT refinements were still running at submission; therefore no DFT association energies or thermal association free energies are reported. The xTB comparisons above remain screening evidence, not higher-level validation of their energetic ordering.

## Evidence files

- `outputs/screen_analysis.json` is the managed comparison analysis and includes the exact conversion and matched yield differences.
- `outputs/screen_summary.json` contains xTB energies, contact distances, angles, convergence states and source job IDs.
- `outputs/seeds_manifest.json` contains formulas, charge, multiplicity, atom maps, and selected-seed metadata.
- `outputs/seeds/` contains the corresponding XYZ structures.
- `outputs/dft_jobs.json` and `outputs/dft_decks/` identify the higher-level calculations; `outputs/execution_jobs/` retains native inputs, outputs, logs and optimized geometries.
- `data/observations.json` and `data/system.json` are the provenance for supplied yields and conditions.

## Status and limitations

The catalyst-level interpretation is complete at screening level, but the requested higher-level association-energy refinement is incomplete. DFT jobs for the matched free catalysts and most chloride contacts had not reached terminal state, and the prepared chloroformate/THF competing complexes and QT···Cl ion pair were not calculated. Therefore the relative energy proxies do not establish absolute chloride association, competition among binding partners, or a complete activation mechanism. The C/D activity contrast, C/E time crossing, and late-time control behavior remain only partially explained by initial chloride stabilization.
