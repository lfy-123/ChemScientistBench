# Conformational dependence of Sn–C scalar coupling in SnBu₃ heterocycles: what the electronic structure actually says

**Paper ID:** `paper_a21b91f97ce3c68f`
**Question:** What electronic factors explain the conformational dependence of tin–carbon scalar coupling across the three supplied heterocycles, and how far does a common explanation apply across the oxygen and sulfur scaffolds?

---

## 1. Direct answer

The conformational dependence of the ring ¹J(¹¹⁹Sn,¹³C14) is a **Fermi-contact effect localised on the ring Sn–C14 bond**, and **no single electronic descriptor explains it across all three scaffolds**. The method route's proposed common cause — antiperiplanar heteroatom lone-pair donation into the ring C–Sn σ* orbital — survives only as a restricted, scaffold-dependent contributor, and is refuted as a *common* explanation.

Four results carry that answer.

| Scaffold | Ring ¹J axial (Hz) | Ring ¹J equatorial (Hz) | Axial − equatorial (Hz) | FC share of change |
|---|---|---|---|---|
| **6** (2-tetrahydropyranyl, one α-O) | −344.970 | −406.172 | **+61.202** | 97.9 % |
| **7** (1,3-dioxan-2-yl, two α-O) | −457.818 | −538.128 | **+80.310** | 94.6 % |
| **13** (1,3-dithian-2-yl, no α-heteroatom) | −305.239 | −216.502 | **−88.737** | 98.8 % |

1. **FC carries the response, and it is ring-local — though not insulated.** In every scaffold the Fermi-contact term accounts for 94.6–98.8 % of the axial/equatorial change, with PSO ≤ 1.3 Hz, SD ≤ 3.5 Hz and DSO ≤ 0.02 Hz. A *rigid* rotation of the whole SnBu₃ group about the C14–Sn axis — which changes no bond length, no C–Sn–C angle and not the Sn–C14 orientation relative to the ring — moves the ring coupling by **12.2 %, 25.4 %, 32.5 % and 13.0 %** of each conformer's own axial/equatorial change (6-ax, 6-eq, 13-ax, 13-eq). The family change therefore exceeds the molecule's own azimuth band by **3.08× to 8.18×** in every conformer: the ring bond responds, and the response is resolved against butyl orientation, but butyl azimuth is a real 12–33 % contribution rather than a negligible one.

2. **The sign reverses on the sulfur scaffold.** |J| is *smaller* in the axial form for 6 and 7 and *larger* for 13. Scaffold 13 has **no heteroatom bonded to C14** (both S atoms are β), so an n(X)→σ*(C14–Sn) interaction of the proposed kind cannot operate there at all — yet it shows the largest response and the opposite sign. A mechanism that is structurally impossible for the scaffold where the effect is largest cannot be the common cause.

3. **The apparent correlation is a scaffold contrast, not a cause.** Across all six conformers, α-heteroatom p character in the ring σ manifold correlates with ring ¹J at r = −0.82 — but that number is produced entirely by scaffold 13 having *zero* α-heteroatom participation. Within the four oxygen conformers, where the interaction is geometrically available, the same descriptor correlates at only r = −0.41 (n = 4, Spearman −0.80), and the best antiperiplanarity deviation at r = −0.40. Bond length and Mayer bond order fail outright: the axial form has the *longer* Sn–C14 bond and the *larger* Mayer bond order in all three scaffolds, yet |J| moves in opposite directions.

4. **Ring and butyl are separable by their treatment dependence.** With a matched nonrelativistic treatment the ring contrast ratio (X2C/nonrel) scatters from **0.81 to 3.15** across the three scaffolds, whereas the butyl-mean contrast ratio is nearly constant at **0.82–0.87** while keeping its sign everywhere. Two responses that scale so differently with the same change of Hamiltonian are not one mechanism.

**What transfers across all three scaffolds** is the mechanism *class* (Fermi contact, ring-local) and the requirement of a relativistic treatment. **What does not transfer** is the sign, the magnitude, or any single electronic descriptor.

---

## 2. Objects and atom mapping

All three complete neutral SnBu₃ derivatives were studied with the supplied identity mapping preserved exactly: **Sn = atom 5**, **ring carbon C14 = atom 14**, **directly bonded butyl carbons = 4, 6, 10**. All three n-butyl chains were retained in every calculation. Atom order in every ORCA deck was verified to equal the identity-file order.

| Scaffold | Formula | Ring | Heteroatom topology |
|---|---|---|---|
| **6** | C₁₇H₃₆OSn | C14–C15–C16–C17–C18–O19, O19 bonded to C14 | one **α** O (O19) |
| **7** | C₁₆H₃₄O₂Sn | C14–O15–C16–C17–C18–O19, both O bonded to C14 | two **α** O (O15, O19) |
| **13** | C₁₆H₃₄S₂Sn | C14–C15–S16–C17–S18–C19, both S β to C14 | **no α heteroatom**; two β S (S16, S18) |

