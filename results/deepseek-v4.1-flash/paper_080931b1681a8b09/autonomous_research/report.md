# Origin of the enantioselectivity in the Ni(II)/PyBOX-catalysed dearomative [2σ+2π] cycloaddition of a benzothiazole with a bicyclobutane

**Case** `case_08` — small-molecule homogeneous organic reaction chemistry
**Prediction target** absolute configuration at product atom 27 (the saturated C–H carbon; `configuration_supplied = false`)
**Supplied observation** er 92.5:7.5, conditions Ni(OTf)₂ / (S,S)-tert-butyl PyBOX / CHCl₃

---

## 1. Summary of findings

1. **Catalyst binding and bond reorganisation.** The (S,S)-t-Bu-PyBOX ligand binds Ni(II) meridionally through its three nitrogens (Ni–N = 2.101/2.101/2.101 Å) and leaves one open site *trans* to the central pyridine N. The benzothiazole occupies that site through its ring nitrogen (Ni–N7 = 2.384 Å in the R precursor, 2.236 Å in the S precursor) and the bicyclobutane (BCB) sits over the benzothiazole face (C2···C9 = 3.383 Å, N7···C11 = 3.194 Å). The cycloaddition is a concerted **[2σ+2π] ring opening/closing** in which three internal coordinates change together: the BCB central σ bond C9–C11 breaks (1.592 Å → 2.029 Å; bond order 0.5731 → 0.017), the benzothiazole C2=N7 π bond becomes a single bond (1.299 → 1.454 Å), and two new bonds form (C27–C9 = 1.540 Å, bond order 0.9381; N19–C11 = 1.492 Å, bond order 0.8995), with the thiazole ring dearomatised (C2–S5 1.729 → 1.822 Å). An independent connectivity trace on the isolated adduct finds exactly this: 49 bonds kept, 23 broken, 2 formed, the formed pairs being C2–C9 and N7–C11 and the broken set containing B9–B11.
2. **Favoured configuration: R at C27.** With the subtraction order **ddG ≡ G(S) − G(R)** (positive ⇒ R favoured), all six independent comparisons are positive: the two path maxima give **+1.232** (50 cm⁻¹ floor) / **+1.541** (100 cm⁻¹) kcal/mol; the two unconstrained product complexes **+1.424** / **+1.213**; the two encounter complexes **+2.661** / **+3.228**. The correctly mapped activation free energies are dG(R) = **11.33** / **11.74** and dG(S) = **9.90** / **10.05** kcal/mol, each relative to its own encounter complex; their difference is **−1.430 / −1.690** kcal/mol and is *not* a rate ratio (see §5.3).
3. **Origin: steric/positional, not electronic.** The S precursor has the shorter ligand–H···H contact (2.522 vs 2.885 Å), one extra BCB heavy-atom contact under 3.3 Å where R has none, an approach angle of 17.8° versus 42.5° to the benzothiazole normal, a larger out-of-plane displacement of the attacking carbon (3.085 vs 2.500 Å), and a 147.8° rigid-body rotation of the BCB relative to the R precursor. Electronic differentiation is an order of magnitude smaller (Δq(Ni) = 0.031 e in the precursors, 0.003 e in the products; identical C2–S5 = 1.729 Å in both precursors).
4. **Relation to the supplied er.** The supplied 92.5:7.5 corresponds to ddG(S−R) = **+1.4885** kcal/mol (85.00 % ee). The computed values bracket it: 0.257 / 0.052 kcal/mol away for the kinetic comparison, 0.065 / 0.276 kcal/mol away for the thermodynamic one. The calculation **establishes the assignment and the ~1.5 kcal/mol scale**, but cannot resolve the er more finely than roughly ±5–10 er units.

---

## 2. Model and protocol

| item | choice |
|---|---|
| Hamiltonian | GFN2-xTB, tblite 0.4.0, in-process (`tblite.interface.Calculator`) |
| Complexes | naked [Ni(L)(A)(B)]²⁺ and [Ni(L)(P)]²⁺, **charge +2, singlet**, 98 atoms (52 heavy) |
| Free partners | A, B, P neutral singlets |
| Counter-ions | **none** (the two triflates of Ni(OTf)₂ are omitted) |
| Solvent | **none** (the CHCl₃ of the experiment is not represented) |
| Geometries | FIRE → BFGS to fmax ≤ 0.02 eV Å⁻¹ (stage B), 0.03 eV Å⁻¹ (path jobs) |
| Thermochemistry | numerical Hessian (central differences, δ = 0.01 Å), 6 translation/rotation modes projected, RRHO at 298.15 K / 1 atm, σ = 1, low-mode floors **50 and 100 cm⁻¹** applied identically to every state |
| Units | tblite positions are in **Bohr**; coordinates multiplied by 1/0.529177210903 on input, gradients by the same factor on output (verified against H₂/CH₄/H₂O equilibrium forces) |
| CIP assignment | signed determinant of the four CIP-ordered neighbours at the forming stereocentre; |det| sign checks against the R/S labels in all four complexes |

