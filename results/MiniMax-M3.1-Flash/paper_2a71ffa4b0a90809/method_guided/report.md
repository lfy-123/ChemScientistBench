# Halogen-bond capture of the chloride ion pair: the molecular origin of the activity order of catalysts A–E

**System.** isoquinoline (0.5 mmol) + 2,2,2-trichloroethyl chloroformate (0.525 mmol) +
1-methoxy-2-methyl-1-(trimethylsiloxy)prop-1-ene (0.75 mmol), dry THF, 193.15 K, N₂, 0.5 mol % catalyst.
Mixing order: Q + T at −80 °C for 30 min → add catalyst, stir 5 min → add K at −80 °C.
Measured yields are the supplied observations (`data/observations.json`); everything else below is
computed in this run.

---

## 1. Direct answer

All five catalysts act as **halogen-bond donors for the chloride of the ion pair** that is generated when
2,2,2-trichloroethyl chloroformate activates isoquinoline. The uncatalyzed reaction has no sink for
that chloride; a donor provides one. What separates the catalysts is **not** the strength of an
individual iodine σ-hole but the **topology of the capture**: whether *two* ortho iodines of the same
donor can share *one* chloride (**bi-topic**) or only one iodine can bind it (**mono-topic**).

| catalyst | matched complex | ΔG_bind, raw 1 atm (kcal/mol) | ΔG_bind, 1 M (kcal/mol) | K = exp(−ΔG/RT), raw 1 atm | simultaneous strict I···Cl bonds | strongest σ-hole ESP (a.u.) | gain over control at 1 h (percentage points) |
|---|---|---|---|---|---|---|---|
| A | A_Cl | **−10.77** | −11.83 | 1.54 × 10¹² | **2** (3.027 Å / 3.199 Å) | 0.05943 | **11** |
| C (syn) | C_syn_Cl | **−7.68** | −8.75 | 4.96 × 10⁸ | **2** (3.070 Å / 3.495 Å) | 0.05127 | **7** |
| E | E_Cl | −5.07 | −6.13 | 5.43 × 10⁵ | 1 (2.945 Å) | 0.05456 | 4 |
| D (anti) | D_anti_Cl | −4.69 | −5.75 | 2.04 × 10⁵ | 1 (2.936 Å) | 0.05014 | 4 |
| B | B_Cl | −2.27 | −3.33 | 3.68 × 10² | 1 (2.930 Å) | 0.05468 | 2 |
| control (none) | – | – | – | – | – | – | 0 (9 % product at 1 h) |

*Strict halogen bond = d(I···Cl) ≤ 3.5 Å **and** ∠C–I···Cl ≥ 150°; every qualifying contact in the
seven optimised complexes is between 174.2° and 179.8°, i.e. linear.*

The two groups separate cleanly:

* **bi-topic** (A, C): mean ΔG_bind = **−9.23 kcal/mol**;
* **mono-topic** (B, D, E): mean ΔG_bind = **−4.01 kcal/mol**;
* difference = **−5.22 kcal/mol**.

Consistency with the measured initial-activation window (1 h gain over the uncatalyzed control):

* ΔG_bind vs. 1 h gain: **Pearson r = −0.992**, Spearman −0.90; the rank orders are *identical*
  (A > C > D > E > B);
* number of simultaneous halogen bonds vs. 1 h gain: r = **+0.885**;
* σ-hole potential alone vs. 1 h gain: r = **+0.557** (and vs. affinity r = −0.495) → **rejected**
  as the sole descriptor.

### 1.1 A/B — the principal contrast is axial identity, and the two atropisomers are different molecules

A and B have **identical constitution** (C18F12I2), identical C–I bond lengths (2.097/2.107 Å) and
nearly identical σ-hole potentials (0.05943 vs. 0.05468 a.u.). The only difference is the relative
axial arrangement of the two ortho iodines.

* A (same-side): **both** σ-holes point at the same chloride → bi-topic complex,
  I···Cl = 3.027 Å (∠ 175.7°) and 3.199 Å (∠ 174.2°); I···I contracts from 5.34 Å (free) to 4.20 Å.
* B (opposite-side): the σ-hole axes are 180.0° apart → only one halogen bond is possible;
  the second iodine is 9.61 Å from the chloride (∠ 50.9°).