Conformer families were separated by θ, the angle between the Sn–C14 vector and the least-squares ring-plane normal (axial-like θ < 40°, equatorial-like θ > 50°). One representative of each family per scaffold was carried forward, giving six explicitly mapped structures:

| Conformer | θ (deg) | r(Sn–C14) (Å) | Mayer BO Sn–C14 | q(Sn) Mulliken |
|---|---|---|---|---|
| 6 axial-like | 11.83 | 2.2093 | 0.931 | +0.970 |
| 6 equatorial-like | 79.68 | 2.1748 | 0.848 | +1.013 |
| 7 axial-like | 11.52 | 2.2297 | 0.931 | +0.956 |
| 7 equatorial-like | 80.08 | 2.1820 | 0.831 | +1.007 |
| 13 axial-like | 4.11 | 2.1893 | 0.855 | +0.968 |
| 13 equatorial-like | 88.27 | 2.1833 | 0.836 | +0.993 |

All six are **genuine minima** at the geometry level: matched PBE0-D3BJ/def2-TZVP analytic frequencies give **zero imaginary modes**, lowest real modes 9.7–18.0 cm⁻¹ (see §7).

---

## 3. Methods: what was actually run

| Stage | Action / backend | Level | Purpose |
|---|---|---|---|
| Family construction | `submit_analysis_program` (managed Python, RDKit) | ETKDGv3, 400 confs, prune 0.30 Å | axial/equatorial candidates |
| Reference geometries | `optimize_geometry` action, **ORCA 6.1.1** | PBE0 D3BJ def2-TZVP, RIJCOSX, TightSCF/TightOpt | six mapped structures |
| Frequency validation | `submit_native_job` (ORCA) | **PBE0 D3BJ def2-TZVP** `AnFreq` at the optimized geometry | minima check |
| **Coupling response** | `submit_native_job` (ORCA) | **PBE0 X2C x2c-TZVPall x2c/J RIJCOSX DefGrid3** | total J + full component decomposition + K |
| Electronic interpretation | `submit_native_job` (ORCA) | same SCF level | per-MO Mulliken reduced orbital populations, fragments, Mayer |
| Mechanistic control | `submit_native_job` (ORCA) | same coupling level, rigid torsion | ring-bond vs whole-Sn-environment test, **both conformers of 6 and 13** |
| Hamiltonian control | `submit_native_job` (ORCA) | PBE0 x2c-TZVPall, **no X2C** | treatment dependence, **all six conformers, ring + all three butyl** |

### 3.1 The relativistic treatment actually used (read from output, not from the basis name)

Every production coupling output independently prints:

```
Scalar-relativistic X2c transformation in RKB enabled
Response of the unitary decoupling matrix:      on
One electron integrals ...                      YES(X2C)
WARNING: Nuclear properties are sensitive to picture change effects!
  ===> : Setting %rel PictureChange = 2
Finite nucleus model:                           off
```

So the treatment is **scalar-relativistic exact two-component (X2C) in the RKB basis, with the response of the unitary decoupling matrix included, one-electron picture-change correction at level 2 (auto-selected by ORCA), point nucleus, all-electron x2c-TZVPall and no ECP on Sn**. It is *not* ZORA, *not* DKH, and *not* an ECP-based scalar correction — each of which would give a different number for the same basis-set label.

### 3.2 Isotope, sign and reference convention

Every deck requested `Nuclei = all C { ssall, ist = 13 }` and `Nuclei = 5 { ssall, ist = 119 }`, with `PrintReducedCoupling true`. So all reported values are **¹J(¹¹⁹Sn,¹³C)** isotopologues in Hz, in ORCA's convention (positive = same sign as the magnetogyric-ratio product), computed on **identical geometries, basis, grid and thresholds** for the ring bond and all three butyl bonds. Reduced couplings K (10¹⁹ T J⁻²) were printed alongside; K/J is constant at −0.88272 over all 24 pairs, so K is quoted for isotope-independence and sign clarity only and adds no independent information.

The four Sn–C pairs requested per conformer were `{4 3} {4 5} {4 9} {4 13}` in ORCA's **0-based** indexing, i.e. atom ids 4, 5, 6, 10, 14.

### 3.3 Component closure and totals

Total minus (DSO + PSO + FC + SD + SD/FC) is **≤ 0.001 Hz** for all 24 Sn–C pairs. FC is 97.4–98.3 % of the *total* ring coupling in every conformer — but the total is never replaced by FC anywhere in this report; the residual PSO and SD terms are tabulated for every pair.

### 3.4 Scope of the two control experiments, as actually run

Both controls were extended in a second round after their first-round versions proved too narrow to support the conclusions drawn from them:

