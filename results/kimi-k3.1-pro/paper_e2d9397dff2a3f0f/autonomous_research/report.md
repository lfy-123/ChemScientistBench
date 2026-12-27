# Local N–N formation between Ru–bda–Py nitrogen complex and NH3

## Conclusion

**No local mechanism can be selected from the completed calculations.** The direct, Ru-first, and carboxylate-assisted hypotheses remain unresolved because no chemically admissible, converged complex reactant or N–N-forming saddle point was obtained. This is not evidence that N–N formation is impossible; it is a bounded negative outcome for the attempted calculations.

The investigation did establish why the numerical trajectories must not be interpreted as a mechanism. The initial atom-balanced rigid-fragment model placed the additional N only **0.444 Å** from a pyridine carbon. Both singlet and triplet ORCA calculations then failed electronically. All NH3 approach optimizations either failed or ended without geometric convergence. The reported endpoint distances and energies below are diagnostics of those calculations, **not** stationary geometries, reaction energies, or activation barriers.

One nonconverged Ru-directed trajectory contains an incoming-H/carboxylate-O distance of **0.976 Å**, while the two nitrogen atoms remain **4.527 Å** apart. This identifies carboxylate proton transfer as a possible competitor worth testing after model repair. It does not establish ligand promotion, an elementary proton-transfer step, or N–N formation.

## Chemical inventory and hypotheses

The required complex has formula `RuC22H16N5O4`, net charge `+1`, one complete bda ligand, two pyridines, and one additional N. Neutral NH3 is the incoming reagent. Charge was used only to set the electron inventory; it was not used to assign Ru oxidation state, spin, or nitrido/imido/amido character.

The explicit zero-based atom convention was:

- Ru: 0
- bda O: 1, 3, 15, 16; bda N: 17, 18
- pyridine N: 28, 39
- additional N: 47
- incoming NH3 N: 48; incoming H: 49–51 in the 52-atom approach models

Three finite-contact hypotheses were constructed while retaining all original and incoming atoms:

1. **Direct N–N coupling:** NH3 approaches additional N at 2.0, 2.5, or 3.0 Å.
2. **Ru-first activation:** NH3 approaches Ru before subsequent N–N coupling.
3. **Carboxylate-assisted chemistry:** NH3 approaches on a bda carboxylate side, allowing proton transfer to compete with coupling.

These initial contacts are not transition states or thermodynamic ensembles. Construction metadata are in `outputs/execution_jobs/job_bef78ad6cf8748c79ff75725efb0ab5e/outputs/approach_summary.json`.

## What was actually calculated

### Starting electronic states

The original r2SCAN-3c/CPCM(MeCN) singlet job `job_b238a929ec974992a2d5ce56d04bcead` and triplet job `job_61ba870eb8d0449d94244f5cde6e5ca7` both ended with SCF nonconvergence. GFN2 singlet/triplet screening also failed with SCF nonconvergence. Consequently, there is no singlet–triplet energy separation or supported Ru spin/oxidation assignment.

Native B97-3c/TRAH, BP86/TRAH, and constrained PBEh-3c recovery attempts were also examined. TRAH with a PAtom guess enabled SCF progress, but the optimizations did not yield validated minima and developed pathological contacts. These jobs were cancelled after diagnosis. Their structures were not promoted to reactants or reaction paths.

Separated neutral NH3 did converge with ORCA r2SCAN-3c/CPCM(MeCN), Normal optimization:

- electronic energy: **−56.549414237677 hartree**
- execution: `job_0b15ca13deb14dc68eef1dc3555e7da9`
- artifact: `outputs/execution_jobs/job_0b15ca13deb14dc68eef1dc3555e7da9/_tool_artifacts/objects/art_351c2e4c1ffa4ca28997aba6973be43f.json`

This is an electronic energy only, not a Gibbs energy or a complete separated-reactant reference.

### NH3 approach calculations

| Hypothesis | Execution | Outcome | Last electronic energy (hartree) | Relevant endpoint geometry |
|---|---|---:|---:|---|
| Direct, initial N–N 2.0 Å | `job_1dd405d1a40f4649b4cea7db0ecbd737` | SCF failure | not available | no result used |
| Direct, initial N–N 2.5 Å | `job_6e66045b443a46a7a32b56dbed2792ca` | optimization nonconverged | −1573.038834780863 | N–N 3.318 Å |
| Direct, initial N–N 3.0 Å | `job_1ed9f3fa94574c05a7d4db766f985fcc` | SCF failure | not available | no result used |
| Ru-directed approach | `job_1c890b0a9f144d7ca1fbb418bce8da80` | optimization nonconverged | −1573.204835662959 | N–N 4.527 Å; shortest incoming-H/carboxylate-O 0.976 Å |
| Carboxylate-side approach | `job_19c200c25823475686710ae6de9d19ab` | optimization nonconverged | −1573.014429919552 | no stationary ligand-assisted state |

