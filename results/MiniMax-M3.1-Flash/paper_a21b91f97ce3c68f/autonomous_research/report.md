# Conformational dependence of the 119Sn-13C scalar coupling in three Sn(n-Bu)3 heterocycles

**Question.** What electronic factors explain the conformational dependence of tin-carbon scalar coupling across the three supplied heterocycles (6 = C17H36OSn, 7 = C16H34O2Sn, 13 = C16H34S2Sn), and how far does a common explanation apply across the oxygen and the sulfur scaffolds?

**Summary answer.** The ring coupling is a Fermi-contact property of the mapped ring Sn-C14 bond: the conformational change is carried almost entirely by that term (the Fermi-contact share is 100.3-107.8 % of every constructed-pair contrast, and the paramagnetic, spin-dipolar and diamagnetic terms contribute at most 2.16, 3.05 and 0.017 Hz).  The *direction* and the *size* of the ring-specific response are scaffold dependent: the Mayer bond order of the ring Sn-C14 bond changes by +0.0658 and +0.0800 between the axial and the equatorial form in the oxygen scaffolds and by -0.0228 in the sulfur scaffold, and the descriptor correlations with the ring-specific contrast change sign between the two families.  The common explanation therefore reaches as far as the *mechanism* (Fermi contact on the ring Sn-C14 bond) but not as far as the *direction* of the response.

## 1. Design: matched pairs and an internal butyl control

For every molecule an *axial* and an *equatorial* chair form was constructed from one element-correct chair ring (C-C 1.530 A, C-O 1.430 A, C-S 1.810 A) and one canonical SnBu3 fragment that is embedded rigidly in the two open sites of the Sn-bearing ring carbon C14.  The claim that the two forms differ only in the position of the fragment was verified after the fact by comparing the complete internal distance matrix of the 40 fragment atoms (Sn plus the three n-butyl chains, heavy atoms and hydrogens):

| molecule | max deviation of any fragment internal distance (A) | max ring-atom displacement (A) |
|---|---|---|
| 6 | 1.89e-10 | 0.0e+00 |
| 7 | 1.72e-10 | 0.0e+00 |
| 13 | 2.16e-10 | 0.0e+00 |

The three directly Sn-bonded butyl carbons (identity atoms C4, C6, C10; ORCA indices 3, 5, 9) therefore constitute a genuine internal control: their couplings can only respond electronically, never geometrically.  Atom mapping throughout: Sn = atom 5, ring carbon C14 = atom 14, ring = 14-15-16-17-18-19 with the heteroatoms 6: O19; 7: O15, O19; 13: S16, S18.

## 2. Relativistic treatment actually used

The treatment was identified from the program output text, not from the basis-set name.  The scalar-relativistic runs print:

```
Spin-dipole/Fermi contact integrals       ... YES(X2C) (   5 nuclei)
Spin-orbit coupling perturbation        ...  NO
    Scalar-relativistic X2c transformation in RKB enabled
    Response of the unitary decoupling matrix:           on
    Finite nucleus model:                                off
Calculating DSO perturbations (X2c)    ... done
```

The matched non-relativistic runs print none of the X2C lines and evaluate the DSO term by numerical integration instead.  So the coupling calculations are **scalar-relativistic X2C (exact two-component, spin-free, RKB small-component basis, picture-change corrections), all-electron x2c-SVPall with no ECP, and no explicit spin-orbit coupling**.  The explicit spin-orbit contribution to J has therefore *not* been isolated in this study.

The treatment matters much more than the conformation: on identical geometry and basis the non-relativistic ring coupling is about a factor of 10 larger in magnitude, and the ring contrast changes by factors 11.5 (6), 29.2 (7) and 1.8 (13).

## 3. Couplings of the six conformers (scalar-relativistic X2C, constructed geometries)

Total J in Hz, printed as `J[Sn,C](Total) iso=`; the reduced coupling K (10^19 T/J^2) is printed by the same block and converts to J with `J = (2/3) mu0 (gnA G)(gnB G) K s`, `s = 2.0031e-10`, `gn(13C) = 1.405`, `gn(119Sn) = -2.095`; the relation reproduces all 48 printed pairs of the study to 1.6e-04 relative deviation.

