# Molecular explanation of backbone substitution effects in the PM6 / PM6-CN-x family

## 1. Question and approach

The task asks what molecular explanation connects the specified backbone substitution (replacement of a fraction of BDD sites by 3T-CN residues in PM6 to give PM6-CN-x) to changes in donor electronic behavior and aggregation tendency, and specifically which effects belong to the constituent units and which arise when the units are incorporated into the PM6-derived backbone.

Following `data/inputs/system.json` exactly, I built seven matched objects (all neutral closed shell; long alkyl groups replaced by methyl; free backbone ends capped with H):

| object | content | formula |
|---|---|---|
| A_bdtf | isolated BDT-F unit control | C20H12F2S4 |
| B_bdd | isolated BDD unit control | C20H12O2S4 |
| C_3tcn | isolated 3T-CN unit control | C15H11NS3 |
| D_j_bdd | BDT-F--BDD junction dimer (C2 to V1 pos-5) | C40H22F2O2S8 |
| E_j_3tcn | BDT-F--3T-CN junction dimer (C2 to 5") | C35H21F2NS7 |
| F_chain_bdd | BDT-F-BDD-BDT-F-BDD | C80H42F4O4S16 |
| G_chain_3tcn | BDT-F-BDD-BDT-F-3T-CN | C75H41F4NO2S15 |

The substituted terminal junction compared is the third BDT-F to the fourth unit (C6 to BDD pos-5, or C6 to 3T-CN 5"), with the unused unprimed 5 end of 3T-CN H-capped. All calculations are GFN2-xTB (xTB 6.7.1) native managed jobs: tight geometry optimizations with Wiberg bond orders, single points for frontier levels, relaxed dihedral scans of the compared junction, and fixed-geometry cofacial stacking proxies. Every calculation declares charge 0 and UHF 0.

## 2. What belongs to the isolated units

Frontier levels of the three unit controls (GFN2-xTB single points on optimized geometries):

| unit | HOMO (eV) | gap (eV) |
|---|---|---|
| BDT-F (A) | -10.239 | 2.719 |
| BDD (B) | -10.062 | 1.770 |
| 3T-CN (C) | -10.080 | 1.987 |

The unit-intrinsic picture: **BDD is the electron-poor, small-gap unit** (its ketone-fused dione core pulls the LUMO down to -8.29 eV); **3T-CN is intermediate** (extended terthiophene conjugation with the cyano group); **BDT-F is the deepest-HOMO, largest-gap unit**. These are properties of the residues on their own.

## 3. What incorporation into the backbone adds

Connecting the units through the defined backbone sites changes the frontier structure far more than the choice of unit does:

| object | HOMO (eV) | gap (eV) |
|---|---|---|
| D (BDT-F-BDD dimer) | -9.983 | 1.549 |
| E (BDT-F-3T-CN dimer) | -10.005 | 1.677 |
| F (BDT-F-BDD-BDT-F-BDD) | -9.906 | 1.342 |
| G (BDT-F-BDD-BDT-F-3T-CN) | -9.885 | 1.359 |

Going from the best (deepest-HOMO) unit A to the full chain F raises the HOMO by 0.33 eV and shrinks the gap by 1.38 eV. The substitution effect at the compared junction is an order of magnitude smaller: HOMO(E) - HOMO(D) = -0.021 eV in dimers; HOMO(G) - HOMO(F) = **+0.022 eV** and gap change **+0.017 eV** in the four-unit chains. The terminal-junction C-C bond is essentially identical in both chains (WBO 1.166 vs 1.162; 1.4253 vs 1.4277 A), so the small frontier shift is not a weakened-bond artifact.

**Conclusion: donor energetics are set primarily by backbone incorporation (conjugation across the defined junctions), not by which unit sits at the compared junction.** The 3T-CN substitution acts on the backbone through its geometry, not through a large frontier-level shift.

## 4. The junction-level conformational role of 3T-CN

Relaxed scans of the compared terminal junction (37 points, 0-360 deg, force constant 0.5; quadruples verified by bond distance):

| junction | barrier (kcal/mol) | minimum |
|---|---|---|
| D: BDT-F C2 - BDD V1p5 | 6.52 | ~175 deg (planar trans) |
| E: BDT-F C2 - 3T-CN C5pp | 5.73 | ~175 deg |
| F: J3 BDT-F C6 - BDD4 V1p5 | 6.71 | ~175 deg |
| G: J3 BDT-F C6 - 3T-CN4 C5pp | 5.90 | ~175 deg |

Two facts matter. First, the dimer-level ordering (3T-CN junction ~0.8 kcal/mol softer) **survives incorporation** into the four-unit chain - the isolated-junction conclusion transfers to the backbone. Second, the 3T-CN junction surface is flat: the unconstrained G optimization settles at a 19.5-deg-twisted junction that costs only 1.91 kcal/mol relative to the planar trans minimum. The 3T-CN residue's own inter-ring torsions are near planar in the optimized dimer and chain (S-C-C-S within ~0.6 deg). The molecular role of the substitution at the junction level is therefore **planarization/twist tolerance**: a softer junction well favors extended, planar conjugation along the PM6-CN-x backbone, which is the structural channel through which the substitution feeds back into donor energetics (at x = 5-20 percent, a weakly perturbing, planarizing comonomer).

(Provenance note: a first scan round accidentally passed RDKit 0-based indices to xTB as 1-based dihedral indices, rotating a non-junction torsion; those curves are superseded. All torsional conclusions use the corrected, bond-verified scans - see `outputs/analysis/scan_curves_corrected.json` and conclusion C4 in `report/results.json`.)

## 5. The molecular contribution to aggregation

Cofacial stacking proxies at matched geometry (3.45 A separation, 2.4 A lateral offset, principal-axis alignment, fixed-geometry GFN2-xTB single points):

| pair | E_stack (kcal/mol) |
|---|---|
| BDD...BDD | -24.73 |
| 3T-CN...3T-CN | -17.58 |

**The BDD unit carries the stronger two-body pi-stacking drive** (~7 kcal/mol per pair more stabilizing than 3T-CN at this geometry). The calculated, model-level statement is therefore: in PM6-CN-x the aggregation tendency contributed by pi-stacking remains BDD-dominated, while the 3T-CN substitution mainly modulates backbone planarity. The extrapolation that this translates into bulk morphology differences is a proposed implication, clearly separated from the calculated numbers.

## 6. One account

Replacing part of the BDD in PM6 by 3T-CN affects the donor through two separable molecular channels: (i) **an electronic channel that is weak at the backbone level** - the substituted junction shifts the chain HOMO by only +0.02 eV and the gap by +0.02 eV because junction electronic coupling is unchanged (WBO ~1.16) and both junctions conjugate similarly; and (ii) **a conformational channel that is the real molecular lever** - the terthiophene junction has a lower rotational barrier (5.9 vs 6.7 kcal/mol in the chains), a flatter well, and near-planar internal torsions, so 3T-CN incorporation favors a more planar backbone, which is precisely the structural variable that raises donor HOMOs and narrows gaps in this family (section 3). For aggregation, the stacking drive stays with BDD (-24.7 vs -17.6 kcal/mol per pair), so 3T-CN functions as a planarizing, weakly stacking comonomer rather than a stacking promoter. Which effects belong to the units and which to the backbone is thus resolved: unit identity fixes the stacking propensities and the intrinsic junction softness; incorporation into the conjugated backbone sets the donor frontier levels and converts junction softness into planarity.

## 7. Limitations and unresolved questions

- All results are GFN2-xTB; absolute frontier levels carry semiempirical error and are used comparatively under one identical protocol. A DFT refinement stage was planned but not executed in this run.
- Methyl side chains (per the finite-comparison convention) understate steric effects of 2-ethylhexyl/n-octyl on torsions and packing.
- Four-unit H-capped segments only; longer-chain frontier shifts are not captured, and the comparison is at fixed length and sequence.
- Stacking uses one fixed proxy geometry per pair, not a packing search.
- Scans are one-dimensional (single junction torsion).
- The xTB `--vipea`/`--vomega` flags produced no separate vertical IP/EA block in these logs, so donor energetics are reported from orbital eigenvalues and gaps only.
- The model cannot decompose the chain HOMO per residue (no Lowdin/Mulliken per-residue orbital-composition analysis was completed); how much of the G HOMO sits on 3T-CN remains unresolved at the quantitative level.
- Bulk aggregation free energies, sequence statistics and device quantities are outside scope and were not attempted.

## 8. Reproducibility

All calculations ran as managed jobs (native xTB via `submit_native_job`, RDKit analysis via `submit_analysis_program`); job directories with full stdout logs, optimized geometries, WBO files and scan logs are under `outputs/execution_jobs/`. The complete quantitative record, per-quantity provenance and the superseded-scan documentation are in `report/results.json` and `outputs/analysis/scan_curves_corrected.json`.
