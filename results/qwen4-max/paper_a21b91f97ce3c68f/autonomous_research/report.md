# Conformational dependence of ¹J(¹¹⁹Sn,¹³C) in three SnBu₃ heterocycles:
# tetrahydropyran (pair 6), 1,3-dioxane (pair 7), 1,3-dithiane (pair 13)

**Research question.** What electronic factors explain the conformational
dependence of tin–carbon scalar coupling across the three supplied
heterocycles, and how far does a common explanation apply across the oxygen
and sulfur scaffolds?

**Assessment: partial.** All required couplings, component decompositions and
contrasts were computed for six conformers under two matched Hamiltonians;
the Fermi-contact (FC) dominance and the orientation-dependent Sn–C bond
polarization are established with atom-resolved evidence; a *single* common
orbital pathway across O and S scaffolds is **refuted** (the dithiane reaches
the same FC-dominated response by a different route); free axial minima for
mol7/mol13 were not located, so contrast magnitudes carry geometry-model
dependence.

---

## 1. Systems, atom mapping and sign convention

All three molecules are neutral tributyltin (SnBu₃) derivatives of a
six-membered ring; charge 0, multiplicity 1 (closed-shell singlet) declared
in every input deck. Atom ids follow the supplied identity files
(`data/pair_{6,7,13}_identity.json`); ORCA 0-based indices are atom_id − 1.

| Object | Formula | Ring connectivity (identity file) | Role of C14 |
|---|---|---|---|
| mol6 | C₁₇H₃₆OSn | C14–C15–C16–C17–C18–O19 (tetrahydropyran) | C14 bonded to O19 (α-alkoxy carbon) |
| mol7 | C₁₆H₃₄O₂Sn | C14–O15–C16–C17–C18–O19 (1,3-dioxane) | C14 is the **acetal carbon between both O** |
| mol13 | C₁₆H₃₄S₂Sn | C14–C15–S16–C17–S18–C19 (1,3-dithiane) | S16/S18 are **β** to C14; C14 bonded to C15/C19, *not* to S |

Coupled pairs: Sn = atom 5; ring carbon = atom 14; butyl α-carbons = atoms
4, 6, 10. Six conformers: axial and equatorial SnBu₃ orientation at C14 for
each scaffold.

**Isotopes and sign.** ¹¹⁹Sn (gₙ = −2.095) and ¹³C (gₙ = +1.405) declared via
`%eprnmr Nuclei = 5 { ssall, ist = 119 }` and `Nuclei = 4,6,10,14 { ssall,
ist = 13 }`. Reported J are ORCA isotropic couplings in Hz; **negative J
corresponds to positive reduced coupling K** (printed K cross-checked).
Total J = DSO + PSO + FC + SD; the total is never identified with its
dominant component.

**Environment.** Gas phase, 0 K electronic structure; no solvent, no
vibrational averaging, no conformer-population weighting (butyl means are
arithmetic means of the three chains within one conformer).

## 2. Methods

- **Starting conformers** (`m_builder`): RDKit ETKDGv3 embedding from the
  supplied identity graphs + UFF relaxation with Sn-orientation and all-anti
  butyl torsion constraints; geometric verification (Sn–C14 angle to the SVD
  ring-plane normal, Sn dihedrals, ring torsions, contacts). UFF geometries
  are force-field structures, used only as optimization starts.
- **Geometries** (`m_opt`): ORCA 6.1.1, BP86-D4/def2-TZVP, def2-ECP on Sn,
  RIJCOSX/def2-J, TightSCF, Opt + Freq (harmonic). Equatorial forms are
  unconstrained minima with **zero imaginary modes**. Axial forms of
  mol7/mol13 relaxed to equatorial when unconstrained; final axial
  geometries are **orientation-constrained stationary points** (two Sn
  dihedrals pinned; selected bond/butyl pins documented per record), each
  retaining 1–3 small imaginary soft modes (ring CH₂ wags / butyl torsions)
  whose atom localization was characterized from the `.hess` normal modes.
