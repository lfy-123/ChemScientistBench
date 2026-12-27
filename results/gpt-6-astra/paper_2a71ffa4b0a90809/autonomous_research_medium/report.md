# Initial activation of the isoquinoline Mukaiyama–Mannich reaction

## Direct answers

**A/B —** Prepared A's convergent two-iodine pocket binds chloride 20.48 kJ/mol more favorably than prepared B at 1 M and 193.15 K. Their substrate-containing association G values are -37.87/-19.49 kJ/mol. Geometry and the independent PBE0 interaction comparison support a two-contact preorganization explanation, without equilibrating the prepared atropisomers.

**C/D —** D's ethynylene bridge gives a narrower sampled two-donor pocket than C's para-phenylene bridge. D has a modest 2.32 kJ/mol matched syn-conformer chloride-association advantage. PBE0 interaction changes by only 0.83 kJ/mol, while deformation is 1.88 kJ/mol lower for D. This supports a geometric/deformation contribution; it does not isolate bridge electronics or prove a rate advantage of a specified magnitude.

**C/E —** The sampled C pocket binds isolated chloride 13.45 kJ/mol more strongly than sampled E, with two versus one useful iodine contacts. With QT+ present, the sampled E association is instead 5.97 kJ/mol more favorable than C. Thus isolated-anion affinity is not a unique activity predictor. The 8 h C/E yields 57/59% and 12 h yields 69/65% cannot be causally assigned from these static minima; conformational coverage, kinetic barriers, catalyst speciation and measurement uncertainty remain unresolved.

**Catalysts versus background —** All catalyst pockets stabilize chloride, and validated A/B/C/E substrate-containing complexes have favorable association relative to free catalyst plus the QT+Cl- contact pair. Their chloride positions are displaced from substrate C1, consistent with initial ion-pair reorganization by directional halogen bonding. The isolated substrate pair itself associates at -54.28 kJ/mol (1 M); isolated chloride transfer is uphill. These results support cooperative stabilization rather than simple complete chloride extraction, but are not activation barriers and do not establish the turnover mechanism. D's substrate-containing refinement was not validated.

## Models, conditions and computational sequence

The supplied experiment uses dry THF, 193.15 K and 0.5 mol% catalyst. Q (isoquinoline, 0.5 mmol) and T (2,2,2-trichloroethyl chloroformate, 0.525 mmol) are premixed for 30 min, followed by catalyst for 5 min and then the specified ketene silyl acetal K (0.75 mmol), in 10 mL THF. We model Q + T → [QT]⁺ + Cl⁻ as the initial N-acylisoquinolinium composition. [QT]⁺ is C₁₂H₉Cl₃NO₂⁺; its chloride contact pair is neutral C₁₂H₉Cl₄NO₂. This is a chemically motivated premixing model, not a calculated acylation pathway. K addition, silyl transfer and turnover are outside the computed model.

The dependency sequence was: RDKit ETKDG/UFF conformer screening (seed 98213; 100 candidates per constitution), independent r2SCAN-3c free-catalyst/chloride-complex optimizations, frequency/thermochemical checks, matched PBE0-D4 electronic decomposition, substrate ion-pair and catalyst-containing optimizations, and relaxed C1–Cl scans. Small negative modes and grid sensitivity prompted the final matched VeryTightSCF/VeryTightOpt/DEFGRID3 refinement. Final values below use ORCA 6.1.1 r2SCAN-3c/CPCM(THF), analytic Hessians and QRRHO at 193.15 K. The native composite basis, dispersion and gCP are those of r2SCAN-3c. Native inputs explicitly declare charge/spin; all objects are singlets. Free catalysts are neutral, chloride complexes have charge −1, QT⁺ has charge +1, and substrate-containing ternaries are neutral.

A/B are separately prepared same-side/opposite-side axial isomers and were never Boltzmann-averaged together. Their final projected iodine-direction cosines remain approximately +1/−1. C/D syn/anti and twisted E are computational samples. Final matched tables use the identified Csyn, Dsyn and twisted E free conformers; no equilibrium population is asserted. Earlier two-candidate screening populations and association values remain in the archived screening results, not as converged ensemble predictions. The final calculations preserve composition and atom order. Detailed atom maps, charges, spins, formulas and structures for final and screening objects are in [results.json](results.json), [initial manifest](../outputs/initial_manifest.json) and the [ternary manifest](../outputs/execution_jobs/job_88987f5eb7d1447fa3c1cd37e4f0358a/outputs/ionpair_complex_manifest.json). Catalyst atoms precede appended chloride and then QT⁺ in ternaries; QT⁺ C1/N indices are 4/5 before the recorded offset.

## Matched chloride binding

All energies are kJ mol⁻¹. Negative association is favorable within the stated model.