* **Rigid azimuth scan** — the C14–Sn internal rotation (all bond lengths, all C–Sn–C angles, the ring geometry and the Sn–C14 orientation held fixed; only the butyl azimuth changes) was run on **both conformers of scaffold 6 and both conformers of scaffold 13**, at +90°, +180°, +270° from each conformer's own reference. The reference point of each scan *is* that conformer's production geometry, so no separate Δ=0 calculation is needed. Usable points: 3/3 for 6 axial, 3/3 for 6 equatorial, 2/3 for 13 axial (the +180° point closes a 1.93 Å H···H contact and was not run), 3/3 for 13 equatorial. Scaffold 7 was not scanned because the first round had already established that its ring/butyl behaviour is not the contested case, and the two scanned scaffolds span the sign reversal.
* **Hamiltonian control** — the matched nonrelativistic calculation (identical basis, grid, thresholds and `%eprnmr` block; only the X2C Hamiltonian removed) was run for **all six conformers and all four Sn–C pairs**, not only the ring bond of two scaffolds. This is what makes the ring-vs-butyl treatment comparison in §7.1 possible.

The purpose of extending the scan to the equatorial partners was to test whether the first round's scaffold-level statement about azimuth sensitivity was a property of the scaffold or of the one conformer sampled. It was the latter (§6.3).

---

## 4. Required result 1 — ring J and all three butyl J values, per conformer

Total ¹J(¹¹⁹Sn,¹³C) in Hz. Parenthesised value after the mean is the population standard deviation over the three butyl carbons.

| Conformer | **Ring C14** | **Butyl C4** | **Butyl C6** | **Butyl C10** | **Butyl mean** | Butyl spread |
|---|---|---|---|---|---|---|
| 6 axial-like | −344.970 | −268.181 | −244.070 | −212.967 | **−241.739** (27.68) | 55.21 |
| 6 equatorial-like | −406.172 | −288.369 | −250.779 | −294.579 | **−277.909** (23.70) | 43.80 |
| 7 axial-like | −457.818 | −245.647 | −202.942 | −246.627 | **−231.739** (24.94) | 43.69 |
| 7 equatorial-like | −538.128 | −285.719 | −264.776 | −301.878 | **−284.124** (18.60) | 37.10 |
| 13 axial-like | −305.239 | −264.047 | −339.630 | −248.981 | **−284.219** (48.57) | 90.65 |
| 13 equatorial-like | −216.502 | −279.513 | −279.487 | −270.995 | **−276.665** (4.91) | 8.52 |

`J_Bu = (J_Sn,C4 + J_Sn,C6 + J_Sn,C10)/3`, with the individual values retained.

### 4.1 Signed contrasts (axial minus equatorial) and their resolution

| Scaffold | Ring ΔJ (Hz) | Butyl ΔJ per carbon (Hz) | Butyl mean Δ (Hz) | t (butyl) | Ring Δ / butyl-mean Δ |
|---|---|---|---|---|---|
| **6** | **+61.202** | +20.188 / +6.709 / +81.612 | +36.170 | **1.57** | 1.69 |
| **7** | **+80.310** | +40.072 / +61.834 / +55.251 | +52.386 | **8.13** | 1.53 |
| **13** | **−88.737** | +15.466 / **−60.143** / +22.014 | −7.554 | **−0.29** | 11.7 |

The `t` column is the mean divided by its standard error over the three butyl carbons — the empirical resolution of a butyl contrast.

**Magnitude comparison, kept separate from the sign:** |J|axial = 344.97 vs |J|eq = 406.17 (6); 457.82 vs 538.13 (7); **305.24 vs 216.50 (13)**. The axial magnitude is *smaller* for 6 and 7 and *larger* for 13 — the same sign reversal, stated in magnitudes.

**Resolution, honestly:** only scaffold **7** resolves a butyl-family contrast (t = 8.13, all three carbons shifting the same way, spread 11.2 Hz). Scaffold **6** does not (t = 1.57, per-carbon changes ranging 6.7–81.6 Hz). Scaffold **13** not only fails to resolve a butyl contrast — it is internally sign-inconsistent, with C6 shifting by −60.1 Hz while C4 and C10 shift by +15.5 and +22.0 Hz. A butyl arithmetic mean of −7.6 Hz there describes no actual bond in the molecule.

This is why the butyl average **cannot** be used as a proxy for the ring bond: the ring change exceeds the butyl-mean change by 1.5–1.7× on the oxygen scaffolds and by an order of magnitude on 13, and the per-carbon directions disagree.

### 4.2 Reduced coupling K

K_total (10¹⁹ T J⁻²) for the ring bond: 304.513 (6 ax), 358.537 (6 eq), 404.126 (7 ax), 475.018 (7 eq), 269.441 (13 ax), 191.111 (13 eq). The axial-minus-equatorial K contrasts are −54.024, −70.892 and **+78.330** — the same sign pattern as in Hz, with the sign flip on 13 preserved.

---

## 5. Required result 2 — which response contributions account for the change

Component shifts (axial minus equatorial, ring bond, Hz):

| Scaffold | DSO | PSO | **FC** | SD | SD/FC | Total | FC share |
|---|---|---|---|---|---|---|---|
| 6 | −0.001 | +0.027 | **+59.913** | +1.263 | −0.000 | +61.202 | 97.9 % |
| 7 | +0.001 | +0.890 | **+75.967** | +3.452 | 0.000 | +80.310 | 94.6 % |
| 13 | −0.013 | −1.246 | **−87.681** | +0.204 | 0.000 | −88.737 | 98.8 % |