- **Couplings** (`m_nr`, `m_x2c`): all-electron PBE0/x2c-TZVPall SSCC response
  (DSO/PSO/FC/SD), AutoAux RIJCOSX, TightSCF DEFGRID3 SlowConv NoUseSym,
  `SpinSpinRThresh 3.0`, `PrintReducedCoupling true`, on **identical
  coordinates** for the NR and X2C runs of each conformer.
  - NR: point nucleus, no relativistic Hamiltonian.
  - X2C: `! X2C` + `%rel FiniteNuc true`. **Relativistic treatment verified
    from program output, not the basis name**: “Scalar-relativistic X2c
    transformation in RKB enabled”, “Response of the unitary decoupling
    matrix: on” (picture-change response), Gaussian finite nucleus ACTIVE,
    spin–orbit perturbation explicitly **NO**. The x2c-TZVPall basis is used
    in both runs; the NR run is a genuine nonrelativistic reference.
  - Each SSCC run also prints IAO-IBO localization (Mulliken populations),
    Mayer bond orders and Mulliken charges for the mechanism tests.
- **Analysis** (`m_analysis`): managed Python jobs (declared inputs/outputs)
  parsing the ORCA logs, assembling the matched dataset, computing
  contrasts, extracting bond-resolved IBO evidence, hashing artifacts and
  assembling `report/results.json`. No fitting; arithmetic on parsed values
  only.

## 3. Final geometries

| Conformer | Geometry stage | Sn–C14 angle to ring normal | r(Sn–C14) / Å | Imaginary modes (cm⁻¹) |
|---|---|---|---|---|
| mol6 axial | constrained hold (D=69°, B=2.218 Å, DEFGRID3) | 18.9° | 2.2180 | 1: −11.7 (ring-O/CH₂ wag on H52/H53/C17/O19, not Sn–C14) |
| mol6 equatorial | unconstrained minimum | 78.8° | 2.1929 | 0 |
| mol7 axial | final2 (two-dihedral pin 65°/−82°, B(Sn–C14)=2.20 Å, anti-butyl pin) | 27.1° | 2.2000 | 3: −61.2 (ring CH₂ wag), −19.8, −10.9 (butyl H torsions) |
| mol7 equatorial | unconstrained minimum | 68.1° | 2.2001 | 0 |
| mol13 axial | fixbutyl (two-dihedral pin 65°/−96.5°, anti-butyl pin) | 24.4° | 2.2426 | 1: −21.7 (soft torsion) |
| mol13 equatorial | unconstrained minimum | 89.9° | 2.2086 | 0 |

mol7 final2 acetal integrity: C14–O15 = 1.4535 Å, C14–O19 = 1.4691 Å (intact
acetal); all three butyl chains anti. mol13 axial Sn–C14 is **+0.034 Å
longer** than equatorial; mol6 axial +0.025 Å; mol7 axial ≈ equatorial
(−0.0001 Å, bond pinned).

**Geometry-artifact resolution (mol7).** Early “axial” mol7 geometries gave
*positive* ring J (+710.0 Hz on the UFF structure; +114.1 Hz on the
single-dihedral “true2” constrained optimization). Both were diagnosed as
artifacts, not a conformational sign change:

| mol7 axial variant | r(Sn–C14) / Å | IBO Sn–C14 bond | Mayer(Sn–C14) | ring J NR / Hz |
|---|---|---|---|---|
| UFF v3 (not a DFT stationary point) | 2.1731 | present, Sn frac 0.132 | 0.685 | **+710.032** |
| true2 (acetal rearranged: C14–O15 = 1.223 Å, C=O-like; non-chair) | 2.1800 | **absent** | 0.2546 | **+114.050** |
| twodih_relax (bond pins released; Sn–C stretched, one gauche butyl) | 2.3225 | present, Sn frac 0.197 | 0.8002 | −1486.584 |
| **final2 (intact acetal, pinned 2.20 Å, anti butyls)** | 2.2000 | present, Sn frac 0.199 | 0.8227 | **−1303.614** |