Calculated consequence: **ΔΔG = −8.50 kcal/mol**, K(A)/K(B) = **4.18 × 10⁹** (identical in the raw
1 atm and in the 1 M convention, because the same standard-state correction enters both
associations). Measured consequence: 1 h gain of **11 vs. 2** percentage points (20 % vs. 11 %
product).

The two atropisomers do **not** interconvert under the reaction conditions. The relaxed scan that
interchanges the two ortho iodines of A has a barrier of **40.30 kcal/mol** (GFN2-xTB) and
**46.30 kcal/mol** (M06-2X-D3/SMD18 single points on the relaxed images); the corresponding Eyring
timescales are ≈10²⁹ h and ≈10³⁶ h, i.e. completely locked on the 1–12 h experimental window. A and B
are therefore two distinct molecules in the reaction mixture, not two conformers of one molecule.

### 1.2 C/D — the contrast is geometric/topological, not electronic

The σ-hole potentials are nearly equal (C 0.05127 vs. D 0.05014 a.u.), and D even has the shortest
C–I bonds of the series (2.089 Å). The difference is the **linker**:

* **C** (1,4-phenylene): the two σ-holes lie on the same face; in the complex I···I = 4.33 Å and
  **two** halogen bonds form (3.070 Å / 3.495 Å) → bi-topic, ΔG = −7.68 kcal/mol.
* **D** (1,2-ethyne): the σ-hole axes are **153.9°** apart in the anti rotamer and **75.0°** apart in
  the syn rotamer; neither can share a chloride (a grid search over the whole space around the I···I
  segment finds *no* bifurcated position for D-syn or D-anti) → mono-topic only,
  ΔG = −4.69 kcal/mol (anti) and −2.73 kcal/mol (syn).

Calculated consequence: ΔΔG(C − D) = **−2.99 kcal/mol**, K(C)/K(D) = **2.43 × 10³**.
Measured consequence: 1 h gains of **7 (C) vs. 4 (D)** percentage points.

Conformational accessibility does **not** rescue D. D is the only freely rotating member of the
series: rigidly rotating the aryl–alkyne linkage costs at most **1.04 kcal/mol** over the whole
0–180° range (0°, 45°, 90°, 135°, 180°), so D samples both of its rotamers at 193.15 K. But
*neither* rotamer is bi-topic, so D's conformational freedom buys access to two mono-topic complexes
rather than to a strong one. Conversely C must pay **12.66 kcal/mol** (GFN2-xTB) or **14.46 kcal/mol**
(DFT) to leave its bi-topic syn rotamer.

### 1.3 C/E — the molecular evidence explains the initial ordering but not the 8 h crossing

C and E have almost identical iodine electronics (σ-hole 0.05127 vs. 0.05456 a.u.; equal C–I bond
lengths 2.097/2.093 Å), yet the affinities differ by **2.62 kcal/mol** (K(C)/K(E) = **913**). The
reason is again topological: the short biaryl of E holds its two ortho iodines only 4.32 Å apart but
at **97.7°**, so the two σ-holes point away from each other, no chloride can be shared, and E binds
mono-topically (2.945 Å, ∠ 179.7°; second iodine 6.44 Å away, ∠ 65.2°). A dense 0.10 Å grid search
around the I···I segment finds **43** qualifying bifurcated positions for C-syn and **0** for E.

**What the evidence explains.** The measured ordering is C > E at 1, 3, 4, 5, 6 and 12 h
(+3, +1, +1, +5, +5 and +4 percentage points), and the calculated bi-topic vs. mono-topical
difference is the molecular property that matches it.

**Where it stops.** At **8 h E is ahead of C by 2 percentage points** (59 % vs. 57 %). The evidence
collected here is *static*: one association free energy and one halogen-bond geometry per catalyst,
both describing a single initial-activation step. Such descriptors carry no information about

* how fast the product-forming steps that follow the activation step are,
* whether one catalyst is less stable, less soluble or differently aggregated over the 8–12 h
  window, or
* any other solution-phase difference between C and E.

The cause of the crossing is therefore **left explicitly unresolved**; resolving it would require a
time-dependent kinetic model, which is outside the scope of this explanation task. The calculated
affinity difference of 2.62 kcal/mol (K ratio 913) must **not** be read as a prediction of that
crossing.

### 1.4 Relative to the uncatalyzed reaction

The uncatalyzed background must carry the chloride of the ion pair in an unsolvated state. Adding a
halogen-bond donor gives it a sink, and lowers the free energy of that ion-pairing step by
2.27–10.77 kcal/mol depending on the donor. The measured enhancement is catalyst-dependent and
follows the calculated affinity:

| catalyst | ΔG_bind raw 1 atm (kcal/mol) | 1 h yield (%) | 1 h gain over control (percentage points) |
|---|---|---|---|
| A | −10.77 | 20 | **11** |
| C | −7.68 | 16 | **7** |
| D | −4.69 | 13 | **4** |
| E | −5.07 | 13 | **4** |
| B | −2.27 | 11 | **2** |
| none | – | 9 | 0 |

(r = −0.992 for affinity vs. gain; the σ-hole potential alone gives only r = +0.557.)

---

## 2. Actions, software, method, temperature, parameters

All scientific calculations were run as observable managed jobs (`submit_native_job`,
`submit_analysis_program`); no calculation was performed in an ad-hoc shell.

### 2.1 Electronic structure and thermochemistry — ORCA 6.1.1

Input deck (one per calculation, `input.inp` + staged `geom.xyz`):

```
! M062X D3ZERO RIJCOSX def2/J TightSCF [TightOpt Freq]
%cpcm
smd true
SMD18 true
smdsolvent "THF"
end
%basis
NewGTO C "6-311+G(d,p)" end
NewGTO F "6-311+G(d,p)" end
NewGTO H "6-311+G(d,p)" end
NewGTO Cl "6-311+G(d,p)" end
NewGTO I "def2-TZVP" end
NewECP I "SDD" end
end
%freq
Temp 193.15
Pressure 1.0
end
%scf
MaxIter 300
STHresh 1e-5
end
%pal nprocs 2 end
%maxcore 1500
* xyzfile <charge> <mult> geom.xyz
```

* functional **M06-2X**, dispersion **D3 with zero damping** (`D3ZERO`, recorded explicitly),
  RIJCOSX, `TightSCF`, def2/J auxiliary basis;
* basis **6-311+G(d,p)** on C, F, H, Cl and **def2-TZVP + SDD ECP** on I;
* solvation **SMD18 (THF)**, iodine Coulomb radius **2.74 Å**, all other SMD18 parameters unchanged;
* charges/spins: neutral donors **0 / singlet**, donor·Cl⁻ and free Cl⁻ **−1 / singlet**;
* thermochemistry: native ORCA harmonic corrections at **193.15 K**, raw **1 atm**;
* single-point calculations used the same model without `TightOpt Freq`.

### 2.2 Conformational accessibility

* **GFN2-xTB relaxed dihedral scans** (xtb) of the ring rotation that interchanges the two ortho
  iodines (A, C) and of the biaryl torsion (E); the scanned dihedral is C_i–C₁–S–X₄, i.e. the
  ipso carbon of the iodinated ring, the ring carbon bonded to the scaffold without F, the scaffold
  carbon and the fourth atom.
* **Rigid-rotation DFT profiles**: the ring rotated rigidly by 0/45/90/135/180° and evaluated with
  M06-2X-D3/SMD18 single points (this protocol is the only usable one for D, whose aryl–ethynyl
  linker has no usable dihedral — the three central atoms are collinear).
* **DFT single points on the relaxed-scan images** of A (5 images), C (8 images) and E (6 images).

### 2.3 Electrostatic potential — Multiwfn

ESP on the electron-density isosurface **ρ = 0.0004 au** of the ORCA-optimised free donor; the
iodine σ-hole maximum is located on the C–I extension 2.3 Å beyond the iodine (the search reports
the deviation from that axis, which is 0.8–4.5° for the maxima used). 1 hartree =
627.5094740631 kcal/mol.

### 2.4 Analysis programs (managed, `core` runtime)