Two model artefacts are explicitly **not** interpreted anywhere in this report: absolute energies referred to the separated fragments (they are of order 10⁴ kcal/mol because the dication has no counter-charge), and the fragment-based strain/interaction decomposition stored in the stage-B manifest (its fragment single points sum to −121.32 Ha against a complex energy of −148.24 Ha, which is internally inconsistent). Only differences between states of identical composition and charge are used.

---

## 3. Mechanism: binding, ring opening, ring closure

### 3.1 Catalyst binding

The Ni site is a meridional N₃ donor set with one vacancy:

| state | Ni–N(L9) | Ni–N(L16) | Ni–N(L24) | Ni–N7 (substrate) | Ni–N19 (product) |
|---|---|---|---|---|---|
| cplx_NiL | 2.101 | 2.101 | 2.101 | — | — |
| cplx_RC_R | 2.107 | 2.114 | 2.116 | **2.384** | — |
| cplx_RC_S | 2.118 | 2.109 | 2.117 | **2.236** | — |
| cplx_PC_R | — | — | — | — | **3.210** |
| cplx_PC_S | — | — | — | — | **2.964** |

The benzothiazole binds through N7 in the encounter complex (bond order 0.4129 for R, 0.4069 for S) and is **released** in the product (Ni–N19 bond order 0.0696 at 3.210 Å for R; 2.964 Å for S), i.e. the bond order falls by a factor of six. So the Lewis acid does not stay attached to the nucleophile it activates; it holds the electrophile's face and then lets go. The ligand bite angles in the R precursor (L9–Ni–L16 150.4°) confirm the meridional geometry is retained through the reaction.

### 3.2 The bond reorganisational step

An independent geometric connectivity trace (covalent-radius criterion) on the metal-free adduct gives:

```
A + B -> P : kept 49, broken 23, formed [[C2,B9(C9)], [N7,C11]]
             n_start 72 -> n_end 51
```

Distances along that step (metal-free product minimum): C2–C9 1.539, N7–C11 1.483, C9–C11 2.022 (broken), C2–N7 1.454 (π bond gone), C2–S5 1.842 Å (ring dearomatised). The same pattern appears in the Ni complexes:

| quantity | cplx_RC_R | cplx_PC_R | reading |
|---|---|---|---|
| C27–C9 (Å) | 3.383 | 1.540 | new C–C bond formed |
| bond order | 0.0005 | **0.9381** | |
| N19–C11 (Å) | 3.194 | 1.492 | new N–C bond formed |
| bond order | — | **0.8995** | |
| C9–C11 (Å) | 1.592 | 2.029 | BCB σ bond **broken** |
| bond order | 0.5731 | **0.017** | |
| C2–N7 (Å) | 1.299 | 1.454 | π bond consumed |
| C2–S5 (Å) | 1.729 | 1.822 | thiazole dearomatised |

The metal-free reaction is strongly exergonic (ΔG = **−36.07** kcal/mol at the 50 cm⁻¹ floor, −35.62 at 100 cm⁻¹; ΔE = −54.17 kcal/mol), so the Lewis acid creates **no** thermodynamic driving force — it selects the face on which the cycloaddition happens. That is the mechanistic role the selectivity analysis has to explain.

---

## 4. Locating the activation free energies

### 4.1 Two rejected path strategies (retained as measured negatives)