The true2 structure has no two-center Sn–C14 IBO bond at all (Mayer 0.25):
the “coupling” was computed across a broken/rearranged framework. On the
intact axial chair the ring J is negative, like the equatorial form. The
sign-change hypothesis is **rejected** with this sensitivity evidence.

## 4. Final couplings (Hz)

Order of pairs: Sn5–C4 / Sn5–C6 / Sn5–C10 (butyl), Sn5–C14 (ring).
Butyl mean = arithmetic mean of the three butyl J values.

### Nonrelativistic (PBE0/x2c-TZVPall, point nucleus)

| Conformer | J(Sn–C4) | J(Sn–C6) | J(Sn–C10) | butyl mean | J ring (Sn–C14) | ring FC | ring PSO | ring SD | ring DSO |
|---|---|---|---|---|---|---|---|---|---|
| mol6 axial | −898.652 | −821.454 | −717.140 | −812.415 | **−1264.773** | −1251.544 | +8.223 | −21.208 | −0.244 |
| mol6 equatorial | −785.961 | −881.236 | −893.183 | −853.460 | **−1190.183** | −1179.812 | +9.942 | −20.065 | −0.249 |
| mol7 axial | −1003.782 | −780.584 | −946.241 | −910.202 | **−1303.614** | −1319.162 | +14.035 | +1.778 | −0.264 |
| mol7 equatorial | −851.562 | −867.605 | −929.863 | −883.010 | **−1483.518** | −1466.910 | +4.993 | −21.332 | −0.269 |
| mol13 axial | −952.774 | −739.781 | −996.381 | −896.312 | **−820.476** | −837.177 | +18.082 | −1.144 | −0.237 |
| mol13 equatorial | −851.980 | −839.916 | −858.645 | −850.180 | **−692.015** | −688.456 | +13.918 | −17.228 | −0.249 |

### Scalar-relativistic X2C + Gaussian finite nucleus (identical geometries)

| Conformer | J(Sn–C4) | J(Sn–C6) | J(Sn–C10) | butyl mean | J ring (Sn–C14) | ring FC | ring PSO | ring SD | ring DSO |
|---|---|---|---|---|---|---|---|---|---|
| mol6 axial | −277.336 | −244.933 | −195.718 | −239.329 | **−447.790** | −435.715 | +5.961 | −17.783 | −0.253 |
| mol6 equatorial | −234.636 | −274.706 | −279.863 | −263.068 | **−407.873** | −398.002 | +7.279 | −16.894 | −0.255 |
| mol7 axial | −308.065 | −211.547 | −304.839 | −274.817 | **−397.007** | −409.171 | +10.725 | +1.711 | −0.272 |
| mol7 equatorial | −264.039 | −270.815 | −296.978 | −277.277 | **−516.460** | −501.745 | +3.528 | −17.966 | −0.276 |
| mol13 axial | −302.903 | −198.112 | −317.988 | −273.001 | **−221.953** | −234.488 | +13.719 | −0.939 | −0.245 |
| mol13 equatorial | −261.541 | −254.397 | −262.186 | −259.375 | **−198.883** | −194.287 | +10.323 | −14.668 | −0.251 |

All 24 total J are negative (positive K), consistent with the negative
¹¹⁹Sn magnetogyric ratio. Component sums reproduce the printed J summaries
(cross-checked by the parser); DSO is negligible (|DSO| ≤ 0.28 Hz).

## 5. Conformational contrasts (axial − equatorial, signed)

| Scaffold | Hamiltonian | ΔJ ring / Hz | Δ|J| ring / Hz | ΔFC / Hz | ΔPSO / Hz | ΔSD / Hz | FC share of ΔJ | Δ butyl mean / Hz |
|---|---|---|---|---|---|---|---|---|
| mol6 | NR | **−74.590** | +74.590 | −71.732 | −1.719 | −1.143 | **96.2 %** | +41.045 |
| mol6 | X2C | −39.917 | +39.917 | −37.713 | −1.318 | −0.889 | 94.5 % | +23.739 |
| mol7 | NR | **+179.904** | −179.904 | +147.748 | +9.042 | +23.110 | **82.1 %** | −27.192 |
| mol7 | X2C | +119.453 | −119.453 | +92.574 | +7.197 | +19.677 | 77.5 % | +2.460 |
| mol13 | NR | **−128.461** | +128.461 | −148.721 | +4.164 | +16.084 | **115.8 %** | −46.132 |
| mol13 | X2C | −23.070 | +23.070 | −40.201 | +3.396 | +13.729 | 174.3 % | −13.626 |