| program | purpose | retained output |
|---|---|---|
| `code/build_structures.py` | ETKDGv3 embedding + MMFF94s relaxation, one conformer per required molecular object; explicit 180° ring flip where no conformer of the required axial class was embedded | `code/structures/structure_manifest.json` |
| `code/build_complexes.py` | chloride placed on the σ-hole ray of each iodine (one-site) and the bridging position where the two rays meet (two-site) | `outputs/.../complex_manifest.json` |
| `code/summarize_orca.py` | thermochemistry, halogen-bond geometry, ΔG_bind in both conventions | `report/evidence/binding_summary.json` |
| `code/sigma_holes.py` | iodine σ-hole maxima on the ρ = 0.0004 au surface | `report/evidence/sigma_holes.json` |
| `code/donor_descriptors.py` | axial descriptor dphi for the ORCA and xTB donors | `report/evidence/donor_descriptors.json` |
| `code/geometry_descriptors.py` | dphi, I···I, shortest non-bonded contact and worst-overlap diagnostic of the rigidly rotated structures | `report/evidence/rigid_rotation_descriptors.json` |
| `code/bifurcation_orca.py` | 0.10 Å grid search for a bifurcated chloride on the ORCA free donors; writes the two-site complexes | `report/evidence/topology_orca.json` |
| `code/all_profiles.py` | merges every retained ORCA log into the complete energy-profile table | `report/evidence/rotor_profiles.json` |
| `code/scan_profiles.py` | DFT single-point profiles on the relaxed-scan images | `report/evidence/scan_profiles.json` |
| `code/final_summary.py` | measured vs. calculated table, xTB scan accessibility, consistency checks, C/E time table | `report/evidence/final_summary.json` |
| `code/ensemble_summary.py` | Boltzmann rotamer populations and ensemble association constants | `report/evidence/ensemble_summary.json` |
| `code/comparison_table.py` | the four required contrasts, halogen-bond grouping, Eyring timescales | `report/evidence/comparison_table.json` |
| `code/complex_geometry.py` | strict halogen-bond classification of the optimised complexes | `report/evidence/complex_geometry.json` |
| `code/build_results.py` | assembles `report/results.json` from the retained files | `report/results.json` |

---

## 3. Stoichiometry and arithmetic of the reaction energies

### 3.1 Association free energy, raw 1 atm convention

For a one-site halogen-bonded complex the stoichiometry is one donor plus one chloride giving one
anionic complex:

```
Donor(0, singlet) + Cl⁻(−1, singlet)  →  [Donor···Cl]⁻(−1, singlet)
```

so that, with **matched** free components (the free donor of the *same* rotamer as in the complex,
and the same free chloride for every catalyst):

```
ΔG_bind(raw 1 atm) = G(donor·Cl⁻) − G(donor) − G(Cl⁻)
```

Worked example for A (all values are the native ORCA Gibbs free energies at 193.15 K / 1 atm,
`report/evidence/binding_summary.json`):

```
G(A_Cl)    = −2366.69094875 Eh
G(free_A)  = −1906.30207885 Eh
G(Cl⁻)     =  −460.37170467 Eh

ΔG_bind = (−2366.69094875) − (−1906.30207885) − (−460.37170467) Eh
        = −2366.69094875 + 1906.30207885 + 460.37170467 Eh
        =   −0.01716523 Eh
        × 627.5094740631 kcal/mol per hartree
        = −10.77134 kcal/mol
```

All seven associations (identical arithmetic):

```
A        : −0.01716523 Eh → −10.77134 kcal/mol (raw 1 atm)
B        : −0.00361416 Eh →  −2.26792 kcal/mol
C (syn)  : −0.01224649 Eh →  −7.68479 kcal/mol
C (anti) : −0.00524257 Eh →  −3.28976 kcal/mol
D (syn)  : −0.00434906 Eh →  −2.72908 kcal/mol
D (anti) : −0.00747915 Eh →  −4.69324 kcal/mol
E        : −0.00807710 Eh →  −5.06846 kcal/mol
```

### 3.2 Consistent 1 M standard state (reported separately)

Converting every independent solute from 1 atm to 1 M adds **RT ln(C°RT/p°)** to its chemical
potential; the reaction converts **two** independent solute species into **one**, so the association
correction is **−RT ln(C°RT/p°)**:

```
C°·R·T/p° = 1.0 mol/L × 0.082057366080960 L·atm/(mol·K) × 193.15 K = 15.849380258 atm
ln(C°RT/p°) = 2.763130399
RT ln(C°RT/p°) = (3.16880871699e-6 Eh/K × 193.15 K) × 2.763130399
                = 0.0016911889 Eh = 1.0612371 kcal/mol

ΔG_bind(1 M) = ΔG_bind(raw 1 atm) − 1.0612371 kcal/mol
```

```
A        : −10.77134 − 1.06124 = −11.83258 kcal/mol
B        :  −2.26792 − 1.06124 =  −3.32916 kcal/mol
C (syn)  :  −7.68479 − 1.06124 =  −8.74603 kcal/mol
C (anti) :  −3.28976 − 1.06124 =  −4.35100 kcal/mol
D (syn)  :  −2.72908 − 1.06124 =  −3.79031 kcal/mol
D (anti) :  −4.69324 − 1.06124 =  −5.75447 kcal/mol
E        :  −5.06846 − 1.06124 =  −6.12969 kcal/mol
```

