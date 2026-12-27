# Static nonlinear-optical response and tensor character of four helicenes

## 1. Question, scope and what is deliberately not claimed

The question is what structure-response relationship can be established for the four supplied helicenes (C30H18, C36H20, C48H24, C52H24) from their static nonlinear optical response and their tensor character, together with the physical basis and the limits of that relationship inside this four-member family. Prediction of new derivatives, finite-frequency response, bulk performance, a prescribed torsion-intervention grid and unique structural causality were out of scope and were not attempted.

Everything below refers to complete gas-phase neutral singlet molecules at zero optical frequency. The observable is the isotropically averaged hyper-Rayleigh-scattering quantity

    beta_HRS(0;0,0) = sqrt(<beta_ZZZ^2> + <beta_XZZ^2>)

with the brackets denoting an average over the uniform SO(3) orientation ensemble, the incident polarisation along laboratory Z and the scattered polarisation along laboratory X (90 degree detection). The tensor convention is beta_ijk = d^3E/(dF_i dF_j dF_k) (dipole/dipole/dipole) in the static limit omega = 0; ORCA prints this third energy derivative as the raw Cartesian tensor in atomic units. The unit conversion is 1 a.u. = 8.63922e-33 esu. `beta_total` (the norm of the whole tensor) and any single Cartesian component are *different* observables; the total norm is reported below only to make visible that the two orderings differ, and no claim is built on it.

## 2. How the computation was organised

1. **Geometries.** GFN2-xTB tight optimisations of the four supplied mapped graphs and B3LYP/def2-SVP Tight optimisations with ORCA 6.1.1; all eight optimisations converged. The raw embedding of these fused aromatic graphs needed several attempts (see the failed attempts below); the production geometries come from the predefined optimise_geometry action, which starts from the RDKit coordinate-generation candidate with MMFF94s relaxation.
2. **Static tensors.** 20 ORCA 6.1.1 static first-hyperpolarizability single points (`%elprop Polar/Dipole/Hyperpol`, `freq_r 0.00`, `freq_i 0.00`) forming a five-protocol matrix: {B3LYP, HF} x {def2-SVP, def2-TZVP} x {B3LYP geometry, xTB geometry}. Two water single points were added as validation cases. All 22 terminated normally with converged SCF.
3. **Observables.** A validated analysis program computes the orientation average, the irreducible J=1/J=3 decomposition, the depolarization ratio, the structural descriptors, the symmetry-frame anatomy, the series comparison and the balance classification.

The protocol matrix is not decoration: it is what allows the statement *which comparisons the evidence resolves* to be made at all, and it is what exposes which conclusions are protocol-dependent.

### Validation of the analysis chain

The orientation-average implementation is validated by six self-tests, all passing: the analytic single-component tensor (beta_zzz = 1 a.u. gives <beta_ZZZ^2> = 1/7 and <beta_XZZ^2> = 1/35), rotation invariance, agreement with an independent 400000-sample quaternion Monte-Carlo estimator, quadrature convergence between the 32x24x24 and 64x48x48 grids (< 1e-6), the depolarization bound 1.5 <= DR <= 9 on random symmetric tensors, and reference pure J=1 and pure J=3 tensors giving DR = 9 and DR = 1.5. The J=1 and J=3 sector norms are obtained twice and independently, from the two defining relations and from the orthogonal projector P1 = (1/5)(delta_ij s_k + delta_ik s_j + delta_jk s_i) with s_i = sum_j beta_ijj; the two determinations agree to better than 1e-13 relative in every case. The two water validation cases give beta_HRS = 0.137 and 0.115 1e-30 esu with DR = 4.75 and 4.28, consistent with a dipolar C2v response.

## 3. The static responses

Reference protocol: B3LYP/def2-SVP on the B3LYP/def2-SVP Tight-optimised geometry.