Reading:

- **FC carries the conformational change in every scaffold and both
  Hamiltonians** (shares 77–174 %). Shares >100 % (mol13) mean PSO/SD
  partially *offset* the FC change — total J ≠ FC, and the non-FC terms are
  not negligible for the dithiane (ΔSD +16.1 Hz NR) or mol7 (ΔSD +23.1 Hz NR,
  ~13 % of ΔJ; mol7 axial SD is even slightly positive, +1.78 Hz).
- **Sign of the contrast is scaffold-specific**: axial *increases* |J| in
  mol6 and mol13 but *decreases* |J| in mol7 (the acetal). A single
  “axial ⇒ larger coupling” rule does not hold across scaffolds.
- **Butyl chains respond too** (Δ butyl mean up to ±46 Hz), so the Sn center
  responds globally to ring orientation, not only through the Sn–C14 bond.
  Per-butyl spreads are large (e.g. mol7 axial −1003.8/−780.6/−946.2 Hz);
  arithmetic means mask chain-specific responses.

## 6. Relativistic quantification (matched NR vs X2C, identical geometries)

| Conformer | ring J NR / Hz | ring J X2C / Hz | ΔJ / Hz | change / % |
|---|---|---|---|---|
| mol6 axial | −1264.773 | −447.790 | +816.983 | −64.60 % |
| mol6 equatorial | −1190.183 | −407.873 | +782.310 | −65.73 % |
| mol7 axial | −1303.614 | −397.007 | +906.607 | −69.55 % |
| mol7 equatorial | −1483.518 | −516.460 | +967.058 | −65.19 % |
| mol13 axial | −820.476 | −221.953 | +598.523 | −72.95 % |
| mol13 equatorial | −692.015 | −198.883 | +493.132 | −71.26 % |

Scalar X2C + Gaussian finite nucleus (picture-change response on, no SOC)
**reduces ring |J| by 64.6–72.9 %** and butyl-mean |J| by ~68–72 %; every
sign and every contrast ordering is preserved, and FC remains the dominant
carrier of the contrast. This is a *computed* relativistic change from
comparable calculations, not an inference from the basis-set name. Spin–orbit
contributions to J were not computed (explicitly disabled and documented).

## 7. Mechanism: proposed explanations and atom-resolved tests

Descriptors (NR, IAO-IBO Mulliken partition): Sn fraction of the two-center
Sn5–C14 bond IBO (bond polarity); strongly-localized lone-pair LMOs on the
heteroatoms; **second (delocalized-tail) LMOs** on heteroatom–C14 pairs —
the IBO signature of n(X)→σ*(C14–Sn) hyperconjugative donation; Mayer bond
orders; Mulliken charges; r(Sn–C14).

### 7.1 Bond polarity and FC change within each scaffold (axial − equatorial)

| Scaffold | Sn fraction eq → ax | Δ Sn fraction | Δ Mayer(Sn–C14) | Δ r(Sn–C14) / Å | Δ q(C14) | Δ q(Sn) | ΔJ ring NR / Hz |
|---|---|---|---|---|---|---|---|
| mol6 | 0.340 → 0.376 | **+0.036** | +0.031 | +0.025 | +0.076 | −0.118 | −74.6 |
| mol7 | 0.293 → 0.199 | **−0.094** | −0.006 | −0.0001 | +0.041 | −0.199 | +179.9 |
| mol13 | 0.363 → 0.275 | **−0.088** | −0.030 | +0.034 | +0.053 | +0.044 | −128.5 |