The atom-resolved metrics are in `outputs/execution_jobs/job_26a8de7386434ef5afac6757a04a442e/outputs/structure_metrics.json`. The direct and Ru-directed N–N distances do not demonstrate bond formation. The three nonstationary electronic energies must not be subtracted to rank pathways: their structural identities and convergence statuses are not adequate for that comparison.

## Why the initial model was withdrawn

Managed analysis `job_8ebc14d319544046a35c70c7804e6da5` examined every available frame of the original singlet optimization. Its initial-frame nearest-neighbor inventory around additional N was:

- pyridine C 30: **0.444 Å**
- pyridine C 37: **0.614 Å**
- pyridine H 35: **0.690 Å**

Thus the initial additional N interpenetrated a pyridine ring. The large energy decrease along the optimization cannot be interpreted as ligand activation or N–N chemistry. An independent PM7 single-point diagnostic (`job_8e231f3d344f4cbca0efa1820317d2d1`) produced a heat of formation of **6,501,859.73740 kcal/mol** for this geometry, consistent with severe repulsion. PM7 was used only as a diagnostic, not for quantitative Ru thermochemistry.

Several rigid-fragment repairs were attempted. Pair-distance checks still found sub-ångström ligand contacts; the last diagnostic recorded a pyridine–pyridine minimum contact of **0.334 Å** and a bda–pyridine contact of **0.343 Å**. No repaired structure was therefore accepted as a reactant minimum. The relevant diagnostic is `outputs/execution_jobs/job_6ff597d9f06947bdb05d086a9499fbad/outputs/final_start_metrics.json`.

## Ligand-environment evidence

The only atom-resolved ligand-participation observation is the short H49–O3 distance in the nonconverged Ru-directed endpoint. The incoming N–H49 distance had increased to 2.171 Å, consistent geometrically with relocation of that hydrogen toward the carboxylate. However:

- the structure is not a converged intermediate;
- no proton-transfer saddle or connected path was found;
- N–N remains 4.527 Å;
- no validated charge, bond-order, or spin population analysis is available for the complex;
- the original starting geometry was invalid.

Accordingly, the supported statement is limited: **carboxylate proton transfer is a plausible competing hypothesis exposed by this trajectory, but its role in N–N formation is unresolved.** Pyridine and bda rearrangements in the invalid trajectories were not used as ligand-role evidence.

## Activation energies and thermodynamic references

No numeric Gibbs activation energy is reported. A valid elementary barrier would require the actual reactant state, any separated reagent needed by that step, a converged saddle, reaction-mode/connection checks, and compatible thermal corrections at 298.15 K. None of the required reactant/saddle pairs exists here.

The intended solution convention is 1 M in MeCN. Concentration corrections, electronic path energies, thermal corrections, and proton/electron-reservoir terms must remain separate. The supplied 0.50 V versus Fc+/0 and MeCN pH reference 15.1 are conditions, not barriers. No electron- or proton-reservoir correction was added to disguise the missing local chemical thermochemistry.

## Validity and limitations

- **Atom correspondence:** passed; the N–N and O–H measurements use consistent indices.
- **Starting-structure admissibility:** failed; severe interfragment contacts were quantified.
- **Stationarity:** failed for the complex and every reported NH3 approach; only NH3 converged.
- **Spin-state comparison:** unresolved because both ORCA states failed SCF.
- **Path validation:** no Hessian, imaginary-mode assignment, TS optimization, or IRC was obtained.
- **Ligand role:** unresolved; O–H relocation is a geometric observation only.
- **1 M Gibbs thermochemistry:** not computed; reporting a number would be unsupported.

The computational pyridine-ligated model also differs from the experimental NH3-ligated catalyst labels. Supplied whole-cycle N2 observations were not interpreted as local rates, target yields, or evidence for a specific elementary step. No full electrocatalytic cycle, exhaustive spin/conformer search, bcs comparison, N2 yield, or turnover frequency was investigated.

## Evidence and reproducibility

`report/results.json` contains the complete object, method, execution, result, claim, decision, validity-check, and limitation records. It links native inputs and outputs at their original paths. SHA256 values were computed over actual evidence-file bytes by managed job `job_32a06c15bfd74053909e8c769ebe6cb6`; its derived manifest is `outputs/execution_jobs/job_32a06c15bfd74053909e8c769ebe6cb6/outputs/evidence_manifest.json`.

The unresolved conclusion follows from missing stationary-point and path evidence, not from treating failed calculations as zeros or successful results.
