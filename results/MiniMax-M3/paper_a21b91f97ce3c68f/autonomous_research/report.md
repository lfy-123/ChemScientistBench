# Conformational dependence of 119Sn-13C scalar coupling in three neutral SnBu3 heterocycles

**Research question.** What electronic factors explain the conformational dependence of tin-carbon scalar coupling across the three supplied heterocycles, and how far does a common explanation apply across the oxygen and sulfur scaffolds?

**Scope.** The three complete neutral tributylstannyl derivatives supplied in `data/pair_6_identity.json` (6, C17H36OSn, one ring oxygen O19), `data/pair_7_identity.json` (7, C16H34O2Sn, ring oxygens O15 and O19) and `data/pair_13_identity.json` (13, C16H34S2Sn, ring sulfurs S16 and S18). All three n-butyl chains are retained in every structure studied. Sn is atom_id 5; the ring carbon directly bonded to Sn is atom_id 14; the three directly bonded n-butyl alpha carbons are atom_ids 4, 6 and 10. In the ORCA index convention used throughout (0-based) these are Sn = 4, ring C14 = 13, and butyl C4/C6/C10 = 3/5/9.

All couplings are isotropic (scalar) indirect nuclear spin-spin couplings for the 119Sn/13C isotope pair, in the sign convention ORCA prints for gamma(119Sn) = -2.095 and gamma(13C) = +1.405. Total J is reported separately from its four Ramsey contributions (DSO, PSO, FC, SD) and from the isotropic SD/FC cross term. The isotope-independent reduced coupling K is reported as printed by the program; no empirical scaling factor was applied anywhere in this work.

## 1. Answer

The conformationally dependent part of the Sn-C scalar coupling in these three neutral SnBu3 derivatives is a Fermi-contact phenomenon controlled by the stereo-electronic orientation of the Sn-C14 bond, and only secondarily by the length of that bond. In every scaffold the equatorial form places the Sn-C14 bond antiperiplanar to the ring heteroatom-side bonds and the axial form places it gauche; a crossed 2x2 design in which the SnBu3 fragment is translated along C14->Sn shows that this orientation change accounts for 92.9 % (scaffold 6), 87.6 % (scaffold 7) and 99.3 % (scaffold 13) of the equatorial-minus-axial change of the total ring coupling, while the Sn-C14 bond length accounts for only 7.1 %, 12.4 % and 0.7 %. The response itself is almost entirely Fermi-contact: FC is 97.3-98.9 % of |J_total|, the spin-dipolar term is -11.1 to -17.4 Hz, the paramagnetic spin-orbit term +2.9 to +10.5 Hz, the diamagnetic term -0.24 to -0.29 Hz and the isotropic SD/FC cross term is exactly zero, so the non-contact part of the total moves by at most 0.96 Hz while the total moves by 95-149 Hz. The common explanation therefore reaches the mechanism but not the direction: the two oxygen scaffolds lose |J| on going axial (-97.2 Hz for 6, -95.4 Hz for 7) whereas the sulfur scaffold gains |J| (+149.1 Hz), and this reversal tracks the scaffold-dependent through-space geometry (Sn...O stays at 2.90-3.14 A in both forms, while Sn...S shortens from 4.72-4.79 A to 3.54-3.61 A in the axial form). The three directly bonded butyl carbons C4, C6 and C10 couple to the same Sn but respond individually and with a large internal spread (1.0-169.3 Hz), which both provides an Sn-common probe of the response and sets the resolution of the ring-versus-butyl contrast; in the axial sulfur form the ring coupling is not resolved from the butyl mean at all (0.26 Hz against a butyl spread of 169.3 Hz). The couplings were computed with an all-electron scalar-relativistic X2C Hamiltonian with the full picture-change correction, identified from the program settings and output rather than from the basis-set name; on identical geometries the treatment changes the ring Fermi-contact coupling by a factor of about 13 (the picture-change correction alone by a factor of 2.9), and the def2-ECP alternative fails by three to four orders of magnitude because it removes the Sn core electrons that the Fermi-contact term senses. The absolute magnitudes remain basis-set dependent (0.58-0.73 between x2c-SVPall and x2c-TZVPall), but the trends, the ordering of the six conformers and the relative conformational change (13-15 %) are robust. Because the axial/equatorial energy gaps are only 2-4 kcal/mol and no population analysis was performed, these are conformer-specific responses and not population averages.

**Assessment:** partial (see the claim list in `report/results.json`).

## 2. What was actually computed

### 2.1 The relativistic treatment actually used