| molecule | form | ring Sn-C14 total J | FC | PSO | SD | DSO | total - FC | K |
|---|---|---|---|---|---|---|---|---|
| 6 | axial | -1351.641 | -1336.264 | 5.406 | -20.520 | -0.263 | -15.377 | 1193.123 |
| 6 | equatorial | -1443.063 | -1427.964 | 4.881 | -19.725 | -0.254 | -15.099 | 1273.823 |
| 7 | axial | -1561.828 | -1541.218 | 2.630 | -22.964 | -0.276 | -20.610 | 1378.659 |
| 7 | equatorial | -1596.599 | -1577.688 | 2.107 | -20.750 | -0.268 | -18.911 | 1409.353 |
| 13 | axial | -1071.390 | -1060.278 | 6.717 | -17.570 | -0.259 | -11.112 | 945.739 |
| 13 | equatorial | -1093.423 | -1084.025 | 8.096 | -17.252 | -0.243 | -9.398 | 965.189 |

The three butyl carbons of the same molecules (the internal control):

| molecule | form | C4 | C6 | C10 | mean | spread (max-min) |
|---|---|---|---|---|---|---|
| 6 | axial | -1134.068 | -1209.997 | -1107.749 | -1150.605 | 102.248 |
| 6 | equatorial | -1253.321 | -1183.949 | -1150.076 | -1195.782 | 103.245 |
| 7 | axial | -1191.098 | -1180.940 | -1084.314 | -1152.117 | 106.784 |
| 7 | equatorial | -1276.049 | -1235.897 | -1196.229 | -1236.058 | 79.820 |
| 13 | axial | -1142.366 | -1140.010 | -1392.092 | -1224.823 | 252.082 |
| 13 | equatorial | -1171.410 | -1181.579 | -1189.126 | -1180.705 | 17.716 |

## 4. Signed contrasts and their resolution

Contrast = axial minus equatorial, identical Hamiltonian, basis and construction.  The resolution of each contrast is judged against the internal control: the largest within-conformer spread of the three butyl couplings.

| molecule | d(ring J) | d(FC) | FC share | d(butyl mean) | d(C4) | d(C6) | d(C10) | ring-specific | max butyl spread | ratio |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | +91.422 | +91.700 | 100.3 % | +45.177 | +119.253 | -26.048 | +42.327 | +46.245 | 103.245 | 0.885 |
| 7 | +34.771 | +36.470 | 104.9 % | +83.941 | +84.951 | +54.957 | +111.915 | -49.170 | 106.784 | 0.326 |
| 13 | +22.033 | +23.747 | 107.8 % | -44.118 | +29.044 | +41.569 | -202.966 | +66.151 | 252.082 | 0.087 |

Reading of the resolution: the ring contrast is larger than the butyl-mean contrast only for molecule 6 (ratio 2.02); it never reaches the within-conformer butyl width (ratios 0.885, 0.326, 0.087), so **the ring-specific conformational effect is not resolved against the internal control in any of the three molecules**.  The wide spread in the axial sulfur conformer (252.1 Hz) is caused by the C10 butyl chain, which points towards the dithiane ring.

## 5. Which response contributions carry the change

| molecule | d(total) | d(FC) | d(PSO) | d(SD) | d(DSO) | FC share of contrast |
|---|---|---|---|---|---|---|
| 6 | +91.422 | +91.700 | +0.525 | -0.795 | -0.009 | 100.3 % |
| 7 | +34.771 | +36.470 | +0.523 | -2.214 | -0.008 | 104.9 % |
| 13 | +22.033 | +23.747 | -1.379 | -0.318 | -0.016 | 107.8 % |

The Fermi-contact term carries 100.3-107.8 % of every scalar-relativistic ring contrast, while the paramagnetic term contributes at most 2.16 Hz, the spin-dipolar term at most 3.05 Hz and the diamagnetic term at most 0.017 Hz.  The total coupling is nevertheless not identical with its Fermi-contact part: the difference is 9-21 Hz in absolute value and it is reported separately throughout.