| Catalyst/model | ΔE | ΔH | ΔG raw 1 atm | ΔG 1 M | I···Cl distances (Å) | C–I···Cl angles (°) |
|---|---:|---:|---:|---:|---|---|
| A (A) | -62.97 | -63.20 | -41.17 | -45.61 | 3.094, 3.097 | 172.7, 172.7 |
| B (B) | -40.84 | -40.72 | -20.69 | -25.13 | 2.975, 9.756 | 178.6, 50.0 |
| C (C_syn) | -54.96 | -55.31 | -33.50 | -37.94 | 3.137, 3.134 | 172.7, 172.8 |
| D (D_syn) | -58.19 | -58.28 | -35.83 | -40.26 | 3.144, 3.147 | 167.1, 167.0 |
| E (E_anti) | -40.25 | -40.11 | -20.05 | -24.49 | 2.986, 6.773 | 179.0, 60.5 |

For each row, ΔX = X(Cat·Cl⁻) − X(the matched free catalyst conformer) − X(Cl⁻), with X = E, H or G. The raw thermal convention is 1 atm. The common 1 M conversion is applied separately: ΔG°₁M = ΔG°₁atm − RT ln(RT·1 M/1 atm) = ΔG°₁atm − 4.437417 kJ mol⁻¹. No such correction is applied to electronic energies or enthalpies. Raw component E, H and G values in hartree and the exact arithmetic are retained in [grid3_final.json](../outputs/grid3_final.json).

A's two near-linear contacts, rather than B's single useful contact, account for its 20.48 kJ/mol binding advantage. The same chemical constitution controls against attributing this to a different elemental composition. C and D have the same fluorinated terminal iodine-bearing units but different bridges. Their bound I···I spacings are 4.316 and 3.869 Å. Similar individual contact lengths but different pocket width support a geometric/deformation contribution. The final D/C difference is 2.32 kJ/mol, not the earlier screening estimate of 5.04 kJ/mol. This sensitivity limits precision claims.

## Independent electronic comparison

PBE0-D4/def2-TZVPD, def2/J RIJCOSX and CPCM(THF) single points were evaluated on matched screening geometries. These are electronic energies, not free energies, and are not added to the grid3 thermal values. No counterpoise correction was used.

| Model | Frozen interaction | Catalyst deformation | Sum |
|---|---:|---:|---:|
| A | -61.51 | 12.55 | -48.96 |
| B | -37.68 | 6.77 | -30.91 |
| C | -52.89 | 11.03 | -41.86 |
| D | -53.72 | 9.15 | -44.57 |
| E | -36.67 | 6.39 | -30.27 |

Interaction = E(complex) − E(frozen catalyst at complex coordinates) − E(Cl⁻). Deformation = E(frozen catalyst) − E(sampled free catalyst). Their sum is the electronic association energy. Each fragment uses its own CPCM cavity. The coordinate audit verifies bound fragments and atom order against native optimized structures. A gains stronger interaction despite greater deformation. For C/D, the interaction difference is small compared with their absolute interactions, and D has a lower deformation cost. This is evidence for shape/reorganization, not a direct decomposition into pure electrostatics, charge transfer and dispersion, nor proof that linker electronics are absent. See [verified electronic analysis](../outputs/corrected_electronics_verified.json).

## Substrate-containing test and background enhancement

The free QT⁺···Cl⁻ contact pair has C1···Cl = 2.653 Å. Its association ΔE/ΔH/ΔG(1 atm)/ΔG(1 M) is -69.98, -69.83, -49.84, -54.28 kJ mol⁻¹. Simple transfer Cat + QT⁺Cl⁻ → CatCl⁻ + QT⁺ costs A 8.67, B 29.15, C 16.34, D 14.01, E 29.79 kJ mol⁻¹. These values are differences between the two association free energies; two components occur on both sides, so standard-state terms cancel.

The more relevant cooperative test is Cat + (QT⁺···Cl⁻) → [Cat·Cl⁻·QT⁺]. The reference is the same optimized contact pair and the matched free catalyst, not isolated QT⁺ plus a prebound catalyst anion.

| Catalyst | ΔE | ΔH | ΔG raw 1 atm | ΔG 1 M | C1···Cl (Å) | Lowest internal mode (cm⁻¹) |
|---|---:|---:|---:|---:|---:|---:|
| A | -79.10 | -76.09 | -33.44 | -37.87 | 4.599 | 10.01 |
| B | -60.90 | -57.63 | -15.05 | -19.49 | 3.879 | 10.00 |
| C | -51.28 | -48.15 | -8.56 | -13.00 | 3.011 | 8.79 |
| E | -58.59 | -55.40 | -14.53 | -18.97 | 4.373 | 8.69 |