The **Fermi-contact term accounts for essentially all of the conformational change** in all three scaffolds. PSO is the only other term that even reaches 1 Hz (and only on 13); the spin-dipole term contributes ≤ 3.5 Hz; DSO is negligible. Total is retained throughout — no claim rests on FC replacing J.

Note the direction of the FC shift differs between scaffolds: FC becomes *less* negative axially for 6 and 7 and *more* negative axially for 13. Since FC is the entire response, the sign reversal of §4 *is* a sign reversal of the FC shift, not a re-balancing between terms.

### 5.1 Connection to atom-mapped electronic structure

The electronic interpretation used ORCA's own per-MO **Mulliken reduced orbital populations**, with fragments defined inline so that fragment 1 = {Sn5, C14}, fragment 2 = ring heteroatoms, fragment 3 = butyl C {4, 6, 10}, fragment 4 = remainder. Ring σ(Sn–C14) MOs were identified by joint participation weight `w = pop(Sn)·pop(C14)/100` among occupied and virtual orbitals, **not** by a hand-picked index. An alternative s-character criterion was tested and **rejected**: it selected MOs with large C14 s but negligible Sn s amplitude (MO 50/51/54 in 6 axial), i.e. carbon-local orbitals, not the Sn–C bond.

Ring σ(Sn–C14) manifold, dominant occupied MO:

| Conformer | MO | E (eV) | Sn s / p | C14 s / p | α-het p | β-het p |
|---|---|---|---|---|---|---|
| 6 ax | 97 | −0.2290 | 0.7 / 18.2 | 2.0 / 20.3 | **28.9** (O19) | 0 |
| 6 eq | 97 | −0.2432 | 0.1 / 15.1 | 1.4 / 27.9 | **16.0** (O19) | 0 |
| 7 ax | 97 | −0.2291 | 0.6 / 18.5 | 6.2 / 20.4 | **15.6 + 16.4** (O15, O19) | 0 |
| 7 eq | 97 | −0.2349 | 0.1 / 11.5 | 1.6 / 22.3 | **26.6 + 5.4** (O15, O19) | 0 |
| 13 ax | 101 | −0.2614 | 0.1 / 16.7 | 2.3 / 25.9 | 0 (none α) | 5.8 + 6.2 (S16, S18) |
| 13 eq | 103 | −0.2602 | 0.0 / 14.3 | 1.8 / 27.7 | 0 (none α) | 7.7 + 19.6 (S16, S18) |

The ring σ(Sn–C14) MO in every conformer is a **Sn 5p / C14 2p** σ bond with only small s admixture (C14 s fraction 4.8–23.3 %). It carries substantial α-oxygen p population in the two oxygen scaffolds (16–32 %) but only 5.8–19.6 % β-sulfur p population in scaffold 13. This is consistent with the geometric fact that only the α heteroatom is positioned to overlap the C14–Sn σ frame; the β sulfur atoms are 2.79 Å from C14 with a C14···S–Sn angle of 31–37°, i.e. through-space rather than through-bond aligned.

**Crucially, this is ground-state population, not a decomposition of J.** Mulliken per-MO populations describe which MOs exist and what they contain; they are not the response density that produces the coupling. The attempted export of the response Fock/overlap matrices failed (§8), so no orbital-interaction (NBO/NLMO-style) decomposition of J is claimed anywhere in this report.

---

## 6. Required result 3 — cross-scaffold test of the proposed explanation

The route proposed that **antiperiplanar heteroatom lone-pair (or bond) donation into the ring C–Sn σ\* orbital** explains the responses across all three scaffolds. It was tested three ways.

### 6.1 It is structurally impossible on the scaffold with the largest effect

Scaffold 13 has **no heteroatom bonded to C14**. An n(X)→σ*(C14–Sn) interaction requires X bonded to the carbon bearing the Sn. It cannot be formed there. Yet 13 shows the largest |ΔJ| (−88.7 Hz) and the opposite sign. Any explanation of the form "α-heteroatom lone pair controls the response" therefore cannot be a common cause; at best it describes the two oxygen scaffolds.

### 6.2 Within the oxygen scaffolds the descriptor does not track J

Restricting to the four oxygen conformers — where the interaction *is* geometrically available — gives:

| Descriptor | r (O conformers, n = 4) | r (all six) | Interpretation |
|---|---|---|---|
| α-het p character of ring σ manifold | **−0.41** | −0.82 | strong only via scaffold contrast |
| max α-het p over σ MOs | **−0.40** | −0.82 | same |
| best antiperiplanarity deviation | **−0.40** | −0.40 | no relation to J |
| θ (Sn–C14 vs ring normal) | −0.50 | −0.04 | weak, non-monotonic |
| r(Sn–C14) | +0.21 | −0.16 | wrong sign for a bond-order argument |
| C14 s fraction of σ MO | −0.10 | −0.30 | no relation |

The six-point r = −0.82 is **entirely a scaffold contrast**: scaffold 13 has zero α-heteroatom participation and happens to have the smallest |J| at the axial end. A ranking or descriptor correlation of that kind does not establish a common cause, and the within-scaffold coefficient (−0.41, n = 4, and *negative* in the direction opposite to naive expectation) shows the descriptor does not even order the four oxygen conformers correctly.