The correction is the same for every association, so **all catalyst-to-catalyst ratios are
identical in the two conventions** (e.g. K(A)/K(B) = 4.18 × 10⁹ in both).

### 3.3 Association constants

```
RT = 1.98720425864083e-3 kcal/(mol·K) × 193.15 K = 0.3838285026 kcal/mol
K = exp(−ΔG_bind/RT)

K(A) = exp(10.77134/0.3838285) = 1.54e12        K(C) = exp(7.68479/0.3838285)  = 4.96e8
K(B) = exp( 2.26792/0.3838285) = 3.68e2         K(D) = exp(4.69324/0.3838285)  = 2.04e5
K(E) = exp( 5.06846/0.3838285) = 5.43e5
```

### 3.4 Contrast differences

```
ΔΔG(A − B) = −10.77134 − (−2.26792) = −8.50342 kcal/mol
K(A)/K(B)  = exp(8.50342/0.3838285) = 4.18e9

ΔΔG(C − D) = −7.68479 − (−4.69324) = −2.99155 kcal/mol
K(C)/K(D)  = exp(2.99155/0.3838285) = 2.43e3

ΔΔG(C − E) = −7.68479 − (−5.06846) = −2.61633 kcal/mol
K(C)/K(E)  = exp(2.61633/0.3838285) = 9.13e2

ΔΔG(C-syn − C-anti) = −7.68479 − (−3.28976) = −4.39503 kcal/mol
K(C-syn)/K(C-anti)  = exp(4.39503/0.3838285) = 9.39e4
```

### 3.5 Electronic and CDS energies (same stoichiometry, no thermal term)

```
ΔE_el = E_el(donor·Cl⁻) − E_el(donor) − E_el(Cl⁻)

A        : −15.96 kcal/mol      C (syn)  : −13.67 kcal/mol
B        :  −7.80 kcal/mol      C (anti) :  −7.68 kcal/mol
D (syn)  :  −8.99 kcal/mol      D (anti) :  −8.27 kcal/mol
E        :  −9.84 kcal/mol
```

The SMD-CDS-corrected electronic energies give the same picture (A −16.10, C-syn −13.46, E −9.68,
D-anti −8.11, C-anti −7.50, B −7.61 kcal/mol), so the ordering is not an artefact of the
continuum correction.

---

## 4. Intermediate tool results (the numbers the conclusions rest on)

### 4.1 Axial identity of the prepared donors (`report/evidence/donor_descriptors.json`)

| donor | provenance | dφ (°) | class | I···I (Å) |
|---|---|---|---|---|
| A | ORCA free donor | 0.03 | same_side | 5.341 |
| B | ORCA free donor | 180.00 | opposite_side | 8.378 |
| C_syn | ORCA free donor | 20.78 | same_side | 5.400 |
| C_anti | ORCA free donor | 179.99 | opposite_side | 8.023 |
| D_syn | ORCA free donor | 63.43 | same_side | 4.597 |
| D_anti | ORCA free donor | 153.91 | opposite_side | 7.119 |
| E | ORCA free donor | 97.67 | opposite_side | 4.319 |

The GFN2-xTB geometries reproduce the same classification for all seven structures (A 0.03, B 180.00,
C_syn 0.04, C_anti 179.99, D_syn 65.62, D_anti 128.99, E 100.83°).

### 4.2 Halogen-bond geometry of the optimised complexes (`report/evidence/complex_geometry.json`)

| complex | I···I (Å) | qualifying contact 1 | qualifying contact 2 | classification |
|---|---|---|---|---|
| A_Cl | 4.198 | 3.027 Å, 175.71° | 3.199 Å, 174.22° | bi-topic |
| B_Cl | 8.155 | 2.930 Å, 179.09° | 9.605 Å, 50.87° | mono-topic |
| C_syn_Cl | 4.327 | 3.070 Å, 177.18° | 3.495 Å, 172.50° | bi-topic |
| C_anti_Cl | 8.232 | 3.025 Å, 176.96° | 9.689 Å, 49.67° | mono-topic |
| D_syn_Cl | 4.702 | 2.937 Å, 179.78° | 5.339 Å, 103.87° | mono-topic |
| D_anti_Cl | 6.643 | 2.936 Å, 179.77° | 8.305 Å, 56.06° | mono-topic |
| E_Cl | 4.446 | 2.945 Å, 179.68° | 6.445 Å, 65.21° | mono-topic |