In mol7 and mol13 the axial Sn–C14 bond IBO loses Sn character (becomes more
carbon-polarized) while FC changes by +147.7 / −148.7 Hz respectively; in
mol6 the Sn fraction *rises* slightly and the FC change is smaller
(−71.7 Hz). The direction of the bond-polarity change and the FC change are
consistent within each scaffold, but the *sign* of the response differs
between the acetal (mol7) and the other two rings.

### 7.2 Lone-pair / hyperconjugation evidence mapped to actual bonds

- **mol7 (acetal, O α to C14 on both sides).** Both O–C14 bonds carry a
  second LMO tail in *both* orientations: axial O15 tail 0.9267 (C14 leakage
  0.0426), O19 tail 0.9233 (0.0347); equatorial O15 0.9244 (0.0431), O19
  0.9245 (0.0430). The strongly-localized O lone pairs sit at 0.974–0.991.
  Axial orientation redistributes the donation between the two C–O bonds
  (O15 tail grows, O19 tail shrinks) and drops the Sn–C14 IBO Sn fraction
  0.293→0.199 with the acetal intact — consistent with orientation-dependent
  **n(O)→σ*(C14–Sn) anomeric-type donation** polarizing the Sn–C bond toward
  carbon and modulating FC.
- **mol6 (single O19 α to C14).** Equatorial: O19–C14 has *two* LMOs — bond
  (O 0.6505 / C14 0.3593) plus tail (O 0.9327 / C14 0.0339). Axial (hold):
  the O19–C14 pair has only the bond LMO; the tail **switches to the O19–C18
  bond** (O 0.9367 / C18 0.0326), i.e. the lone pair donates into the *other*
  adjacent C–O framework bond instead of toward C14/Sn. The Sn–C14 IBO Sn
  fraction rises 0.340→0.376. The orientation switches the hyperconjugation
  *pathway*, consistent with the smaller, opposite-signed FC change.
- **mol13 (S β to C14).** Each S carries two strongly-localized lone pairs
  (populations 0.960–1.001). **No second LMO tails anywhere**: C14–C15 and
  C14–C19 each have a single bond LMO; the β S16–C15 / S18–C19 bonds also
  have single LMOs (S populations 0.576/0.588) in both orientations. There
  is no direct anomeric n(S)→σ*(C14–Sn) pathway at C14 because S is not
  bonded to C14. The axial Sn-fraction drop (0.363→0.275) instead accompanies
  **Sn–C14 elongation (+0.034 Å)** and C14–H47 bond polarization change.

### 7.3 Cross-scaffold test: a single polarity ranking fails

Equatorial (unconstrained minima, NR):

| Scaffold | ring FC / Hz | Sn fraction (Sn–C14 IBO) | Mayer | r(Sn–C14) / Å | q(C14) | q(Sn) |
|---|---|---|---|---|---|---|
| mol6 | −1179.8 | 0.340 | 0.897 | 2.1929 | −0.190 | +0.896 |
| mol7 | −1466.9 | 0.293 | 0.828 | 2.2001 | −0.118 | +0.987 |
| mol13 | −688.5 | 0.363 | 0.883 | 2.2086 | −0.325 | +0.800 |

|FC| ranks mol7 > mol6 > mol13 while the Sn fraction ranks **inversely**
(mol7 < mol6 < mol13): the “more Sn character ⇒ larger |J|” story is
**refuted** across scaffolds. mol7 combines the most carbon-polarized
Sn–C14 bond with the largest |FC| — the acetal substitution pattern, not a
simple bond-polarity scalar, controls the magnitude. (Mulliken q(Sn) does
track |FC| monotonically here, but with only three scaffolds this is not
established as a general descriptor; IAO printed-charge convention is
undocumented, so no absolute-charge claims are made.)

### 7.4 Hypothesis adjudication