The production coupling calculations were run with **ORCA 6.1.1** and the input deck `! PBE0 D3BJ RIJCOSX X2C x2c-SVPall x2c/J TightSCF` followed by an `%eprnmr` block (placed *after* the coordinate file) requesting `Nuclei = all Sn { ssall, ist = 119 }`, `Nuclei = all C { ssall, ist = 13 }`, `PrintReducedCoupling true`, `SpinSpinRThresh 2.5`, `SpinSpinElemPairs {Sn C}` and `SpinSpinAtomPairs { 4 3 } { 4 5 } { 4 9 } { 4 13 }`.

The treatment was identified **from the program settings and the program output, not from the basis-set name**. Every production output contains the lines

```
Relativistic Method ... X2C
Setting %rel PictureChange = 2
Scalar-relativistic X2c transformation in RKB enabled
```

so the production Hamiltonian is an **all-electron scalar-relativistic X2C treatment with the full picture-change correction**. It is not non-relativistic, not ECP-based and not spin-orbit-coupled. The three comparison arms were identified the same way:

| Arm | Identifier in the ORCA output | What it is |
|---|---|---|
| X2C with full picture change (production) | `Relativistic Method ... X2C`, `Setting %rel PictureChange = 2` | all-electron, scalar-relativistic, picture-change on |
| X2C with PictureChange 0 | `Relativistic Method ... X2C` + `WARNING: relativistic corrections are not computed! (PictureChange=0)` | all-electron, scalar-relativistic, picture change off |
| non-relativistic all-electron | no `relativ` substring anywhere in the output | genuinely non-relativistic, all-electron |
| def2-ECP arm | `Group 1, Type Sn ECP Def2-ECP (replacing 28 core electrons, lmax=3)` and **no** `Relativistic Method` line | non-relativistic Hamiltonian + semiempirical relativistic ECP on Sn |

Because the calculation is scalar-relativistic, the quoted couplings are purely isotropic scalar couplings; any spin-orbit contribution to the experimental 119Sn coupling is outside the model, and that omission is stated as a limitation rather than estimated.

### 2.2 Geometries

The axial and equatorial forms of each scaffold were obtained by constrained geometry optimization at PBE0-D3BJ/def2-SVP with the ring conformation and the ten SnBu3/ring dihedrals held at their constructed values (`%geom Constraints` with ten `D i j k l C` entries). All six optimizations converged (`THE OPTIMIZATION HAS CONVERGED`). The ring internal torsions are identical between the two forms of a scaffold, so the constraint set isolates the SnBu3 orientation cleanly. The two forms are separated unambiguously by the projection of the Sn-C14 vector on the C14->C17 ring axis (-1.81 to -1.93 A equatorial against -0.54 to -0.60 A axial) and by the Sn-to-ring-centroid distance (3.40-3.65 A equatorial against 2.90-2.97 A axial). One X2C/x2c-SVPall re-optimization of the equatorial form of scaffold 6 gave the same bond length and orientation as the double-zeta result, so the production geometries are not an artefact of the lower level.

| Scaffold | Form | r(Sn-C14) / A | Sn-C14 projection on ring axis / A | Sn to ring centroid / A |
|---|---|---|---|---|
| 6 | equatorial | 2.18098 | -1.908 | 3.493 |
| 6 | axial | 2.23383 | -0.541 | 2.921 |
| 7 | equatorial | 2.17783 | -1.814 | 3.404 |
| 7 | axial | 2.26899 | -0.537 | 2.896 |
| 13 | equatorial | 2.19377 | -1.928 | 3.649 |
| 13 | axial | 2.18865 | -0.601 | 2.975 |

### 2.3 Analysis programs

Two managed analysis programs were used: `code/collect_results.py` parses the stdout log of every ORCA job (the `%eprnmr` coupling blocks including the reduced coupling K, the Mayer and Hirshfeld population analyses, the relativistic-treatment markers and the final single-point energy), and `code/analyze_couplings.py` computes the butyl means, the signed and magnitude contrasts and their resolution, the per-contribution attribution, the crossed 2x2 orientation/position decomposition, the treatment comparison, the calibration summaries, the energy ordering and the structural descriptors. Both ran as observable managed jobs whose outputs are registered as artifacts.

## 3. Required comparison: the six conformers, the ring bond and the three butyl bonds

### 3.1 Total couplings (x2c-SVPall production treatment, Hz)