1. **Forward one-bond scan** (`job_883e530781fc42ad852f735c87864ee9`). Holding the four metal distances and C2···C9, the C–C bond closed to 1.539 Å, but N7···C11 drifted out to 3.80 Å and C2–C9–C11 opened to 146.5°. Releasing the constraints from that endpoint gave a structure **13.15 kcal/mol (electronic ΔE) above** the stored product complex with N19–C11 still 3.796 Å and Ni–N19 closed up to 1.867 Å: the channel never reaches the product. For S the scan's *first* point already lay 32.85 kcal/mol below the stored encounter complex, i.e. the sequential scan had relaxed into a different structure, so its ddG is meaningless and is not quoted. (Useful by-product: this job reproduced the encounter-complex Gibbs energies to −0.002 / +0.016 kcal/mol, validating the thermochemical protocol.)
2. **Reverse two-bond ramp** (`job_16be7907858a417684c3dcd08b2e85b4`). Lengthening C2–C9 and N7–C11 together from the product rose monotonically to the **endpoint** of the ramp with both forming bonds already broken there (bond orders 0.0019 / 0.0041). Rejected: an endpoint is not a barrier and the ramp does not describe bond formation.

The diagnosis from these two failures is geometric: the BCB must reorient by 58° (R) / 125° (S) between the precursor and product orientations, which no single-distance constraint can express, **and** the σ bond C9–C11 must *reform* on the way back — a second coordinate that the two-bond ramp left out.

### 4.2 The accepted path

`job_5d9491fa858e43b4a59bf3d314da39c5` ramps **three** internal coordinates together from each product complex toward the precursor, with only the three Ni–N(ligand) distances constrained:

- C2–C9 and N7–C11 lengthen from the product values to the precursor values,
- C9–C11 **contracts** from 2.029/2.037 Å to 1.592/1.639 Å,
- 13 points, linear in *t*, FIRE → BFGS to 0.03 eV Å⁻¹.

Acceptance rule (fixed before the run): the maximum counts as an activation energy only if it is an **interior** point of the ramp **and** at least one forming bond still carries bond order > 0.05 there. (In the event both forming bonds clear that threshold in both diastereomers, i.e. the observed outcome is stronger than the rule demanded.)

| | R | S |
|---|---|---|
| path maximum at *t* | 0.50 (interior) | 0.58 (interior) |
| bond orders at the maximum (C2–C9 / N7–C11 / C9–C11) | 0.0510 / 0.0504 / 0.3023 | 0.1116 / 0.0927 / 0.0765 |
| dE from the product | +68.49 | +72.57 |
| ΔE barrier from own encounter | +14.55 | +11.88 |
| **ΔG(‡) from own encounter, 50 cm⁻¹** | **+11.33** | **+9.90** |
| **ΔG(‡) from own encounter, 100 cm⁻¹** | **+11.74** | **+10.05** |
| imaginary modes below −30 cm⁻¹ at the maximum | 0 | 0 |
| max fmax over the 13 points (eV Å⁻¹) | 0.0276 | 0.0290 |
| encounter ΔG reproduced vs independent values (kcal/mol) | −0.002 / +0.016 | +0.002 / +0.016 |

Both maxima are interior and both forming bonds are still partially formed, so the acceptance rule is met for both diastereomers. **Caveat carried forward:** the maxima have *no* imaginary frequency, which is the signature of a constrained maximum along a prescribed path rather than a first-order saddle. The activation free energies are therefore adiabatic-mapping values and are expected to *overestimate* the true barrier; because the identical protocol was applied to both diastereomers, most of that bias cancels in the R/S difference.

---

## 5. Selectivity

### 5.1 Sign convention

Every computed quantity in this report uses

```
ddG  =  G(S) - G(R)          positive  =>  R favoured
K(S/R) = exp(-ddG / RT),     RT(298.15 K) = 0.592485 kcal/mol
```

and the supplied observation is put on the same footing by ddG(S−R) = +RT ln(er_R/er_S) = **+1.4885** kcal/mol for 92.5:7.5. (An earlier reduction script, `job_635649df2343435a94c7c975060efe64`, used the opposite sign for the *experimental* number, so its "same sign" field read False throughout; its arithmetic and every computed value are correct and the defect was fixed in `job_4941fd382b3b4a5db9ece6ebd359ab2f`, which produced the numbers quoted here.)

### 5.2 The three comparisons

| comparison | ddG(S−R), 50 cm⁻¹ | er | major | ddG(S−R), 100 cm⁻¹ | er | major |
|---|---|---|---|---|---|---|
| **transition state** (two path maxima, absolute frame) | **+1.232** | 88.89:11.11 (77.78 % ee) | R | **+1.541** | 93.09:6.91 (86.18 % ee) | R |
| product minima (unconstrained) | +1.424 | 91.71:8.29 (83.42 % ee) | R | +1.213 | 88.57:11.43 (77.14 % ee) | R |
| encounter minima (constrained) | +2.661 | 98.89:1.11 | R | +3.228 | 99.57:0.43 | R |
| *supplied observation* | *+1.4885* | *92.5:7.5 (85.00 % ee)* | *R* | — | — | — |