### 6.3 The mechanistic control: is the ring bond responding, or the whole Sn environment?

This is the decisive test, because no single-conformer comparison can distinguish the two readings. The **entire SnBu₃ group** is rotated rigidly about the ring **C14–Sn axis** by +90°, +180° and +270°. Every bond length, every C–Sn–C angle, the ring geometry, the C14–Sn distance (invariant by construction) and the orientation of Sn–C14 relative to the ring plane are identical at every point. What changes is the **azimuth of the three butyl chains** about the ring bond. A σ*(C14–Sn) orbital is axially symmetric about that bond, so a mechanism residing in the ring bond predicts a *weak* dependence; a mechanism residing in the Sn environment predicts that ring and butyl couplings track each other.

**This scan was run on both conformers of each scaffold.** That matters: the first-round comparison used one conformer per scaffold and drew a scaffold-level conclusion from it, and the second conformer falsified that conclusion.

*Scaffold 6, axial-like* (family change +61.202 Hz; butyl family change +36.170 Hz)

| δ | Ring J | Butyl mean | Ring Δ | Butyl-mean Δ |
|---|---|---|---|---|
| 0 (production) | −344.970 | −241.739 | — | — |
| +90° | −345.884 | −236.867 | −0.914 | +4.872 |
| +180° | −340.574 | −227.244 | +4.396 | +14.495 |
| +270° | −348.052 | −232.675 | −3.082 | +9.064 |
| **band (max − min)** | **7.478 Hz = 12.2 %** | **14.495 Hz = 40.1 %** | | |

*Scaffold 6, equatorial-like* (family change +61.202 Hz)

| δ | Ring J | Butyl mean | Ring Δ | Butyl-mean Δ |
|---|---|---|---|---|
| 0 | −406.172 | −277.909 | — | — |
| +90° | −405.762 | −276.565 | +0.410 | +1.344 |
| +180° | −409.004 | −276.680 | −2.832 | +1.229 |
| +270° | −421.291 | −281.716 | −15.119 | −3.807 |
| **band** | **15.529 Hz = 25.4 %** | **5.151 Hz = 14.2 %** | | |

*Scaffold 13, axial-like* (family change −88.737 Hz; butyl family change −7.554 Hz)

| δ | Ring J | Butyl mean | Ring Δ | Butyl-mean Δ |
|---|---|---|---|---|
| 0 | −305.239 | −284.219 | — | — |
| +90° | −291.051 | −277.236 | +14.188 | +6.983 |
| +270° | −276.384 | −277.883 | +28.855 | +6.336 |
| **band** | **28.855 Hz = 32.5 %** | **6.983 Hz = 92.4 %** | | |

*Scaffold 13, equatorial-like* (family change −88.737 Hz)

| δ | Ring J | Butyl mean | Ring Δ | Butyl-mean Δ |
|---|---|---|---|---|
| 0 | −216.502 | −276.665 | — | — |
| +90° | −204.972 | −275.052 | +11.530 | +1.613 |
| +180° | −206.904 | −274.558 | +9.598 | +2.107 |
| +270° | −211.636 | −281.487 | +4.866 | −4.822 |
| **band** | **11.530 Hz = 13.0 %** | **6.929 Hz = 91.7 %** | | |

**The scaffold-level reading does not survive.** With one conformer each, scaffold 6 axial looked comparatively insensitive to butyl azimuth and scaffold 13 axial looked strongly sensitive (32.5 %). Running the equatorial partners reverses the ordering: scaffold 6 equatorial reaches **25.4 %** and scaffold 13 equatorial only **13.0 %**. Azimuth sensitivity is therefore a property of the *individual conformer's* butyl packing, not of the scaffold — and the earlier claim that scaffold 6 lacks a channel that scaffold 13 has is **withdrawn**.

**What does survive is a resolution statement.** For every conformer, how much larger is the axial/equatorial change than that same molecule's own azimuth band?

| Conformer | Ring band (Hz) | Ring resolution | Butyl band (Hz) | Butyl resolution |
|---|---|---|---|---|
| 6 axial | 7.478 | **8.18×** | 14.495 | 2.50× |
| 6 equatorial | 15.529 | **3.94×** | 5.151 | 7.02× |
| 13 axial | 28.855 | **3.08×** | 6.983 | 1.08× |
| 13 equatorial | 11.530 | **7.70×** | 6.929 | 1.09× |

The ring ordering is resolved against butyl azimuth in **every** conformer, but by a factor of only about three in the worst case (13 axial). The ring response is therefore *localised* rather than *insulated*: butyl orientation contributes 12–33 % of the ring change and cannot be neglected, but it never overturns the axial/equatorial ordering.

Note the butyl column: on scaffold 13 the butyl-mean family change (−7.554 Hz) is only **1.08–1.09×** its own azimuth band, i.e. the butyl "contrast" there is smaller than the butyl azimuth effect and is **not resolved at all**. Only scaffold 6 equatorial resolves a butyl contrast cleanly (7.02×).