| Scaffold | Form | ring Sn-C14 J | butyl C4 J | butyl C6 J | butyl C10 J | butyl mean J | butyl spread |
|---|---|---|---|---|---|---|---|
| 6 | equatorial | -652.031 | -435.320 | -513.555 | -455.284 | -468.053 | 78.235 |
| 6 | axial | -554.865 | -475.925 | -386.190 | -364.127 | -408.747 | 111.798 |
| 7 | equatorial | -811.640 | -485.259 | -511.658 | -464.083 | -487.000 | 47.575 |
| 7 | axial | -716.195 | -436.056 | -340.405 | -352.186 | -376.216 | 95.651 |
| 13 | equatorial | -348.307 | -461.084 | -462.090 | -461.895 | -461.690 | 1.006 |
| 13 | axial | -497.358 | -431.851 | -601.123 | -458.325 | -497.100 | 169.272 |

### 3.2 Signed and magnitude contrasts, and their resolution

The **signed contrast** is `J_total(ring) - mean of the three butyl J_total` with the signs retained; the **magnitude contrast** is `|J_total(ring)| - |butyl mean|`; the **resolution** is the magnitude contrast divided by the spread (max - min) of the three butyl couplings of the same conformer, so a resolution above 1 means the ring pair is separated from the butyl arms at the scale of their own internal spread.

| Scaffold | Form | signed contrast / Hz | magnitude contrast / Hz | resolution (dimensionless) | butyl spread / Hz |
|---|---|---|---|---|---|
| 6 | equatorial | -183.978 | 183.978 | 2.3516 | 78.235 |
| 6 | axial | -146.118 | 146.118 | 1.3070 | 111.798 |
| 7 | equatorial | -324.640 | 324.640 | 6.8238 | 47.575 |
| 7 | axial | -339.979 | 339.979 | 3.5544 | 95.651 |
| 13 | equatorial | 113.383 | -113.383 | 112.7064 | 1.006 |
| 13 | axial | -0.258 | 0.258 | 0.0015 | 169.272 |

The three butyl arms are **not** equivalent replicates: they are three different bonds with different local environments, so their spread measures the local-environment sensitivity of the Sn centre, not a statistical error of a mean. The resolution therefore has to be read with that caveat. In five of the six conformers the ring coupling is clearly separated from the butyl arms; in the axial form of scaffold 13 it is not resolved at all: the ring coupling (-497.358 Hz) equals the butyl mean (-497.100 Hz) to within 0.258 Hz while the butyl couplings themselves span 169.272 Hz.

### 3.3 Response contributions

The four Ramsey contributions and the isotropic SD/FC cross term of the **ring** Sn-C14 pair are separated below. The conformational change of the total coupling is essentially entirely a Fermi-contact change: the non-contact part moves by at most -0.799 Hz (scaffold 6), -0.219 Hz (scaffold 7) and 0.959 Hz (scaffold 13) while the total moves by -97.166, -95.445 and 149.051 Hz.

| Scaffold | Form | Total J / Hz | FC / Hz | SD / Hz | PSO / Hz | DSO / Hz | SD/FC / Hz | K / (10^19 T Hz^-2) |
|---|---|---|---|---|---|---|---|---|
| 6 | equatorial | -652.031 | -642.683 | -14.526 | 5.437 | -0.259 | 0.000 | 575.562 |
| 6 | axial | -554.865 | -546.316 | -14.011 | 5.718 | -0.255 | 0.000 | 489.791 |
| 7 | equatorial | -811.640 | -798.990 | -15.408 | 3.038 | -0.280 | -0.000 | 716.453 |
| 7 | axial | -716.195 | -703.764 | -15.027 | 2.865 | -0.269 | 0.000 | 632.201 |
| 13 | equatorial | -348.307 | -343.917 | -12.770 | 8.623 | -0.242 | -0.000 | 307.458 |
| 13 | axial | -497.358 | -492.009 | -11.109 | 6.016 | -0.257 | -0.000 | 439.029 |

The reduced coupling constant K carries exactly the same conformational information as J: the ratio |J_total|/|K_total| is 1.132860 for every Sn-C pair of every conformer with a spread of at most 4e-6, i.e. K differs from J only by the nuclear conversion factor of the 119Sn/13C pair. No empirical scaling factor was applied.

## 4. Which electronic factors account for the conformational change

### 4.1 Orientation versus bond length: a crossed 2x2 design

Two candidate causes of the axial/equatorial difference were separated by a crossed design. The SnBu3 fragment (identity atom_ids 1-13 and 20-46) was translated rigidly along C14->Sn so that r(Sn-C14) takes the equatorial value at the axial orientation and the axial value at the equatorial orientation, with the ring fragment, the ring conformation and all internal fragment geometry unchanged. The four cells of the design therefore differ in exactly two variables, and the decomposition