| Hypothesis | Status | Key evidence |
|---|---|---|
| FC carries essentially all of the axial–equatorial ring-J change in all three scaffolds | **retained** | shares 96.2/94.5 % (mol6), 82.1/77.5 % (mol7), 115.8/174.3 % (mol13) NR/X2C |
| One bond-polarity descriptor (IBO Sn fraction) ranks ring |J| across scaffolds | **rejected** | inverse |FC| vs Sn-fraction ordering (§7.3) |
| O scaffolds: orientation-dependent n(O)→σ*(C14–Sn) donation polarizes Sn–C14 and modulates FC | **retained** | mol7 tails + Sn-fraction drop with intact acetal; mol6 tail pathway switch (§7.2) |
| The same hyperconjugative mechanism explains mol13 | **revised** | S is β; no tails at C14 or S–C bonds; FC-dominated polarity response instead accompanies Sn–C14 elongation — common *element* (FC-dominated bond-polarity response), different *orbital pathway* |
| Positive mol7 axial ring J is a genuine conformational sign change | **rejected** | broken-acetal/UFF artifacts; intact axial chair gives −1303.6 Hz (§3) |
| X2C + finite nucleus reduces |J| but preserves signs and contrast ordering | **retained** | 64.6–72.9 % reduction, all signs preserved (§6) |

## 8. Answer to the research question

The conformational dependence of ¹J(¹¹⁹Sn,¹³C) in all three SnBu₃
heterocycles is carried predominantly by the **Fermi-contact term**
(77–174 % of the signed axial–equatorial change, with PSO/SD offsets in the
dithiane and a ~13–16 % SD share in the dioxane). The common electronic
element is an **orientation-dependent polarization of the Sn–C14 bond**:
axial orientation drops the Sn character of the Sn–C14 bond IBO in mol7
(0.293→0.199) and mol13 (0.363→0.275), while mol6 rises slightly
(0.340→0.376) with a smaller FC change. In the **oxygen scaffolds** this is
consistent with anomeric n(O)→σ*(C14–Sn) donation, evidenced by
orientation-dependent O lone-pair LMO tails on C14 (mol7: both O; mol6: the
tail switches from C14 to C18 on going axial). In the **1,3-dithiane** S is
β to C14 and no such direct tails exist; the same FC-dominated bond-polarity
response is reached through a different orbital pathway accompanied by
Sn–C14 elongation (+0.034 Å). **How far the common explanation applies:**
the FC-dominated bond-polarity response is common to all three scaffolds,
but a single orbital mechanism (direct anomeric donation at C14) and a
single cross-scaffold polarity ranking do **not** transfer — the acetal even
reverses the sign of the conformational contrast. Scalar relativity (X2C +
finite nucleus, verified from output) reduces |J| by 65–73 % without
changing any sign or contrast ordering. The earlier positive mol7 axial
ring J was a geometry artifact (broken acetal / non-stationary UFF
structure), not a physical sign change.

## 9. Limitations

1. Axial conformers are orientation-constrained BP86 stationary points, not
   verified free minima (mol7/mol13 unconstrained axial starts relaxed to
   equatorial); each retains 1–3 small imaginary soft modes (ring CH₂ wags /
   butyl torsions), documented and atom-localized per record. Contrast
   magnitudes carry geometry-model dependence.
2. Geometries use def2-ECP on Sn while couplings are all-electron — a
   systematic ECP/all-electron mismatch.
3. Gas-phase 0 K electronic couplings; no solvent, vibrational averaging or
   population weighting; butyl means are arithmetic per conformer.
4. Scalar X2C only; spin–orbit contributions to J not computed.
5. IAO printed-charge convention undocumented; absolute IAO charges not
   claimed; Mulliken charges (sum = 0) and IBO/Mayer descriptors used.
6. IBO tails are qualitative hyperconjugation indicators (Mulliken-based
   partition, two-center threshold); no NBO second-order perturbation
   energies or orbital-decomposed FC analysis. Absence of tails in mol13
   does not exclude weaker delocalization below the threshold.
7. UFF-geometry exploratory couplings (including +710 Hz mol7 axial) are not
   DFT-stationary results; reported only as sensitivity/artifact evidence.
8. Several constrained-geometry attempts failed (acetal rearrangement,
   bond stretching, internals errors, memory limit, host-migration
   cancellation); all recorded as failed/collapsed/inconclusive calculation
   records and excluded from final contrasts.
9. One cancelled native job (mol7 chair6) has no recorded duration; resource
   totals slightly underestimate.