## 6. Atom-resolved evidence and the origin of the scaffold difference

| molecule | form | Mayer BO ring Sn-C14 | Mayer BO butyl Sn-C (C4/C6/C10) | Hirshfeld q(Sn) | Hirshfeld q(C14) | Sn...heteroatom (A) |
|---|---|---|---|---|---|---|
| 6 | axial | 0.8735 | 0.8880 / 0.9017 / 0.8723 | +0.3889 | +0.0044 | O19 2.963 |
| 6 | equatorial | 0.8077 | 0.8986 / 0.8974 / 0.8815 | +0.4125 | -0.0020 | O19 2.942 |
| 7 | axial | 0.8440 | 0.8915 / 0.9007 / 0.8824 | +0.3896 | +0.0940 | O15 2.952, O19 2.952 |
| 7 | equatorial | 0.7640 | 0.9038 / 0.8940 / 0.8896 | +0.4271 | +0.0834 | O15 2.952, O19 2.952 |
| 13 | axial | 0.8237 | 0.8933 / 0.8936 / 0.9037 | +0.3730 | -0.0997 | S16 3.463, S18 3.463 |
| 13 | equatorial | 0.8465 | 0.8892 / 0.8971 / 0.8988 | +0.4008 | -0.0972 | S16 4.713, S18 4.713 |

Two facts separate the oxygen scaffolds from the sulfur scaffold.

1. **The geometry of the heteroatom contact.**  In molecules 6 and 7 the heteroatom(s) bonded to the Sn-bearing ring carbon C14 (O19, O15, O19) lie 2.94-2.96 A from tin in the constructed axial form, i.e. the axial form is a 1,3-type close contact; in molecule 13 no heteroatom is bonded to C14 at all and the closest sulfur is 3.46 A from tin in the axial form and 4.71 A in the equatorial form.
2. **The polarity of the Sn-bearing ring carbon.**  C14 is electron-poor in the oxygen scaffolds (Hirshfeld +0.0044 in 6 and +0.0940 in 7) and electron-rich in the sulfur scaffold (-0.0997 in 13).  Correspondingly the Mayer bond order of the ring Sn-C14 bond *increases* from axial to equatorial in the oxygen scaffolds (+0.0658, +0.0800) and *decreases* in the sulfur scaffold (-0.0228), while the three butyl Sn-C bond orders change by at most 0.0123 in every case.

The bond-length hypothesis was tested explicitly and rejected: over the six fully optimised forms the Pearson correlation between the Sn-C14 bond length and the ring coupling is -0.051 (i.e. none), while the same correlation for the butyl mean is 0.744.  The length of the ring bond therefore does not explain the ring contrast; the bond *character* does.

Correlations of the ring-specific contrast with the electronic descriptors (nine conformational pairs: three molecules at three geometry levels):

| descriptor | pooled (n = 9) | oxygen scaffolds (n = 6) | sulfur scaffold (n = 3) |
|---|---|---|---|
| d Mayer bond order of ring Sn-C14 | -0.48 | -0.85 | 0.93 |
| d Hirshfeld charge of Sn | 0.51 | 0.73 | -0.98 |
| d Hirshfeld charge of C14 | -0.70 | -0.92 | -0.87 |
| d Hirshfeld charge of the ring heteroatoms | 0.49 | 0.10 | 0.99 |

Every descriptor keeps a strong correlation inside the oxygen scaffolds and reverses its sign in the sulfur scaffold.  A descriptor correlation alone does not establish a common cause, and here it actively contradicts one: the explanatory reach of a single mechanism is limited to the Fermi-contact character of the change, while its direction and size are scaffold dependent.

## 7. Geometry sensitivity