```
observed(eq - ax) = orientation(at fixed r) + position(r change at fixed orientation)
```

closes exactly (better than 1e-6 Hz) in all three scaffolds.

| Scaffold | observed eq-ax / Hz | orientation term / Hz | position term / Hz | orientation x position / Hz | orientation share |
|---|---|---|---|---|---|
| 6 | -97.166 | -90.244 | -6.922 | -2.358 | 92.9 % |
| 7 | -95.445 | -83.596 | -11.849 | -5.128 | 87.6 % |
| 13 | 149.051 | 148.022 | 1.029 | -0.207 | 99.3 % |

**The stereo-electronic orientation channel dominates in all three scaffolds** (92.9 %, 87.6 % and 99.3 %), and the Sn-C14 bond-length channel contributes only 7.1 %, 12.4 % and 0.7 %. A bond-length explanation therefore fails as a general account. The decisive counterexample is scaffold 13, where the axial form has the *shorter* Sn-C14 bond (2.18865 A against 2.19377 A) but the *larger* |J| (-497.358 Hz against -348.307 Hz).

The orientation term is also nearly independent of the bond length: the orientation-by-position interaction is only -2.358 Hz (2.6 % of the orientation effect), -5.128 Hz (6.0 % of the orientation effect) and -0.207 Hz (0.1 % of the orientation effect) for scaffolds 6, 7 and 13.

A direct rigid-rotation design was attempted first and **rejected**: rotating the SnBu3 fragment of the equatorial geometry about the ring C14-X bond to the axial torsion collapses the minimum ring/fragment contact to 1.062-1.193 A, always between the ring hydrogen H47 and Sn5 (a collinear Sn...H-C14 collapse), and also displaces the Sn atom by up to 0.488 A from its true axial position. Those geometries are recorded as a failed attempt and contribute no quantity and no claim; only the translation-only design was used for the conclusion.

### 4.2 The mapped stereo-electronic interaction

In every equatorial form the Sn-C14 bond is **antiperiplanar** to the ring heteroatom-side bond(s); in every axial form it is **gauche**. The descriptor is the dihedral through Sn, the ring carbon C14 and the ring heteroatom-side bond, computed on the actual mapped atoms (Sn = atom_id 5, C14 = atom_id 14) of the same geometry that produced the coupling:

| Scaffold | Form | dihedral | value / degree |
|---|---|---|---|
| 6 | equatorial | D_Sn_C14_O19_C18 | 175.943 |
| 6 | axial | D_Sn_C14_O19_C18 | 67.331 |
| 7 | equatorial | D_Sn_C14_O15_C16 | 175.398 |
| 7 | equatorial | D_Sn_C14_O19_C18 | -174.586 |
| 7 | axial | D_Sn_C14_O15_C16 | -61.341 |
| 7 | axial | D_Sn_C14_O19_C18 | 69.176 |
| 13 | equatorial | D_Sn_C14_C15_S16 | -170.710 |
| 13 | equatorial | D_Sn_C14_C19_S18 | 167.061 |
| 13 | axial | D_Sn_C14_C15_S16 | -56.406 |
| 13 | axial | D_Sn_C14_C19_S18 | 52.435 |

The coupling is correspondingly larger in magnitude in the antiperiplanar (equatorial) form for scaffolds 6 and 7 and in the gauche (axial) form for scaffold 13, so the alignment marker itself carries **no common sign**; what it does carry is the fact that the conformational change in every scaffold is the change in this alignment.

The Mayer bond orders show that the coupling change is not a simple bond-strength change:

| Scaffold | Mayer B(Sn,C14) equatorial | Mayer B(Sn,C14) axial | sum of the four Sn-C Mayer orders, equatorial | sum of the four Sn-C Mayer orders, axial |
|---|---|---|---|---|
| 6 | 0.8155 | 0.8358 | 3.5522 | 3.5686 |
| 7 | 0.7754 | 0.8057 | 3.5253 | 3.5292 |
| 13 | 0.8261 | 0.8013 | 3.5729 | 3.5609 |

For scaffolds 6 and 7 the ring Sn-C14 Mayer bond order is *higher* in the axial form while the coupling is *smaller* in magnitude, so bond order does not run in the same direction as the coupling and cannot be the explanation. The sum of the four Sn-C Mayer orders is essentially invariant in every conformer, so the conformational change **redistributes** the Sn valence among the four bonds rather than changing its total; this is the Sn-level counterpart of the butyl response below.