Each row uses ΔX = X(ternary) − X(free catalyst) − X(contact pair), with the same separate −4.437417 kJ/mol conversion for ΔG. These favorable associations and displaced chloride positions support catalyst-dependent stabilization and reorganization of the initially activated ion pair. They are not transition structures, barriers or evidence that binding alone accelerates nucleophilic attack. Strong binding can also stabilize resting states. D has no validated ternary free energy; its independently validated chloride pocket supports an analogous binding tendency, not a demonstrated substrate pathway.

The C/E test is particularly informative: isolated chloride favors C by 13.45 kJ/mol, whereas the sampled substrate-containing association favors E by 5.97 kJ/mol. C retains two I···Cl contacts but leaves Cl closer to C1 (3.011 Å); E has one useful iodine contact and C1···Cl = 4.373 Å. Substrate geometry and additional interactions therefore change the comparison. Neither static ordering predicts a change with time.

## Supplied time course and explanatory limit

| Time (h) | A | B | C | D | E | None |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 20 | 11 | 16 | 13 | 13 | 9 |
| 3 | 56 | 31 | 35 | 49 | 34 | 20 |
| 4 | 76 | 39 | 43 | 55 | 42 | 29 |
| 5 | 86 | 43 | 52 | 61 | 47 | 33 |
| 6 | 87 | 47 | 54 | 66 | 49 | 39 |
| 8 | 88 | 54 | 57 | 78 | 59 | 53 |
| 12 | 87 | 60 | 69 | 86 | 65 | 54 |

These are supplied percent yields, not computed rates. Every catalyst exceeds background at every point. C/E are 57/59% at 8 h and 69/65% at 12 h. Replicate uncertainties are unavailable. Static initial binding cannot distinguish a true kinetic crossing from experimental scatter, evolving catalyst/species populations, substrate depletion or later-cycle effects. Those are untested possibilities, not assigned causes. A time-dependent kinetic model and exact yield prediction are not claimed.

The complete catalyst-free relaxed C1–Cl scan has an electronic minimum near 2.85 Å; the 1.85/3.85 Å endpoints lie +8.69/+5.06 kJ/mol above it. It is not a transition-state or free-energy barrier. Catalyst-specific scans were incomplete and excluded. See [scan analysis](../outputs/scan_analysis.json).

## Validation, limitations and retained evidence

All final tabulated molecular objects have converged optimizations, complete 3N frequency blocks, no negative internal modes and Hessian/XYZ identity checks. ORCA rotates/translates some Hessian geometries, so correspondence is tested using all pairwise distances, not raw coordinate subtraction. The maximum pair-distance discrepancy is 7.84e-08 Å. Native Hessians and geometries are linked per object in results.json. Covalent atom order and compositions are retained; [endpoint bond audit](../outputs/tight_model_audit.json) records the substrate and catalyst bond-length ranges for the prior endpoints. These checks support minimum and identity assignments, not reaction connections. No IRC-connected transition state was obtained.

Catalyst-specific scans failed in GUESS/LEANSCF/Startup; only the no-catalyst scan is complete. D initially optimized with a -15.14 cm-1 mode; tighter serial optimization was stopped after 106230 s to continue with 8 cores, then MPI PROPINT and GUESS failed even with a transport change. No D endpoint free energy is claimed. A initial endpoint Hessian had anomalously large imaginary modes and is excluded; tighter refinement repaired it. E initial grid3 chloride complex had a -16.22 cm-1 mode; two perturbed starting geometries reached positive-mode minima. These perturbations were initially applied in the XYZ frame rather than the rotated Hessian frame, so they are independent perturbed-seed optimizations, not claimed mode-following paths. A corrected aligned seed program was generated but no additional path claim is made. B MPI Startup failure was recovered by a converged serial optimization. Host migration then stopped the Hessian; only the missing frequency calculation was continued at unchanged geometry with 16 cores. Full failed and superseded native records are retained.

Continuum THF omits explicit competitive THF binding and ion aggregation. Low-frequency thermochemistry and finite conformer sampling limit small free-energy differences. Prepared A/B identities are retained; C/D/E populations are not inferred as complete ensembles. The PBE0 check supports the large A/B geometric contrast and modest C/D deformation effect, but does not validate every possible solution conformation or the catalytic rate law.

Primary numerical evidence: [final matched analysis](../outputs/grid3_final.json), [native archive](../outputs/grid3_native_evidence.tar.gz), [job mapping](../outputs/grid3_mapping.json), and [PBE0 audit](../outputs/corrected_electronics_verified.json). The native input/output/XYZ/Hessian files remain at `outputs/execution_jobs/<job_id>/`. Screening and superseded results remain in [screening results archive](../outputs/screening_results_archive.json), [stage1 summary](../outputs/stage1_summary.json), [refinement analysis](../outputs/refinement_analysis.json) and their linked native logs. Final report generation and scientific arithmetic are managed programs in `code/analyze_grid3.py` and `code/write_final_grid_report.py`.