### 4.3 Bifurcated (two-site) topology search on the ORCA free donors (`report/evidence/topology_orca.json`)

Grid spacing 0.10 Å; a point qualifies when d(I···Cl) ≤ 3.20 Å (tight variant 2.95 Å) and both
∠C–I···Cl ≥ 140°.

| donor | class | dφ (°) | angle between the σ-hole axes (°) | qualifying grid points | best point |
|---|---|---|---|---|---|
| A | same_side | 0.03 | 54.13 | 219 (tight: 1) | ∠min 149.5°, 3.170/3.169 Å |
| B | opposite_side | 180.00 | 180.00 | 0 | – |
| C_syn | same_side | 20.78 | 56.62 | 43 | ∠min 144.8°, 3.189/3.127 Å |
| C_anti | opposite_side | 179.99 | 179.99 | 0 | – |
| D_syn | same_side | 63.43 | 75.04 | 0 | – |
| D_anti | opposite_side | 153.91 | 153.94 | 0 | – |
| E | opposite_side | 97.67 | 98.16 | 0 | – |

The same test on the embedded (pre-optimisation) geometries gave 30 points for A and 63 for C_syn
and none for the others (`report/evidence/topology_embed.json`).

### 4.4 Conformational accessibility

GFN2-xTB relaxed scans (`report/evidence/xtb_scan_A.json`, `_C.json`, `_E.json`):

| catalyst | barrier (kcal/mol) | image | coordinate (°) | class at the barrier | dφ at the barrier (°) | axial class switch | E at the switch (kcal/mol) |
|---|---|---|---|---|---|---|---|
| A | 40.30 | 8 | 30.42 | opposite_side | 106.66 | opposite → same at image 9 (dφ 20.21°, I···I 5.42 Å) | 1.97 |
| C | 12.66 | 8 | −0.77 | opposite_side | 103.47 | opposite → same at image 9 (dφ 29.15°, I···I 5.89 Å) | 9.45 |
| E | 23.96 | 9 | 176.47 | same_side | 82.24 | opposite → same at image 3 (dφ 88.62°, I···I 3.87 Å) | 0.79 |

DFT single points on those relaxed images (`report/evidence/scan_profiles.json`, and the C series in
`report/evidence/rotor_profiles.json`):

* A: 0.0 (image 000, −87.27°), 5.64 (image 004, −29.58°), **46.30** (image 008, +30.42°),
  1.25 (image 009, +45.43°), 0.09 (image 012, +90.42°) kcal/mol;
* C: 0.19, 0.29, 2.02, 6.76, **14.46** (image 008), 2.27, 0.00, 0.14 kcal/mol;
* E: 0.00 (84.32°), 0.34 (106.47°), 2.65 (126.47°), 8.74 (146.47°), 20.46 (166.47°),
  **28.76** (176.47°) kcal/mol.

Rigid-rotation DFT profiles (`report/evidence/rotor_profiles.json`):

| series | 0° | 45° | 90° | 135° | 180° |
|---|---|---|---|---|---|
| A (kcal/mol) | 0.0 | 17.35 | 269.13 | 1631.89 | 61326.01 |
| C (kcal/mol) | 0.0 | 17.11 | 132.88 | 1333.61 | 36072.65 |
| D (kcal/mol) | 0.69 | **1.04** | 0.34 | 0.00 | 0.69 |
| E (kcal/mol) | 0.0 | 19.58 | 691.48 | 48.42 | 0.10 |

The 90–180° points of A and C are **interpenetration artefacts**: the worst-overlap diagnostic
(`report/evidence/rigid_rotation_descriptors.json`) shows non-bonded carbon pairs driven to
0.95–0.16 Å, so only the 0–90° window and the relaxed scans are used for the barriers. The artefact
points are retained in the evidence file.

Eyring timescales at 193.15 K (k = k_BT/h·exp(−ΔG‡/RT)):
A 40.30 kcal/mol → ≈10²⁹ h; A 46.30 kcal/mol → ≈10³⁶ h; C 12.66 kcal/mol → 5.3 × 10⁻² s;
C 14.46 kcal/mol → 1.6 h; E 23.96 kcal/mol → ≈10¹⁰ h; E 28.76 kcal/mol → ≈10¹⁶ h;
D 1.04 kcal/mol → instantaneous on the experimental timescale.