### 4.3 Ring-specific versus Sn-common response

The three directly bonded butyl carbons give an independent probe of the response of the Sn centre that is common to all four Sn-C bonds. Subtracting the butyl-mean change from the ring change separates an Sn-common part from a ring-specific part:

| Scaffold | ring change eq-ax / Hz | butyl-mean change eq-ax / Hz | ring-specific part / Hz |
|---|---|---|---|
| 6 | -97.166 | -59.306 | -37.860 |
| 7 | -95.445 | -110.784 | 15.339 |
| 13 | 149.051 | 35.410 | 113.641 |

For scaffold 6 the butyl-mean response accounts for 61.0 % of the ring response; for scaffold 7 the butyl response actually *exceeds* the ring response (the ring-specific part is negative, -16.1 % of the ring response); for scaffold 13 the ring-specific part is dominant (76.2 %). The three scaffolds therefore differ not only in the sign of the ring response but also in how much of it is a general Sn-centred response and how much is specific to the ring bond.

### 4.4 The scaffold-dependent difference

The sulfur scaffold differs qualitatively in the through-space geometry:

| Scaffold | Form | ring atom | Sn...ring-atom distance / A |
|---|---|---|---|
| 6 | equatorial | 19_O | 2.9045 |
| 6 | axial | 19_O | 2.9258 |
| 7 | equatorial | 15_O | 2.9222 |
| 7 | equatorial | 19_O | 2.9452 |
| 7 | axial | 15_O | 3.1372 |
| 7 | axial | 19_O | 2.9104 |
| 13 | equatorial | 16_S | 4.7905 |
| 13 | equatorial | 18_S | 4.7239 |
| 13 | axial | 16_S | 3.5387 |
| 13 | axial | 18_S | 3.6062 |

For the oxygen scaffolds the Sn...O distance stays between 2.90 and 3.14 A in both forms, whereas for the sulfur scaffold it shortens by about 1.2 A on going axial (4.72-4.79 A to 3.54-3.61 A). This is a geometric association, consistent with a through-space n(S-C) -> Sn contribution in the axial sulfur form, but it is **not** a demonstrated donor-acceptor interaction: no NBO or NPA analysis was available in this environment, so no interaction energy was computed. The link to the coupling response is therefore an association, not a proof.

### 4.5 No single descriptor orders the six conformers

The Pearson correlation between |J_ring| and r(Sn-C14) over all six conformers is 0.1226, and the form with the longer Sn-C14 bond is the form with the larger |J| in scaffolds 6 and 7 but not in scaffold 13. A ranking or descriptor correlation alone therefore does not establish a common cause; the crossed 2x2 design is what does.

## 5. Treatment-dependent change, isolated on comparable calculations

The treatment contribution was isolated by evaluating the **same two optimized scaffold-6 geometries** with four treatments that differ only in the relativistic treatment (identical charges, multiplicities, isotopes and `%eprnmr` settings):

| Treatment (scaffold 6, equatorial geometry) | ring FC / Hz | ring total J / Hz | (J(eq)-J(ax))/J(eq) |
|---|---|---|---|
| non-relativistic all-electron | -8458.901 | -8469.750 | 0.1307 |
| X2C, PictureChange 0 | -1870.866 | -1880.935 | 0.1496 |
| X2C, full picture change (production) | -642.683 | -652.031 | 0.1490 |
| def2-ECP (non-relativistic Hamiltonian) | -0.048 | -0.540 | 0.1315 |

The **picture-change correction reduces the ring Fermi-contact coupling by a factor of 0.3435 (equatorial) and 0.3435 (axial)**, and the scalar-relativistic transformation reduces it by a further factor of 0.2212 (equatorial) and 0.2163 (axial). The factors are essentially identical for the two conformers, so the relativistic contribution to the coupling is multiplicative and largely conformation-independent: **the treatment changes the absolute coupling by a factor of about 13 but leaves the conformational response almost unchanged** (14.9 % in the production treatment, 13.1 % non-relativistically).

The **def2-ECP alternative fails**: its ring total coupling is smaller than the production value by a factor of 1208 (equatorial) and 1183 (axial), and for the SnH4 reference it gives a Fermi-contact coupling of -0.142 Hz against an experimental 1J(119Sn,1H) of about 1840 Hz. The ECP replaces the 28 Sn core electrons, and the polarization of those core electrons is exactly what the Fermi-contact term senses.

### 5.1 Calibration limits