**Robustness check, not a population average.** Averaging the ring coupling over the reference plus the scanned azimuths, per conformer, and then taking axial minus equatorial gives **+65.69 Hz** for scaffold 6 (vs +61.20 single-point) and **−80.89 Hz** for scaffold 13 (vs −88.74). The sign and approximate size survive. This is an *unweighted* arithmetic mean over four butyl orientations — it carries no Boltzmann weight, uses no energies, and is **not** a prediction of any experimental value.

### 6.4 What is supported, and where the explanation stops

| Statement | Verdict |
|---|---|
| FC carries the conformational change of ring ¹J in all three scaffolds | **supported** (94.6–98.8 %) |
| The ring change is localised in the Sn–C14 bond, not the Sn environment | **supported, with corrected margin** — family change exceeds each conformer's own azimuth band by 3.08–8.18×, but the band is worth 12–33 % |
| Azimuth sensitivity is larger on scaffold 13 than on scaffold 6 | **refuted** — 6 equatorial (25.4 %) exceeds 13 equatorial (13.0 %) |
| A relativistic Hamiltonian is required and materially changes absolute J | **supported** (§7) |
| α-heteroatom lone-pair donation is *the* cause on the oxygen scaffolds 6 and 7 | **not established** — within-scaffold correlation r = −0.41 (n = 4) with the wrong sign; no response-level orbital decomposition available |
| The same explanation transfers to the sulfur scaffold 13 | **refuted** — no α heteroatom exists; sign reversed |
| Any single descriptor (bond length, bond order, θ, s-character, het-p) explains all six | **refuted** — no descriptor has consistent sign or ordering |
| The sign reversal on 13 is explained | **unresolved** — see §9 |

---

## 7. Relativistic treatment: what it changes, and how far

The treatment was identified from output (§3.1). Its consequences were **measured**, on one fixed geometry (SnMe₄, idealized T_d), so that only the Hamiltonian and basis differ:

| Treatment | Mean ¹J(Sn,C) (Hz) | FC (Hz) | SD (Hz) |
|---|---|---|---|
| **X2C, x2c-TZVPall** (production) | **−423.437** | −474.904 | +40.767 |
| Nonrelativistic, same all-electron basis | −901.105 | −907.929 | +2.749 |
| Nonrelativistic, def2-TZVP + def2 ECP on Sn | **+1.635** | −0.052 | +2.169 |
| X2C, x2c-TZVPall-s (NMR-recontracted) | −400.792 | −454.079 | +41.891 |

- **X2C − nonrelativistic = +477.67 Hz**, i.e. the relativistic treatment *halves* the magnitude (−53.0 %). Absolute tin–carbon one-bond couplings are meaningless without it.
- **The ECP route collapses J to +1.64 Hz** (FC −0.05 Hz). A def2-ECP nonrelativistic treatment is not merely less accurate for this property — it is unusable, because the FC mechanism operates through the core region that the ECP removes.
- **Basis sensitivity within X2C is −22.65 Hz** (x2c-TZVPall vs x2c-TZVPall-s, ≈ 5 %), an order of magnitude smaller than the relativistic effect.

### 7.1 Does the *contrast* survive a change of treatment? — ring versus butyl

Matched nonrelativistic runs now cover **all six conformers and all four Sn–C pairs** (same functional, same all-electron basis, same grid and thresholds; presence/absence of the X2C flag verified in every output).

*Ring bond:*

| Scaffold | X2C ax−eq (Hz) | Nonrel ax−eq (Hz) | Same sign | Contrast ratio (X2C/nonrel) | FC share, X2C | FC share, nonrel |
|---|---|---|---|---|---|---|
| **6** | +61.202 | +19.439 | **yes** | **3.15** | 97.9 % | 101.5 % |
| **7** | +80.310 | +59.254 | **yes** | **1.36** | 94.6 % | 97.1 % |
| **13** | −88.737 | −109.131 | **yes** | **0.81** | 98.8 % | 99.5 % |

*Butyl mean:*

| Scaffold | X2C ax−eq (Hz) | Nonrel ax−eq (Hz) | Same sign | Contrast ratio (X2C/nonrel) |
|---|---|---|---|---|
| **6** | +36.170 | +43.110 | **yes** | **0.84** |
| **7** | +52.386 | +60.515 | **yes** | **0.87** |
| **13** | −7.554 | −9.189 | **yes** | **0.82** |

The **sign is robust** to the Hamiltonian in all three scaffolds for both the ring and the butyl couplings, so neither sign is a relativistic artifact. The **magnitudes** are not, and the ring and butyl behaviours differ in a way that matters:

- The **ring** contrast ratio scatters from **0.81 to 3.15** — the nonrelativistic treatment underestimates it by 3.1× on scaffold 6 and overestimates it by 1.2× on scaffold 13, with scaffold 7 (1.36×) in between. There is no common scaling factor.
- The **butyl-mean** contrast ratio is nearly constant at **0.82–0.87** across all three scaffolds.