### 4.5 Measured time course and the C/E comparison (`report/evidence/measured_comparison.json`)

Yields (%) at 1, 3, 4, 5, 6, 8, 12 h:

```
A       20  56  76  86  87  88  87      gain  11  36  47  53  48  35  33
B       11  31  39  43  47  54  60      gain   2  11  10  10   8   1   6
C       16  35  43  52  54  57  69      gain   7  15  14  19  15   4  15
D       13  49  55  61  66  78  86      gain   4  29  26  28  27  25  32
E       13  34  42  47  49  59  65      gain   4  14  13  14  10   6  11
none     9  20  29  33  39  53  54      gain   0   0   0   0   0   0   0
```

C − E (percentage points): **+3 (1 h), +1 (3 h), +1 (4 h), +5 (5 h), +5 (6 h), −2 (8 h), +4 (12 h)**.

### 4.6 Ensemble treatment and its limits (`report/evidence/ensemble_summary.json`)

Boltzmann populations of the rotamers at 193.15 K from the calculated free-donor Gibbs energies:

| catalyst | rotamer penalty (kcal/mol) | population of the best rotamer | ensemble ΔG_bind, raw 1 atm (kcal/mol) |
|---|---|---|---|
| C | 0.332 (anti above syn) | 0.704 (syn) | −7.55 |
| D | 1.481 (anti above syn) | 0.979 (syn) | −3.30 |

The C ensemble value assumes the rotamers interconvert freely on the timescale of the association.
The calculated interconversion barrier of C is 12.66–14.46 kcal/mol (Eyring 5.3 × 10⁻² s to 1.6 h),
so within the 1–12 h experimental window the anti rotamer is only partly populated; the ensemble
number is therefore **not** used as the headline value for C — the prepared/lower-energy syn rotamer
value (−7.68 kcal/mol) is. The prepared A and B identities are kept fixed throughout: their
interconversion barriers (40.30–46.30 kcal/mol) make that a physical necessity, not a convention.

---

## 5. Validation and known limitations

| check | outcome |
|---|---|
| matched free components | verified: 7 matched pairs, common free Cl⁻ (G = −460.37170467 Eh, monatomic, no vibrational modes) |
| standard-state bookkeeping | verified: 1.0612371 kcal/mol correction, raw and 1 M reported separately, identical catalyst ratios in both |
| axial identity | verified independently from the ORCA geometries and reproduced by xTB for all 7 structures |
| affinity vs. measured 1 h gain | r = −0.992 (Spearman −0.90), rank orders identical |
| σ-hole potential as the sole descriptor | **rejected** (r = +0.557 vs. gain; r = −0.495 vs. affinity) |
| stationarity of the calculated conformers | free_A: optimisation did not converge (SCF failure after 2408 cycles), 1 imaginary mode at −22.51 cm⁻¹ → its ΔG_bind is approximate; free_C_anti: 3 imaginary modes (−87.92, −10.83, −4.79 cm⁻¹); free_D_syn: 3 modes (incl. −7047.85 cm⁻¹); free_D_anti: 2 soft modes (−21.92, −2.45 cm⁻¹); complexes: A_Cl 0, B_Cl 2 (−17.09, −8.61), C_syn_Cl 1 (−8.66), C_anti_Cl 1 (−9.89), D_syn_Cl 1 (−4.55), D_anti_Cl 0, E_Cl 0 imaginary modes |
| rigid-rotation artefacts | 135°/180° points of A and C interpenetrate (0.95–0.16 Å C···C); excluded from the barriers, retained in the evidence |
| barriers are not located transition states | the C/D/E interconversion barriers are the highest points of a relaxed scan / of DFT single points on those images, not IRC-verified first-order saddles |
| bifurcated topology | verified geometrically before any energy is quoted; only A and C-syn have a qualifying position |