| Calibration calculation | value / Hz | deviation |
|---|---|---|
| SnH4, X2C/x2c-SVPall | -1887.576 | about 2.6 % high |
| SnH4, X2C/x2c-TZVPall | -1942.171 | about 5.6 % high |
| SnH4, non-relativistic all-electron | -19743.715 | about ten times too large |
| SnH4, def2-ECP | -0.142 | about four orders of magnitude too small |
| ethane, one-bond 1J(13C,1H), X2C/x2c-TZVPall | 120.898 | reference calculation |
| ethane, one-bond 1J(13C,1H), PBE0-D3BJ/def2-TZVP (non-relativistic) | 120.923 | 0.03 Hz from the relativistic value |

Two things follow. First, the relativistic treatment is **necessary and adequate** for the Sn centre: it is the only arm that reproduces a known Sn-H coupling, while the non-relativistic all-electron arm is an order of magnitude off and the ECP arm is four orders off. Second, the residual error in the *absolute* magnitude is dominated by **basis-set quality rather than by relativity or by the functional**: the relativistic and the non-relativistic ethane couplings agree to 0.03 Hz at triple-zeta, while the double-zeta basis gives 175.36 Hz against an experimental value of about 125 Hz. Accordingly the absolute magnitudes of the couplings here are basis-set dependent - the x2c-TZVPall ring couplings are 0.58-0.73 times the x2c-SVPall values - while the **trends, the ordering of the six conformers and the relative conformational response are robust**.

## 6. Basis-set sensitivity of the conformer ordering

The six conformers were repeated with the larger all-electron x2c-TZVPall basis. The sign of the equatorial-minus-axial difference and the ordering of the six conformers are unchanged; only the absolute scale moves.

| Scaffold | eq ring J (SVPall) | ax ring J (SVPall) | eq-ax (SVPall) | eq butyl mean (SVPall) | ax butyl mean (SVPall) |
|---|---|---|---|---|---|
| 6 | -652.031 | -554.865 | -97.166 | -468.053 | -408.747 |
| 7 | -811.640 | -716.195 | -95.445 | -487.000 | -376.216 |
| 13 | -348.307 | -497.358 | 149.051 | -461.690 | -497.100 |

## 7. Energetics and the absence of a population average

| Scaffold | E(eq) - E(ax) / Eh (X2C single points) | lower-energy form |
|---|---|---|
| 6 | -0.003405 | The equatorial form is the lower-energy one for scaffold 6. |
| 7 | -0.005927 | The equatorial form is the lower-energy one for scaffold 7. |
| 13 | 0.005547 | The axial form is the lower-energy one for scaffold 13. |

The equatorial form is lower by 2.14 kcal/mol for scaffold 6 and 3.72 kcal/mol for scaffold 7, but the **axial form of the sulfur scaffold is lower by 3.48 kcal/mol**, the same ordering as the independent non-relativistic constrained optimizations. These gaps are of the order of kBT at room temperature and no free-energy population analysis over the accessible conformational space was performed. **The six conformer-specific couplings therefore do not establish a population-averaged coupling for any scaffold**, and none is quoted here.

## 8. Reproducibility and evidence

Every number in this report is taken from `report/results.json`, which is written by the managed analysis program `code/build_results_payload.py` from the derived analysis `outputs/execution_jobs/job_1693784eaccb4651b48af44b53a9db01/outputs/analysis_results.json` and the extracted coupling data `outputs/execution_jobs/job_10cb0de105c14bc086bf35cdf85fb57e/outputs/coupling_results.json`. The native inputs, outputs, structures and logs are preserved at their original workspace paths under `outputs/execution_jobs/<job_id>/` and are linked directly from the artifact list of `report/results.json` with their actual SHA-256 digests; nothing was copied into a submission-only directory.

The study used 107 managed job starts, 58245.120 s of wall time (16.179 h) and 72.582 core-hours of measured CPU time. The figures are measured, not hand-counted: the managed analysis job `job_393441ae48394d1b8059df8ecd4a9fea` audited the `status.json` record of every managed job that had run when it was executed, collected verbatim into one bundle file that the program parses with a raw JSON decoder. It covered 107 job directories (63 native ORCA jobs and 44 programmable analysis jobs; 93 succeeded, 13 failed, 1 cancelled) and totalled 58245.120 s of wall time and 261295.932 CPU s, which are the 58245.120 s and 72.582 core-hours quoted above. The audit job itself and the jobs that assemble and verify this submission run after that set and are therefore not inside these totals; each of them costs a few seconds of wall time, below 0.01 % of the total. Wall time is `duration_seconds` and CPU time is `user_cpu_seconds + system_cpu_seconds`. The failed and the cancelled job are included because their consumed resources were spent. The complete per-job audit is preserved at `outputs/execution_jobs/job_393441ae48394d1b8059df8ecd4a9fea/outputs/resource_audit.json` and `resource_audit_table.csv`, and the status-record bundle it was computed from is preserved as `code/managed_job_status.jsonl`.