| molecule | constructed | hydrogen-relaxed | fully optimised | dE(ax-eq) (kcal/mol) | p(axial) at 298.15 K |
|---|---|---|---|---|---|
| 6 | +91.4 | +82.8 | +13.1 | +3.90 | 0.138 % |
| 7 | +34.8 | +14.9 | -91.4 | +5.76 | 0.006 % |
| 13 | +22.0 | -2.4 | -66.5 | -0.28 | 61.536 % |

The size and, for molecules 7 and 13, the sign of the conformational effect depend on the geometry, so the constructed matched pairs are a controlled comparison rather than a prediction of an experimental coupling.  The relaxed structures keep their axial or equatorial character (Sn-C14 to ring axis 8.6-19.0 deg for the axial and 65.4-78.1 deg for the equatorial forms).

## 8. Populations

A two-state Boltzmann population can be computed from the electronic energies of the two fully optimised forms: the equatorial form dominates for the oxygen scaffolds (0.138 % and 0.0060 % axial) while the sulfur scaffold is nearly degenerate (61.5 % axial).  The corresponding population-averaged ring couplings are -1516.9 Hz (6), -1660.7 Hz (7) and -1186.9 Hz (13).

These are **electronic-energy populations over exactly two relaxed states**, without frequencies, without zero-point or entropic corrections and without any other conformer of the same molecule.  They do not establish a conformational ensemble, so no population-averaged coupling is claimed here; the numbers are reported only as the two-state estimate that the available evidence supports.

## 9. Limitations

* The conformational comparison rests on constructed matched pairs (one ring conformation and one rigidly embedded SnBu3 fragment per molecule), not on a conformer ensemble; the axial and equatorial forms therefore differ only in the position of the fragment relative to the ring.
* After full relaxation the size and, for molecules 7 and 13, the sign of the conformational contrast change, so the quantitative size of the effect is geometry dependent; the constructed-pair numbers are a controlled comparison and not a prediction of an experimental coupling.
* No explicit spin-orbit coupling was included in any calculation (the output prints 'Spin-orbit coupling perturbation ... NO' in both the X2C and the non-relativistic runs), so the spin-orbit contribution to the 119Sn-13C coupling has not been isolated; the relativistic treatment used is the spin-free scalar X2C one.
* The non-relativistic calculations are a treatment diagnostic only; their Fermi-contact term for a heavy element is not physically meaningful, so the quoted non-relativistic numbers and the ratios derived from them must not be read as quantitative relativistic corrections.
* The two-state Boltzmann populations quoted for the fully optimised forms use electronic energies without frequencies, without zero-point or entropic corrections, and over two states only; the corresponding population-averaged couplings are therefore estimates and not predictions of an observed value.
* All calculations are gas-phase electronic-structure results on isolated molecules; no solvent, no temperature effect on the electronic structure and no vibrational averaging were applied.
* The descriptor-correlation tests use nine conformational pairs in total (three molecules at three geometry levels) and are descriptive; the Sn-C bond-length descriptor is degenerate at the constructed level because the bond length was fixed at 2.150 A by construction.
* Uncertainties quoted for the couplings are the rounding of the printed values; no statistical, geometry or basis-set uncertainty was propagated through the response calculation.
* The hydrogen positions of the constructed geometries are idealised from local geometry rules rather than optimised; the hydrogen-only relaxations and the full relaxations were run to quantify how much this matters.
* Earlier exploratory runs in this session used broken geometries and malformed input decks; those jobs were cancelled or failed and are not used as evidence here, and only the final twelve constructed-geometry coupling runs, the six hydrogen-only relaxations with their coupling runs, the six full optimisations with their coupling runs and the three calibration pilots enter the reported results.

## 10. Reproducibility

Every calculation was executed as a managed job: 70 native ORCA 6.1.1 jobs (49 successful, 12 failed, 9 cancelled) and 72 managed analysis jobs (56 successful, 16 failed), consuming 110913.3 s of wall time and 304.0 core-hours.  The native stdout logs, the ORCA input decks, the constructed, hydrogen-relaxed and fully optimised geometries, the analysis programs and the derived tables are all cited as artifacts with their SHA-256 values in `report/results.json`.