Absolute magnitudes, by contrast, contract very similarly for both: ring X2C/nonrel = 0.46–0.63, butyl 0.51–0.56. So the difference above is specifically in the *contrast*, not in the overall scale.

That the ring and butyl contrasts respond so differently to the same change of Hamiltonian is independent evidence — from a completely different direction than the azimuth scan — that the ring Sn–C14 bond and the butyl Sn–C bonds are not one shared response.

FC dominates the ring contrast under *both* treatments (94.6–101.5 %), so the "FC carries the change" conclusion is not a relativistic artifact.

**No numerically isolated relativistic contribution to either contrast is claimed.** Claiming "the relativistic part of the contrast is X Hz" would require a decomposition the available calculations do not provide.

---

## 8. Intermediate results, including failures

### 8.1 Conformer generation

RDKit ETKDGv3 embedding (400 conformers per scaffold, prune 0.30 Å) produced 37 usable candidate geometries; families were cleanly separable by θ. **MMFF94s returned NaN** for these hypervalent Sn compounds (the force field has no Sn parameters), so no force-field energy ranking was possible and none is used anywhere in this report. Representatives were selected by geometry descriptors (θ, ring pucker, butyl torsions) instead.

The first attempt at this stage failed with `atom count mismatch 6: 19 vs 55`: RDKit parsed the explicit `[H:n]` bracket atoms of the mapped SMILES as separate heavy atoms. Fixed by parsing the heavy-atom graph, asserting heavy-atom order against the identity file, then `AddHs()` and asserting the full element sequence *and* every hydrogen's parent against the supplied bond list.

### 8.2 Geometry optimization

| Scaffold | E(axial) (Ha) | E(equatorial) (Ha) | ΔE (kcal/mol) |
|---|---|---|---|
| 6 | −958.425017 | −958.415284 | −6.11 |
| 7 | −994.309619 | −994.301557 | −5.06 |
| 13 | −1640.124736 | −1640.117391 | −4.61 |

The axial-like form is lower in all three. **This is not used to weight anything.** Only one conformer per family was characterized, so these are static single-conformer electronic differences, not conformational free energies, and **no population-averaged coupling is reported anywhere in this study**. The route and the task both require population evidence before a population average; this run does not provide it.

### 8.3 Frequency validation — correction of an earlier error

An initial frequency pass at **def2-SVP** produced 10–12 imaginary modes per structure, which would have invalidated any stationary-point claim. That pass was at a *different level from the optimization*. Re-running frequencies at exactly the optimization level (PBE0 D3BJ def2-TZVP) on exactly the optimized coordinates (verified to 0.0 Å) gives:

| Conformer | Imaginary modes | Lowest real modes (cm⁻¹) |
|---|---|---|
| 6 axial | **0** | 16.58, 24.64, 27.87, 34.00, 40.03 |
| 6 equatorial | **0** | 9.72, 21.49, 24.24, 24.85, 28.27 |
| 7 axial | **0** | 12.16, 16.25, 21.71, 28.95, 35.23 |
| 7 equatorial | **0** | 17.04, 18.84, 23.83, 26.65, 28.93 |
| 13 axial | **0** | 15.94, 23.25, 30.07, 30.78, 33.97 |
| 13 equatorial | **0** | 18.02, 20.44, 24.54, 26.95, 29.91 |