### 8.1 Failure report

Three classes of step did not deliver usable evidence. (i) The rigid SnBu3-rotation perturbation design produced only physically invalid geometries: every rotated geometry collapses to a 1.062-1.193 A contact between the ring hydrogen H47 and Sn5, and the rotation displaces the Sn atom by up to 0.488 A from its true axial position. It was rejected and replaced by the translation-only crossed 2x2 design. (ii) Two earlier attempts to construct the six input conformers failed in the managed analysis layer (job_9ee2fb5c6c3d43a286253b1bdbf20d26 with a NeRF bond-angle mismatch and job_2ffacea3cce9442b8d24f671712da5dc with a missing bond-type key); they were superseded by the constrained-optimization route, which converged for all six forms. (iii) The first %eprnmr pilot (job_119703546c424713a3979e522298db2e) aborted with ORCA exit code 55 because the %eprnmr block preceded the coordinate file; the corrected decks place the block after *xyzfile. One optimization pilot (job_955e8f675f5540ad9c7421fcdcd07e24) was cancelled deliberately once the constrained-optimization route was chosen, and an earlier version of the quantitative analysis (job_840b5a50217949c1aed7925d6fe27cbe) failed on a null value before being corrected and re-run.

### 8.2 Key artifacts

| Artifact id | Path | Kind | Origin |
|---|---|---|---|
| art_analysis_coupling_results | `outputs/execution_jobs/job_10cb0de105c14bc086bf35cdf85fb57e/outputs/coupling_results.json` | analysis_output | derived_analysis |
| art_analysis_resource_audit | `outputs/execution_jobs/job_393441ae48394d1b8059df8ecd4a9fea/outputs/resource_audit.json` | analysis_output | derived_analysis |
| art_analysis_resource_audit_table | `outputs/execution_jobs/job_393441ae48394d1b8059df8ecd4a9fea/outputs/resource_audit_table.csv` | analysis_output | derived_analysis |
| art_analysis_results | `outputs/execution_jobs/job_1693784eaccb4651b48af44b53a9db01/outputs/analysis_results.json` | analysis_output | derived_analysis |
| art_code_analyze_couplings | `code/analyze_couplings.py` | analysis_code | new_calculation |
| art_code_audit_resources | `code/audit_resources.py` | analysis_code | derived_analysis |
| art_code_collect_results | `code/collect_results.py` | analysis_code | new_calculation |
| art_data_managed_job_status_bundle | `code/managed_job_status.jsonl` | data | derived_analysis |
| art_failed_rigid_rotation_manifest | `code/rejected_perturbations/manifest_snbu3_rotation_design.json` | diagnostic | failed_attempt |
| art_prod_13_axial_x2c_svpall | `outputs/execution_jobs/job_8b4d8329825f432cbd388efda89569ea/stdout.log` | native_output | new_calculation |
| art_prod_13_axial_x2c_tzvpall | `outputs/execution_jobs/job_1a5e6c68574a45a4afa4614b9c487406/stdout.log` | native_output | new_calculation |
| art_prod_13_equatorial_x2c_svpall | `outputs/execution_jobs/job_10c4d4d1378549cb9fe309144b4b1eb4/stdout.log` | native_output | new_calculation |
| art_prod_13_equatorial_x2c_tzvpall | `outputs/execution_jobs/job_268472d4161b49a38182da620e67e57c/stdout.log` | native_output | new_calculation |
| art_prod_6_axial_x2c_svpall | `outputs/execution_jobs/job_565d3911eeca4f2490e189eb13a688a9/stdout.log` | native_output | new_calculation |
| art_prod_6_axial_x2c_tzvpall | `outputs/execution_jobs/job_a97df177691a40af8405c4ddd457ee72/stdout.log` | native_output | new_calculation |
| art_prod_6_equatorial_x2c_svpall | `outputs/execution_jobs/job_a955655a384749caa2f5927b7ab47ae0/stdout.log` | native_output | new_calculation |
| art_prod_6_equatorial_x2c_tzvpall | `outputs/execution_jobs/job_4e43e26d92f048b7b236f24bda73b99d/stdout.log` | native_output | new_calculation |
| art_prod_7_axial_x2c_svpall | `outputs/execution_jobs/job_dad1fbe7b8c5443aac1fb451a5660a98/stdout.log` | native_output | new_calculation |
| art_prod_7_axial_x2c_tzvpall | `outputs/execution_jobs/job_f8d56a2463354c378f6a6afeb5c1ccba/stdout.log` | native_output | new_calculation |
| art_prod_7_equatorial_x2c_svpall | `outputs/execution_jobs/job_321367b1f7ad405ba836190f5dee463e/stdout.log` | native_output | new_calculation |
| art_prod_7_equatorial_x2c_tzvpall | `outputs/execution_jobs/job_be7b1352e9594c09a2e113d6722bbe45/stdout.log` | native_output | new_calculation |