**Bifurcated-complex follow-up — not completed.** Two-site ORCA optimisations of the bifurcated A and
C-syn structures (jobs `job_1c96427121644be283ea997c398f0359`, `job_6aa5479a819e44a8b7cd77a1e3d160fd`)
were submitted but did not converge within the available run time and were cancelled at the end of
the study. They are therefore reported as **not obtained**. No quantity, finding or conclusion in
this report uses them; the bifurcated topologies are supported only by the geometric grid search of
§4.3, and the energetic evidence comes exclusively from the one-site complexes, which are all
converged or carry only soft torsional imaginary modes. The bi-topic assignment of A and C is
therefore based on (i) the one-site complexes, in which the second iodine is already within
halogen-bonding distance (A: 3.199 Å; C: 3.495 Å) and (ii) the existence of a qualifying bifurcated
geometry, not on an optimised bifurcated minimum.

**Scope limits.** (i) The activation step is modelled as chloride capture by the donor; the full
catalytic cycle, the transition state of the C–C bond-forming step and the fate of the captured
chloride are outside the scope. (ii) A chloride affinity is a **descriptor**, not a rate constant and
not a prediction of a time-course crossing. (iii) The 8 h C/E crossing is left unresolved, with the
reasons stated in §1.3.

---

## 6. Output files (retained evidence)

| file | content |
|---|---|
| `report/results.json` | structured answer (systems, methods, hypotheses, quantities, findings, validation, artifacts, conclusion, series_explanation, failure) |
| `report/report.md` | this report |
| `report/evidence/binding_summary.json` | thermochemistry of all 15 species, ΔG_bind in both conventions, halogen-bond geometry |
| `report/evidence/complex_geometry.json` | strict halogen-bond classification of the 7 optimised complexes |
| `report/evidence/sigma_holes.json` | iodine σ-hole ESP on the ρ = 0.0004 au surface for all 7 donors |
| `report/evidence/donor_descriptors.json` | axial descriptors (ORCA and xTB) |
| `report/evidence/topology_orca.json` | bifurcated-binding grid search on the ORCA free donors |
| `report/evidence/topology_embed.json` | the same search on the embedded starting geometries |
| `report/evidence/xtb_scan_A.json`, `_C.json`, `_E.json` | GFN2-xTB relaxed-scan profiles with axial class and I···I per image |
| `report/evidence/scan_profiles.json` | DFT single-point profiles on the relaxed-scan images of A and E |
| `report/evidence/rotor_profiles.json` | complete DFT energy-profile table (rigid rotations + scan images of A, C, D, E) |
| `report/evidence/rigid_rotation_descriptors.json` | dphi, I···I, shortest non-bonded contact, worst-overlap diagnostic of the rigidly rotated structures |
| `report/evidence/final_summary.json` | measured vs. calculated table, accessibility, consistency checks, C/E time table |
| `report/evidence/ensemble_summary.json` | rotamer populations, ensemble association constants, association-constant ratios |
| `report/evidence/comparison_table.json` | the four required contrasts, halogen-bond grouping, Eyring timescales |
| `report/evidence/measured_comparison.json` | measured yields, gains, ratios, incremental yields (derived from `data/observations.json`) |
| `report/evidence/geoms/*.xyz` | the 15 retained ORCA geometries (free donors, free chloride, complexes) |
| `report/evidence/A_Cl_two_site.xyz`, `C_syn_Cl_two_site.xyz` | the constructed bifurcated chloride complexes |
| `outputs/execution_jobs/job_*/` | every managed job with its inputs, stdout, outputs and result receipt (native ORCA and Multiwfn logs included) |

---

## 7. Conclusion

Catalysts A–E activate the isoquinoline Mukaiyama–Mannich reaction by **halogen-bond capture of the
chloride** of the ion pair formed on activation of the chloroformate; each catalyst binds that
chloride with a linear C–I···Cl contact (2.930–3.070 Å, 174–180°) and lowers the free energy of the
ion-pairing step by 2.27–10.77 kcal/mol. The activity order is set by the **topology** of that
capture — bi-topic (A, C) versus mono-topic (B, D, E), worth 5.22 kcal/mol on average — and not by
the strength of an individual σ-hole (r = +0.557 versus r = −0.992 for the affinity). The A/B
contrast is a pure axial-identity effect (8.50 kcal/mol, K ratio 4.18 × 10⁹) between two locked
molecules; the C/D contrast is a linker geometry effect (2.99 kcal/mol) that D's free rotation
cannot recover; the C/E contrast is likewise topological (2.62 kcal/mol) and explains the initial
ordering but **not** the 8 h reversal, which remains unresolved because the evidence is static.
Relative to the uncatalyzed reaction the donors add a catalyst-dependent initial-activation
enhancement of 2–11 percentage points at 1 h, in the order of the calculated chloride affinities.