| compound | formula | beta_HRS (1e-30 esu) | rho = ||J=3||/||J=1|| | J=1 intensity weight | J=3 intensity weight | DR | HOMO-LUMO (eV) | alpha_iso (a.u.) | mu (a.u.) | ||beta|| (1e-30 esu) |
|---|---|---|---|---|---|---|---|---|---|---|
| compound 1 | C30H18 | 0.8688 | 0.638 | 0.851 | 0.149 | 5.917 | 3.826 | 336.6 | 0.0232 | 2.017 |
| compound 3 | C36H20 | 2.7820 | 1.401 | 0.543 | 0.457 | 3.218 | 1.805 | 496.8 | 0.1327 | 7.487 |
| compound 5 | C48H24 | 1.2133 | 1.616 | 0.472 | 0.528 | 2.870 | 1.995 | 604.2 | 0.2348 | 3.360 |
| compound 7 | C52H24 | 0.7099 | 11.985 | 0.016 | 0.984 | 1.530 | 1.603 | 704.4 | 0.3013 | 2.290 |

The four responses span less than one order of magnitude and are therefore directly comparable. The ordering by beta_HRS is 3 > 5 > 1 > 7, while the ordering of the total tensor norm is 3 > 5 > 7 > 1: the two observables do not agree, which is exactly why the task-defined observable was used throughout and the total norm was not used for any claim.

### Sensitivity and what the evidence actually resolves

The absolute spread of beta_HRS over the five protocols (a comparison-of-computations diagnostic, **not** a calibrated error bound and **not** a confidence interval) is:

| compound | min | max | absolute spread | relative to reference |
|---|---|---|---|---|
| compound 1 | 0.3003 | 1.0609 | 0.7607 | 87.6 % |
| compound 3 | 1.9474 | 2.8871 | 0.9397 | 33.8 % |
| compound 5 | 0.4584 | 1.5100 | 1.0516 | 86.7 % |
| compound 7 | 0.5244 | 1.4145 | 0.8901 | 125.4 % |

A pair is called resolved when the signed difference exceeds the larger of the two compounds' spreads. Applying that rule:

| pair | signed difference (reference protocol) | resolution limit | verdict |
|---|---|---|---|
| compound 1 vs compound 3 | -1.9132 | 0.9397 | **resolved**: compound_3>compound_1 |
| compound 1 vs compound 5 | -0.3445 | 1.0516 | unresolved |
| compound 1 vs compound 7 | +0.1589 | 0.8901 | unresolved |
| compound 3 vs compound 5 | +1.5687 | 1.0516 | **resolved**: compound_3>compound_5 |
| compound 3 vs compound 7 | +2.0721 | 0.9397 | **resolved**: compound_3>compound_7 |
| compound 5 vs compound 7 | +0.5034 | 1.0516 | unresolved |

Only three orderings survive: compound_3 > compound_1, compound_3 > compound_5 and compound_3 > compound_7. The pairs 1/5, 1/7 and 5/7 are comparable in magnitude and their fine ordering is **unresolved**; this is reported as unresolved rather than as an ordering. The same three relations are resolved in four of the five protocols; in the Hartree-Fock/def2-SVP protocol compound_7 > compound_1 is additionally resolved and compound_3 > compound_7 is not, which is itself the demonstration that the fine ordering is not robust.

## 4. Tensor character: J=1 versus J=3

The static tensor is decomposed into its irreducible spherical-tensor components. With A = <beta_ZZZ^2> and B = <beta_XZZ^2>,

    <beta_ZZZ^2> = (9/45) B1^2 + (6/105) B3^2
    <beta_XZZ^2> = (1/45) B1^2 + (4/105) B3^2
    B1^2 = 6A - 9B      B3^2 = (63/2) B - (7/2) A

so rho = ||beta(J=3)||/||beta(J=1)|| = sqrt(B3^2/B1^2) is the amplitude ratio, and the orientationally averaged intensity splits as A+B = (10/45) B1^2 + (10/105) B3^2 into the weights I1 = (10/45) B1^2/(A+B) and I3 = (10/105) B3^2/(A+B), which sum to one. The depolarization ratio DR = A/B is bounded by 9 for a pure J=1 tensor and 1.5 for a pure J=3 tensor; all 22 cases lie inside these bounds.

### Amplitude dominance and intensity dominance are different statements

Because the J=3 sector enters the intensity with the smaller weight 10/105 against 10/45 for J=1, amplitude dominance requires only rho > 1 while intensity dominance requires rho > sqrt(7/3) = 1.5275. In the reference protocol compound_3 (rho = 1.401) and compound_5 (rho = 1.616) are both J=3-dominant *in amplitude*, but only compound_5 is J=3-dominant *in the intensity* (I3 = 0.528); compound_3 remains J=1-dominant in the intensity (I1 = 0.543). Reporting only the amplitude ratio would misdescribe compound_3.