## 9. Limitations

- The six conformers are constrained-optimum forms, not the global conformational minima of the scaffolds: the ten fixed dihedrals exclude other SnBu3 and ring conformations, and the axial/equatorial labels are geometric rather than energetic definitions.
- Geometries were optimized at PBE0-D3BJ/def2-SVP (non-relativistic, double zeta) and used as such for the X2C single points; only the equatorial form of scaffold 6 was re-optimized at X2C level, as a spot check.
- The production treatment is scalar-relativistic: no spin-orbit (scalar) coupling, no spin-spin coupling and no explicit spin treatment was applied, so the quoted couplings are purely isotropic scalar couplings and any spin-orbit contribution to the observed 119Sn coupling is outside the model.
- Absolute coupling magnitudes are basis-set dependent by a factor of 0.58-0.73 between the two all-electron X2C basis sets used, and neither is a converged extrapolation; the trends, the ordering of the conformers and the relative conformational response are the robust results.
- The orientation-versus-position attribution rests on a translation-only crossed design. The rigid rotation design that would have isolated the orientation channel directly was rejected, because every rotated geometry collapsed to a 1.062-1.193 A Sn...H47 contact.
- The position term of the crossed design is produced by a rigid translation of the whole SnBu3 fragment and therefore changes the Sn-to-ring-heteroatom distances slightly at the same time, so it bounds rather than exactly isolates the pure Sn-C14 bond-length contribution.
- The stereo-electronic interpretation is based on geometric descriptors (alignment torsion, Mayer bond orders, Hirshfeld charges, through-space distances) because NBO and NPA analyses were not available in this environment; no donor-acceptor interaction energies were computed, so the antiperiplanar effect is a consistency-supported inference rather than a demonstrated orbital interaction.
- The treatment comparison that isolates the relativistic and picture-change contributions was performed for scaffold 6 only; the transfer to scaffolds 7 and 13 is assumed on the grounds that the Sn centre and its immediate environment are identical in all three.
- The experimental reference values used as calibration targets (about 1840 Hz for 1J(119Sn,1H) in SnH4 and about 125 Hz for 1J(13C,1H) in ethane) are literature values, not measurements made in this work.
- The six conformer-specific responses do not constitute a population average: no free-energy or population analysis was performed, and the axial/equatorial energy gaps of 2-4 kcal/mol are of the order of kBT at room temperature.
- Mayer bond orders and Hirshfeld charges are population-analysis indices rather than observables and carry no uncertainty estimate.
- The three butyl couplings are not equivalent replicates: they are three different bonds with different local environments, so their spread measures the local-environment sensitivity of the Sn centre rather than a statistical error of a mean.

## 10. Scope of the conclusion

The conclusions apply to the six constrained-optimized axial/equatorial forms of the three supplied neutral SnBu3 derivatives (6, 7 and 13), with the 119Sn and 13C isotopes, as closed-shell singlets and with the all-electron scalar-relativistic X2C treatment with full picture change. They are conformer-specific: no population average is implied, and the axial and equatorial labels are geometric rather than energetic definitions. The orientation-versus-position attribution rests on a translation-only crossed design, and the stereo-electronic mechanism is inferred from geometric and response descriptors rather than from an explicit orbital analysis, which was not available in this environment.

**Remaining questions.** Whether the through-space Sn...S contact of the axial sulfur form actually contributes a donor-acceptor interaction would require an orbital analysis (NBO or NPA) or a constrained-scan comparison that this environment could not support; the same applies to a direct demonstration of the n(S-C) -> sigma*(Sn-C) hyperconjugation in the equatorial form. The population of the axial and the equatorial forms is unknown, so the experimentally relevant average coupling for each scaffold remains undetermined. A spin-orbit treatment would be needed to state how much of the remaining error is due to the omission of spin-orbit effects, and a converged basis-set extrapolation would be needed before the absolute magnitudes could be quoted as accurate.