All six are minima. The earlier imaginary modes were a **level-mismatch artifact** and are withdrawn. (ORCA's line "Total number of imaginary perturbations ... 0" refers to a different quantity and was not used as the vibrational count; the counts above are from the final `VIBRATIONAL FREQUENCIES` block.)

### 8.4 Failed route: response-matrix export

An attempt to export the response Fock and overlap matrices via `orca_2json` failed with exit 64 — *"Fock matrix terms requested but NO densities are available"* — because the GBW from a coupling job carries no `.densities`. An `S`-only configuration was also attempted and this route was then abandoned. **Consequence:** the electronic evidence in §5.1 is ORCA's own per-MO Mulliken population, which is a ground-state quantity, and **no orbital-interaction decomposition of J is claimed**.

### 8.5 Other failures

The first SSCC pilot exited 55 because `%eprnmr` preceded the coordinate block (fixed by moving coordinates first). One scan-generator revision raised `NameError`, and an earlier revision produced sterically unusable geometries because the contact screen did not exclude bonded pairs (smallest accepted contact is now 2.38 Å). Two analysis submissions failed on null handling (`None` subtraction, `None` formatting), and one second-round analysis failed with `KeyError: 'x2c_6_ax'` because it looked production records up by conformer label instead of input name; all were fixed and the final runs completed with exit 0.

---

## 9. What remains unexplained

The **sign reversal on scaffold 13** is reported, not explained. Three contributions remain separable only with further work:

1. **A β-sulfur through-bond interaction** with the C14–C15 bond that has no α analogue. The ring σ(Sn–C14) MOs in 13 do carry 5.8–19.6 % β-S p population, so a through-bond channel is plausible, but population in a ground-state MO is not evidence of a response mechanism.
2. **The ring-puckering change** that necessarily accompanies the axial/equatorial switch.
3. **The butyl-azimuth channel.** The second-round scans show this is **not** a scaffold-13 peculiarity: it is worth 12.2 % (6 axial), 25.4 % (6 equatorial), 32.5 % (13 axial) and 13.0 % (13 equatorial) of the respective ring change. It is a *general* contribution that differs from conformer to conformer according to butyl packing.

Separating these requires either a *relaxed* (not rigid) torsion path, or a decomposition of the coupling response onto specific orbital pairs — which the failed export did not deliver. A population-averaged prediction would additionally require a real conformational ensemble with free energies, which this run explicitly does not provide. The unweighted azimuth average in §6.3 is a robustness check only.

---

## 10. Limitations

1. **Level mismatch between geometry and response.** Geometries: PBE0-D3BJ/def2-TZVP with the def2 ECP on Sn. Couplings: PBE0 X2C/x2c-TZVPall all-electron. The six structures are minima at the *optimization* level; no frequency was computed at the coupling level, so they are not demonstrated minima there.
2. **Scalar relativity only.** No spin–orbit coupling; point nucleus, which affects the FC term at Sn.
3. **One alternative Hamiltonian only.** Nonrelativistic runs now cover all six conformers and all four Sn–C pairs, but X2C-versus-none is the only treatment axis tested; no spin–orbit or finite-nucleus variant was compared.
4. **Single geometry, gas phase.** No vibrational averaging, no solvent, no thermal correction. Only one conformer per family per scaffold. All values are **conformer-specific, not population-averaged**.
5. **Ground-state populations, not response densities.** Mulliken partitioning is basis-dependent and is not a decomposition of J. Orbital-interaction (NBO/NLMO) analysis was attempted and failed.
6. **σ-manifold identification is heuristic.** The joint Sn(x)C participation criterion was used after testing and rejecting an s-character criterion; the MO labelling is not unique.
7. **Butyl rotamer coverage is limited.** The force field has no Sn parameters, so butyl chains were sampled by torsion diversity only; and the azimuth scans cover three rotations plus the reference per conformer (three usable points for 13 axial, whose +180° point closes a 1.93 Å H···H contact), so the reported azimuth bands are **lower bounds**.
8. **The azimuth scan samples butyl rotation only.** Ring puckering is the other coordinate that changes between the axial and equatorial families and was not scanned.
9. **Scaffold 7 was not azimuth-scanned.** The scan covers 6 and 13 only, chosen because they carry the sign contrast; the resolution statement in §6.3 is therefore verified on two of three scaffolds.
10. **The azimuth average is unweighted.** It is an arithmetic mean over a rigid scan, not a Boltzmann average; no conformational free energies were computed.
11. **n = 4 correlations are descriptive only.** No statistical significance is claimed for the within-oxygen-scaffold coefficients.
12. **Absolute J values are not experimentally comparable without cancellation of the usual DFT response error**; only differences between matched conformers are interpreted.

---

## 11. Provenance

| Item | Path |
|---|---|
| Master evidence (couplings, components, descriptors, correlations) | `outputs/coupling_and_orbital_evidence.json` |
| All 24 Sn–C pairs with FC/PSO/SD/DSO/Total/K/r/Mayer BO | `outputs/sscc_components_summary.csv` |
| Per-conformer descriptors and correlation table | `outputs/descriptor_and_correlation_table.csv` |
| Round 1: axial scan + X2C vs nonrelativistic comparison | `outputs/scan_and_treatment_evidence.json` |
| Round 1 flat table | `outputs/scan_and_treatment_table.csv` |
| **Round 2: six-conformer treatment comparison, both-conformer azimuth scans, resolution ratios, azimuth average** | `outputs/second_round_evidence.json` |
| **Round 2 flat table** | `outputs/second_round_table.csv` |
| Minimum verification (imaginary-mode counts) | `outputs/frequency_validation.json` |
| Six optimized geometries (identity atom order) | `outputs/geometry_xyz/{6,7,13}_{ax,eq}.xyz` |
| Production coupling decks | `code/orca_inputs/sscc_*.inp` |
| Rigid-rotation decks (axial) | `code/orca_inputs/scan/*.inp` |
| Rigid-rotation decks (equatorial) | `code/orca_inputs/scan_eq/*.inp` |
| Nonrelativistic decks, all four pairs | `code/orca_inputs/nrfull_*.inp` |
| SnMe₄ treatment decks | `code/orca_inputs/pilot_snme4_*.inp` |
| Analysis programs | `code/analyze_couplings.py`, `code/analyze_scan_and_treatment.py`, `code/analyze_second_round.py`, `code/build_starting_conformers.py`, `code/build_scan_geometries.py`, `code/build_scan_geometries_equatorial.py` |

**Resources.** 64 ORCA engine starts (58 native-software jobs + 6 action-layer optimizations), 15 managed Python analysis programs, 8 failed steps. 147 161 s of summed per-job wall time and 327.0 allocated core-hours, within the evaluator budget of 48 cores / 204 800 MiB / 0 GPU (peak simultaneous reservation 48 cores). Wall time is a sum over concurrent jobs, not elapsed clock time.