### Stability of the balance across the protocol matrix

The classification rule was fixed before the comparison: an indicator is *resolved* when it takes the same value in all five protocols and *unresolved* when it changes.

| compound | rho range over the five protocols | amplitude verdict | intensity verdict |
|---|---|---|---|
| compound 1 | 0.620 - 1.216 | unresolved | resolved as J1 dominant |
| compound 3 | 1.233 - 1.593 | resolved as J3 dominant | unresolved |
| compound 5 | 1.140 - 1.616 | resolved as J3 dominant | unresolved |
| compound 7 | 2.416 - 11.985 | resolved as J3 dominant | resolved as J3 dominant |

So the balance is resolved for compound_1 (J=1-dominant in the intensity in all five protocols) and for compound_7 (J=3-dominant in amplitude *and* intensity in all five protocols), and it is **unresolved** for compounds 3 and 5, whose intensity dominance flips between protocols. Compound_1's amplitude dominance is itself unresolved: rho crosses 1 between the B3LYP and Hartree-Fock protocols and between the two geometry protocols (range 0.620 to 1.216). The convention was not changed to make any of these cases look resolved.

## 5. The molecular frame: symmetry and folding

To relate the tensor to the shape of the framework the molecular frame has to be tied to the molecule. A candidate two-fold axis is a direction about which the molecule maps onto itself under a 180 degree rotation. The candidates were searched over the three principal axes of the mass-weighted inertia tensor and over a 2001-direction Fibonacci sphere scan, so a genuine two-fold axis cannot be missed by construction. Each candidate was scored twice: by the 180-degree image RMS residual of the heavy atoms, and by the perpendicular component of the dipole. The second criterion is the decisive one: under a genuine C2 rotation the perpendicular dipole components change sign and must vanish, whereas the 180-degree image test alone also accepts mirror-type matches of a planar framework.

| compound | best image residual (Angstrom) | perpendicular dipole (a.u.) | J=1 axial fraction | heavy-atom planarity RMS (Angstrom) | two-fold axis |
|---|---|---|---|---|---|
| compound 1 | 0.010 | 0.0003 | 1.0000 | 1.315 | yes |
| compound 3 | 1.530 | 0.0580 | 0.3977 | 1.432 | no |
| compound 5 | 0.082 | 0.0020 | 1.0000 | 1.316 | yes |
| compound 7 | 0.015 | 0.0019 | 0.9672 | 1.242 | yes |

Compounds 1, 5 and 7 have a genuine two-fold axis and place the dipolar sector essentially along the helical axis (axial fractions 1.000, 1.000 and 0.967) - the vanishing perpendicular dipole and the axial alignment are two independent confirmations of the same symmetry. Compound_3 has no two-fold axis in either optimised geometry (best residual 1.53 Angstrom in the B3LYP geometry, 1.68 Angstrom in the xTB geometry) and only 0.398 of its J=1 sector is axial.

### Geometric descriptors and the structure-response relation

| compound | Rg heavy (Angstrom) | span (Angstrom) | terminal-ring centroid distance (Angstrom) | terminal-ring plane angle (deg) | six-membered rings |
|---|---|---|---|---|---|
| compound 1 | 3.27 | 7.66 | 5.17 | 34.6 | 7 |
| compound 3 | 3.74 | 10.12 | 7.64 | 57.3 | 9 |
| compound 5 | 4.14 | 11.18 | 8.45 | 29.2 | 13 |
| compound 7 | 4.35 | 11.59 | 8.87 | 24.9 | 15 |

The size descriptors increase monotonically from compound_1 to compound_7, while the response does not: 3 > 5 > 1 > 7. Correlating log(beta_HRS) with each descriptor in the reference protocol:

| descriptor | Pearson r with log(beta_HRS) | Spearman rho | Pearson r with rho | Spearman rho with rho |
|---|---|---|---|---|
| radius_of_gyration_heavy (A) | -0.191 | -0.40 | 0.723 | 1.00 |
| molecular_span (A) | 0.012 | -0.40 | 0.612 | 1.00 |
| max_radius_from_centre (A) | 0.132 | -0.40 | 0.600 | 1.00 |
| mean_pairwise_distance (A) | -0.194 | -0.40 | 0.720 | 1.00 |
| terminal_ring_centroid_distance (A) | 0.054 | -0.40 | 0.602 | 1.00 |
| terminal_ring_plane_angle (deg) | 0.925 | 0.80 | -0.525 | -0.80 |
| n_six_membered_rings | -0.374 | -0.40 | 0.775 | 1.00 |

The per-protocol picture is:

| protocol | terminal-ring plane angle | best size descriptor | size range (Pearson r) |
|---|---|---|---|
| b3lyp_def2svp_orca_geometry | +0.925 | max_radius_from_centre (A) +0.132 | -0.374 to +0.132 |
| hf_def2svp_orca_geometry | +0.529 | max_radius_from_centre (A) +0.518 | +0.174 to +0.518 |
| b3lyp_def2svp_xtb_geometry | +0.817 | max_radius_from_centre (A) +0.243 | -0.237 to +0.243 |
| hf_def2svp_xtb_geometry | +0.575 | max_radius_from_centre (A) +0.706 | +0.287 to +0.706 |
| b3lyp_def2tzvp_orca_geometry | +0.885 | max_radius_from_centre (A) +0.302 | -0.214 to +0.302 |

Two statements emerge, and their protocol dependence must be stated with them:

* **Framework extension does not explain the response in the B3LYP-based protocols.** There every size descriptor is uncorrelated or weakly negatively correlated with log(beta_HRS) (Pearson r between -0.37 and 0.30; Spearman -0.4 in the reference protocol and in the B3LYP/xTB-geometry protocol), while the size axis itself is strictly monotonic and the response is not. In the two Hartree-Fock protocols, however, the size descriptors correlate weakly to moderately positively with log(beta_HRS) (Pearson r up to 0.52 for HF/def2-SVP and 0.71 for HF/xTB), so the exclusion of a size contribution is supported for the reference functional and only partially supported across the whole matrix.
* **The folding angle correlates with the response in every protocol.** Pearson r = 0.925 (Spearman 0.8) in the reference protocol, 0.817 and 0.885 in the B3LYP/xTB-geometry and B3LYP/def2-TZVP protocols, and 0.529 and 0.575 in the two Hartree-Fock protocols. In the three B3LYP-based protocols it is also the best-correlating descriptor of the seven tested, ahead of every size descriptor; in the Hartree-Fock/xTB protocol that preference disappears and the maximum radius from the centre takes over (0.71 against 0.575).

A second, independent pattern: **rho tracks the size monotonically** (Spearman rho = 1.0 in the reference protocol for every size descriptor) and correlates inversely with the folding angle (Spearman -0.8). The tensor character is therefore ordered by the series even where the response magnitude is not.

## 6. What the structure-response relationship is, and where it stops

The supported statement is an **association**, not an isolated cause:

* The static response of the four members is organised by how strongly the helical framework folds its terminal aromatic wings over each other (terminal-ring plane angle) and by the alignment of the dipolar sector along the helical axis, and in the B3LYP-based protocols **not** by how large the framework is. The size exclusion is weaker in the Hartree-Fock protocols, so this part of the relationship is protocol-dependent rather than absolute.
* The tensor character is organised differently: it becomes progressively more octupolar along the series (rho = 0.638, 1.401, 1.616, 11.985), tracking framework extension rather than the folding angle.
* The two patterns cross at compound_3, which has the largest response, the largest folding angle (57.3 degrees), the largest terminal-ring separation after compound_5 and the only broken two-fold symmetry. Its enhanced response therefore cannot be assigned to any single one of these descriptors.

This is the limit of what four members can show. The folding angle, the framework size, the symmetry alignment and the HOMO-LUMO gap (3.83, 1.80, 2.00 and 1.60 eV) all covary across the series, and with four points no two of them can be separated. The correlation coefficients are descriptive; they carry no calibrated significance and no error bound. The protocol spreads show that the fine ordering of compounds 1, 5 and 7 is not resolved, and that the intensity dominance of compounds 3 and 5 is not resolved. The exclusion of a size contribution holds only in the B3LYP-based protocols. Prediction for derivatives outside this family is not warranted by this evidence.