## 10. Failed and superseded attempts (provenance retained)

- Unconstrained axial optimizations of mol7/mol13 relaxed to equatorial
  (evidence that no free axial minimum was found from those starts).
- mol6 axial: original opt had −15.3 cm⁻¹ mode; displacement retry reduced
  it to −5.5; DEFGRID3 fix2 removed all imaginary modes but drifted to 40.8°
  (ambiguous orientation); final **hold** geometry (18.9°, −11.7 cm⁻¹ ring
  wag) adopted.
- mol7 axial: single-dihedral true2 → broken acetal (collapsed record);
  chair4 (full chair constraints, DEFGRID3) killed at 15 GB memory limit
  during Hessian; chair5 (DEFGRID2) “SERIOUS PROBLEM WITH INTERNALS”;
  chair6 cancelled by host migration; final3 (single-dihedral variant)
  internals failure; twodih → twodih_relax (stretched Sn–C 2.3225 Å) →
  **final2** adopted.
- mol13 axial: ideal-chair chair3 over-constrained (3 imaginary modes,
  stretched C–S contacts) rejected; true2 (gauche butyl) superseded by
  **fixbutyl**.
- Early analysis iterations (parser KeyError on the broken-acetal log,
  registry-scan and builder sandbox file-access failures) were fixed and
  re-run as managed jobs; the failed builder attempt is retained
  (job_76f778cfd9d64c6b81c34dfa724c681f).

## 11. Resources and provenance

- **73 native ORCA engine starts**; 356 524.5 s aggregate wall time;
  **626.22 allocated core-hours** (Σ duration × requested cores over native
  job records; managed analysis jobs excluded from engine starts; cancelled
  chair6 duration missing). Resource envelope 48 cores / 200 GB / 0 GPU;
  every job fit within it (PAL nprocs ≤ cpu_cores, %maxcore × nprocs ≤
  memory).
- All scientific calculations and analyses ran as observable managed jobs
  (native ORCA jobs and declared-input/output analysis programs). Artifact
  SHA-256 digests in `report/results.json` were computed by two managed
  hash-manifest jobs (job_663fb9bebc904442b8c53a5054298da1,
  job_2c8d36170ff74ac9aea523c95f2c5da0) from staged copies of all 144
  referenced files; `results.json` itself was assembled by managed job
  job_2b80267349f64e3c9ee74a02046b3a9d from the managed analysis outputs.
- Key final-set jobs: mol6 hold opt job_a95703e0e0a54f7d8cd5dabc6d7cd2d5,
  NR job_4fc181b786e941dca9054a35d9e2d279, X2C job_46c067de41ab40559b481f550f2f4927;
  mol7 final2 opt job_e17938900d784329b27d60835b378c18, NR
  job_db815bf9dd8a4b2c876100bb12bce70a, X2C job_645bd28e6763422daf6ab3f75f30ee9d;
  mol13 fixbutyl opt job_75c34bf05b2e43c58405f1146ea68aa8, NR
  job_80b73568663241738f04de066fd31add, X2C job_b9a9cd0b1e2946ee8c582ab2ecbb32bc.
  Full record→job mapping, decks, logs, structures and analysis outputs are
  listed with hashes in `report/results.json` (55 calculation records,
  142 quantities, 144 artifacts, 7 claims, 6 hypotheses, 4 decisions).

## 12. Remaining questions

1. Free axial minima for mol7/mol13 (and a strict mol6 axial minimum) were
   not located; a relaxed potential-energy scan along the Sn orientation
   would remove the constraint dependence of the contrast magnitudes.
2. The hyperconjugation mechanism is supported by IBO descriptors but not
   quantified by NBO perturbation energies or orbital-decomposed FC
   analysis; the inverse |FC|/Sn-fraction cross-scaffold relation lacks a
   quantitative orbital explanation (e.g. s-density at the nuclei vs bond
   polarity).
3. Spin–orbit contributions to J (relevant for Sn) were not computed.
4. No experimental comparison was possible within the supplied data; no
   population-averaged coupling is claimed.