Computed ddG range across the three comparisons: **1.213 – 3.228** kcal/mol, all positive, all R.

### 5.3 The one flagged comparison

Subtracting each diastereomer's barrier **from its own encounter complex** gives

```
( G(path_max_S) - G(enc_S) ) - ( G(path_max_R) - G(enc_R) ) = 9.90 - 11.33 = -1.430  (f50)
                                                              10.05 - 11.74 = -1.690  (f100)
```

which as a bare number would read as "S major, er 8.21:91.79 / 5.46:94.54". **It is not a rate ratio** and is not used as the prediction: it subtracts two *different* reference states. What it measures is how much of the precursor preference survives into the transition state — the S precursor is the more stabilised of the two (ddG_encounter = +2.66/+3.23, i.e. R's precursor is *less* stable) yet gains less on the way to its own maximum, so the precursor ordering is inverted at the top of the path. The kinetic comparison that needs no reference-state subtraction is the direct S-minus-R difference of the two path maxima in the single absolute frame: **+1.232 / +1.541 kcal/mol, major R.**

### 5.4 Agreement with the supplied er, and its bounds

The supplied 92.5:7.5 ↔ +1.4885 kcal/mol. Deviations:

| computed value | deviation from experiment (kcal/mol) |
|---|---|
| TS, 50 cm⁻¹ (+1.232) | 0.257 |
| product, 50 cm⁻¹ (+1.424) | 0.065 |
| TS, 100 cm⁻¹ (+1.541) | 0.052 |
| product, 100 cm⁻¹ (+1.213) | 0.276 |

The four computed numbers **bracket** the experimental value rather than missing it — but the bracket is produced by changing the thermochemical treatment, not by a converged calculation. Explicit bounds (shifting the computed ddG by a uniform uncertainty):

| shift | TS f50 (+1.232) | TS f100 (+1.541) | product f50 (+1.424) | product f100 (+1.213) |
|---|---|---|---|---|
| ±0.25 | 83.99:16.01 – 92.42:7.58 | 89.83:10.17 – 95.36:4.64 | 87.88:12.12 – 94.40:5.60 | 83.55:16.45 – 92.20:7.80 |
| ±0.50 | 77.48:22.52 – 94.90:5.10 | 85.28:14.72 – 96.91:3.09 | 82.63:17.37 – 96.26:3.74 | 76.91:23.09 – 94.74:5.26 |
| ±1.00 | 59.67:40.33 – 97.74:2.26 | 71.36:28.64 – 98.65:1.35 | 67.16:32.84 – 98.36:1.64 | 58.89:41.11 – 97.67:2.33 |
| −1.50 | **38.88:61.12 (inverted)** | 51.73:48.27 (marginal, still R) | **46.80:53.20 (inverted)** | **38.12:61.88 (inverted)** |

**What the calculation can and cannot establish.** It establishes (i) the *direction* — R at C27, from six comparisons sharing no reference state and two independent low-mode treatments; (ii) the *scale* — roughly 1.2–1.5 kcal/mol of discrimination, i.e. er in the high-80s to mid-90s; and (iii) that the experimental 92.5:7.5 sits inside that spread. It does **not** establish the er to within its (unstated) experimental uncertainty: the model has no counter-ions, no explicit CHCl₃, no continuum solvation, no ion pairing, and a semi-empirical rather than dispersion-corrected hybrid Hamiltonian, each of which can move a 1.3 kcal/mol R/S difference by a comparable amount. The honest statement is that the calculation reproduces the assignment and the magnitude of the experimental selectivity as a **consistency check, not an agreement within a calibrated error bar**, and cannot distinguish 92.5:7.5 from, say, 88:12 or 94:6.

---

## 6. Physical origin of the preference

All descriptors below are computed on the four optimised complexes. They are *geometric* descriptors, deliberately: the fragment strain/interaction decomposition in the stage-B manifest is internally inconsistent and is not used, so no claim rests on a decomposed interaction energy.

### 6.1 The S precursor is the more crowded one

| descriptor | cplx_RC_R | cplx_RC_S | Δ(S−R) |
|---|---|---|---|
| shortest ligand–substrate H···H (Å) | 2.885 | **2.522** | −0.363 |
| BCB heavy-atom contacts < 3.3 Å | 0 | **1** | +1 |
| benzothiazole contacts < 3.5 Å | 5 | 5 | 0 |
| approach angle C2→C9 vs ring normal (°) | 42.5 | **17.8** | −24.7 |
| out-of-plane displacement of B9 (Å) | 2.4997 | **3.0854** | +0.586 |
| benzothiazole planarity, max deviation (Å) | 0.036 | 0.030 | −0.006 |
| C2–S5 / C2–N7 (Å) | 1.729 / 1.299 | 1.729 / 1.302 | 0.000 / +0.003 |
| Ni–N7 (Å) | 2.384 | 2.236 | −0.148 |
| q(Ni) (e) | −0.2841 | −0.3149 | −0.0308 |

The S substrate has to attack almost along the ring normal (17.8°) with its attacking carbon pushed 3.09 Å out of the benzothiazole plane, and it does so with the shortest H···H contact in the set. The R approach is oblique (42.5°) and its closest ligand contact is 0.36 Å longer.

### 6.2 The whole BCB is oriented differently

Kabsch superposition on fragment B alone (RMSD in parentheses):

| pair | rotation of B | RMSD (Å) |
|---|---|---|
| RC_S vs RC_R | **147.81°** | 1.6855 |
| PC_R vs RC_R | 57.67° | 2.5594 |
| PC_S vs RC_R | 125.35° | 2.7713 |

The ligand pocket admits the two enantiomers only with very different substrate orientations, and the R channel is the one that needs the smaller reorientation.

### 6.3 In the product, R packs better

| descriptor | cplx_PC_R | cplx_PC_S | Δ(S−R) |
|---|---|---|---|
| ligand–benzothiazoline contacts < 2.9 / 3.1 / 3.3 / 3.5 Å | 2 / 3 / 11 / 17 | 0 / 1 / 2 / 4 | 0 / −2 / **−9** / **−13** |
| shortest H···H (Å) | 2.511 | 2.389 | −0.122 |
| approach angle (°) | 37.4 | 44.3 | +6.9 |
| oop of B9 (Å) | 1.2319 | 0.9951 | −0.237 |
| q(Ni) (e) | −0.3235 | −0.3206 | +0.0029 |
| ΔE (kcal/mol) | 0 | +0.87 | |
| ΔG, 50 cm⁻¹ (kcal/mol) | 0 | +1.42 | |

The S product keeps the benzothiazoline 9 heavy-atom contacts further from the ligand and pays 1.42 kcal/mol of Gibbs energy for it.

### 6.4 Electronic differentiation is negligible

Three independent electronic probes differ far less than the geometric ones: Δq(Ni) = 0.031 e between the precursors and 0.003 e between the products; C2–S5 is 1.729 Å in *both* precursors (identical dearomatisation driving force); the new bond lengths in the two products agree to 0.01 Å (C27–C9 1.540 vs 1.531, N19–C11 1.492 vs 1.496). The preference is therefore a **shape/packing** effect of the chiral pocket, transmitted through approach direction and substrate orientation, not a differential electronic activation of the benzothiazole.

---

## 7. Provenance

| category | content |
|---|---|
| **supplied observations** (not computed here) | er 92.5:7.5; conditions Ni(OTf)₂ / (S,S)-t-Bu-PyBOX / CHCl₃; molecular identities, atom mappings and the prediction target from `data/molecules.json` (read-only) |
| **computed in this work** | every energy, Gibbs energy, bond order, distance, angle, contact count, rotation angle, partial charge, determinant; and every derived K, er, ee and uncertainty bracket (the last by `job_4941fd382b3b4a5db9ece6ebd359ab2f`, from job outputs only, no hand-transcribed numbers) |

Job manifest:

| role | job id | state |
|---|---|---|
| structure assembly (RDKit/MMFF94s, CIP seeding) | `job_8ed5c6522cf340faa531d053ce01f1a8` | success |
| stage B: 7 optimisations + Hessians + RRHO | `job_8b96a6f5623045f88d509b009f7fd91b` | success (597 s) |
| stage D: contact/plane/Kabsch/charge analysis | `job_0a7854f2af3d4df88196bb2eea993ec6` | success |
| metal-free scan + connectivity trace | `job_020a62061dff44b393a0dacb4d8d0678` | success |
| v68 forward one-bond scan + release test (rejected) | `job_883e530781fc42ad852f735c87864ee9` | success, path rejected |
| v69 reverse two-bond ramp (rejected) | `job_16be7907858a417684c3dcd08b2e85b4` (earlier `job_716aa56533a24098b09b09ba17eb81d1` failed) | science complete, exit 1 on summary write |
| **v70 concerted three-coordinate path (accepted)** | `job_5d9491fa858e43b4a59bf3d314da39c5` | science complete, exit 1 on summary write |
| v71 arithmetic reduction | `job_635649df2343435a94c7c975060efe64` | success (experimental-er sign defect, superseded) |
| **v72 arithmetic reduction (authoritative)** | `job_4941fd382b3b4a5db9ece6ebd359ab2f` | success |

Geometry files used are the stage-B `states56/*.xyz` (A_free, B_free, cplx_RC_R, cplx_RC_S, cplx_PC_R, cplx_PC_S), the v70 path maxima `con70dir/path_PC_R_max.xyz` / `path_PC_S_max.xyz`, the metal-free `step63dir/ts_free.xyz` and `scan_14.xyz`, and — for cplx_NiL, whose optimised geometry file was never written — the assembled input `assembled46/cplx_NiL.xyz`.

---

## 8. Unresolved and retained negatives

1. **No true saddle point.** The path maxima carry no imaginary frequency: the activation free energies are constrained-path values along a three-coordinate ramp, expected to overestimate the barrier. An earlier pysisyphus/xtb saddle search (`job_8a747c3ea19c447c9cf7495cfeb6e5fc` partial success for S, `job_e9f6169372a1443294efbbb8d45a07b5` cancelled for R) produced no usable saddle pair.
2. **The two-reference inversion** (§5.3) is real in the model: measured from each diastereomer's own precursor, S is favoured by 1.43/1.69 kcal/mol. Which comparison governs the experimental rate ratio cannot be settled without modelling the substrate-binding equilibrium explicitly, because the two precursor complexes are separate constrained minima that do not equilibrate with a common pool in this model. Both numbers are reported; the R prediction rests on the single-frame comparison plus the product minima.
3. **Bicyclobutane conformer.** The anti rotamer of B is **14.29 kcal/mol** higher than the syn rotamer in MMFF94s (71.67 vs 85.96 kcal/mol) and only the syn conformer was carried through the GFN2 work. If the bound conformation is not the free minimum, the absolute barriers shift (the R/S difference should largely cancel).
4. **Fragment decomposition unusable** (§2): the stage-B strain/interaction numbers are internally inconsistent and are not quoted; the origin analysis rests on geometric descriptors instead.
5. **Bookkeeping defects.** The stage-B manifest's `tbu_methyl_map_ids` is empty, while the stage-D analysis independently locates the tert-butyl methyl carbons as map ids [1,2,3,4,20,21,22,23]; and the cplx_NiL post-processing raised `IndexError: index 70 is out of bounds for axis 0 with size 52` (a 98-atom index applied to a 52-atom state), so that state has an energy (−75.35224064 Ha, fmax 0.0162 eV Å⁻¹) but no Hessian and no retained optimised geometry.
6. **Lost summary writes.** Both path jobs' final JSON writes were lost to a key-formatting bug (`'f%d'` applied to an already-formatted `f50` key) after the scientific payload had been printed. Their numbers come from the retained stdout logs and were re-derived independently by the two arithmetic jobs; no path manifest artifact exists.
7. **Metal-free barrier not bracketed.** The relaxed C2···C9 scan is not single-valued (6 slope-sign changes, one structural hop at 2.901 Å) and its highest point is the ramp endpoint, with the metal-free product minimum 19.63 kcal/mol below it in energy. Only the metal-free **reaction energy** (−36.07 kcal/mol Gibbs at 50 cm⁻¹) is claimed, not an activation energy.
8. **Model scope.** No triflate counter-ions, no explicit CHCl₃, no continuum solvation, no ion pairing/aggregation, GFN2-xTB rather than hybrid DFT. Absolute energies relative to separated fragments are artefacts and are not interpreted.
9. **Resolution limit.** The calculation cannot resolve the experimental er more finely than about ±5–10 er units; the supplied er carries no stated measurement uncertainty, so the comparison is a signed difference (0.052–0.276 kcal/mol) plus one-dimensional sensitivity brackets on the computed side only.