## 7. Method notes, deviations and failed attempts

**Deviations from the naive route, and their effect.**

* The native ORCA B3LYP implementation refuses the third energy derivative ("This is currently not available natively with ORCA. Please, use the LibXC version"), so all DFT cases use the LibXC route `Functional hyb_gga_xc_b3lyp`. This is a different functional implementation of the same functional, and it is used consistently for every case, so it does not affect comparability within the series.
* Embedding the supplied fused aromatic graphs directly was unreliable: RDKit UFF, ETKDGv3 with explicit hydrogens and the OpenBabel gen3d route all failed, and only the coordinate-generator route with MMFF94s relaxation succeeded. The production geometries therefore come from the predefined optimise_geometry action (GFN2-xTB and ORCA B3LYP/def2-SVP), started from that candidate. This affects only where the starting geometry came from, not the response protocol itself; the independent xTB/B3LYP geometry axis measures how much that choice matters.
* The analysis program was written against the task's fixed definition of the observable and decomposition. Its first working version used an incorrect normalisation of the orientation average (a factor pi^2 in one version, a factor of two in another); both were caught by the analytic single-component test and the independent Monte-Carlo estimator and were superseded. Only the final, self-tested version contributes to any number above.

**Failed attempts, retained.**

| attempt | failure | what was changed |
|---|---|---|
| embedding diagnostic v1 | RDKit UFF query raised `Bad Conformer Id` | switched to the coordinate-generator route with MMFF94s relaxation |
| geometry stage v1 | `no embedding succeeded for compound_1` | added OpenBabel route |
| geometry stage v2 | OpenBabel `OBBuilder` has no `SetForceField` | switched to ETKDG and coordinate generation |
| geometry stage v3 | `rdCoordGen.AddCoords returned None`; OpenBabel `gen3d` unavailable | relaxed with MMFF94s, which succeeded; production geometries taken from the optimise_geometry action |
| ORCA deck diagnostics v1-v3, v5 | `ERROR: expect a '$', '!', '%', '*' or '[' in the input` (stray `END` keyword) | generator corrected; all 20 production decks then ran |
| ORCA diagnostic v4 | native ORCA B3LYP cannot deliver the third derivative | adopted the LibXC route |
| HRS analysis v1 | `expected 27 hyperpolarizability components, parsed 0` (ORCA prints label and value on the same line) | parser rewritten |
| HRS analysis v2 | `Object of type bool is not JSON serializable` | explicit JSON-safe conversion |
| HRS analysis v9 | `NameError: cannot access free variable 'j'` in the trace-vector helper | rewritten with explicit loops |

## 8. Artefacts

| content | path |
|---|---|
| case index (22 cases with ORCA job ids) | `outputs/analysis/case_index.json` |
| static HRS output: observable, conventions, self-tests, 22 tensors | `outputs/analysis/hrs_results.json` |
| static HRS table | `outputs/analysis/hrs_table.csv` |
| protocol index (five protocols) | `outputs/analysis/protocol_index.json` |
| series comparison: values, differences, spreads, verdicts, correlations | `outputs/analysis/series_comparison.json` |
| series table | `outputs/analysis/series_table.csv` |
| structural descriptors | `outputs/analysis/structure_descriptors.json`, `outputs/analysis/structure_table.csv` |
| symmetry-frame tensor anatomy | `outputs/analysis/tensor_anatomy.json`, `outputs/analysis/tensor_anatomy_table.csv` |
| amplitude vs intensity dominance classification | `outputs/analysis/tensor_balance.json`, `outputs/analysis/tensor_balance_table.csv` |
| analysis programs (verbatim) | `outputs/analysis/code/*.py` |
| native ORCA decks | `outputs/orca_decks/*.inp` |
| native ORCA logs | `outputs/orca_outputs/*.out` |
| optimised geometries | `outputs/structures/*.xyz` |
| retained failure diagnostics | `outputs/analysis/failure_logs/*.log` |
| evidence index with SHA-256 of every cited artefact | `outputs/analysis/evidence_manifest.json` |

Every managed job of this run is retained under `outputs/execution_jobs/<job_id>/` with its input deck, stdout, stderr and collected outputs.

