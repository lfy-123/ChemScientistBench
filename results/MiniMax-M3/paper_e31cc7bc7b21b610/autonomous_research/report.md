# What accounts for the short Ir–Ir contact in the Hap dimer, and how do the metal–ligand environment and the relative arrangement of the two coordination units constrain that account?

**Model.** `Ir2_Hap4`, C24H20Ir2N4O4 (54 atoms), neutral singlet, gas phase — the reduced Hap model supplied with the task (atom numbering as supplied: Ir1 = 1, Ir2 = 2; arm 1 = O3/N4, arm 2 = O15/N16 on Ir1; arm 3 = O27/N28, arm 4 = O39/N40 on Ir2; H51–H54 are the NH protons). Per `data/Hap_core_identity.json` this representation **lacks the full Egan straps and the tert-butyl substituents**, so it is a reduced stand-in for the real compound and its quantitative representativeness is not established here.

**Electronic structure of the model.** Each Ir is chelated by two *independent* N,O-bidentate arms, so each metal's N2O2 donor set comes from two separate coordination units' worth of arms. The relative twist of the two Ir(N,O)2 units about the Ir–Ir axis is therefore a genuine, finite, testable degree of freedom — not an internal ring parameter.

**Methods.** xTB 6.7.1 (GFN2) screening of 16 trial arrangements; ORCA 6.1.1 with BP86-D4 (DFTD4 V3.4.0, EEQ charges), def2-TZVP (A1) and def2-SVP (A2/A3/B-series), def2-ECP for Ir (60 core electrons, lmax=3), RI-J, RHF reference, charge 0 / multiplicity 1 (NEL 258). EDA-NOCV with the two coordination units as **doublet** fragments (each unit has 17 + 2 × 56 = 129 valence electrons, an odd count, so a closed-shell fragment description is impossible), antiferromagnetically coupled. Critic2 1.2.1081 QTAIM on the exported SCF densities. **Hessians:** ORCA 6.1.1 computes the Hessian *analytically* for a DFT `Freq` job — every log carries `SCF Hessian … YES` and an `SCF HESSIAN` block, and no `NumFreq` keyword appears in any deck — so every frequency, imaginary-mode count and Hessian used below is an **analytic SCF Hessian**.

---

## 1. A supported stable structure and the associated metal–ligand environment

Two independent unconstrained DFT optimisations from different xTB basins converge to the **same crossed arrangement** and both are genuine minima (analytic SCF Hessian, **zero imaginary modes**):

| structure | method | E (Eh) | d(Ir–Ir) / Å | twist (O3–Ir1–Ir2–O27) | imag. modes | lowest real freq / cm⁻¹ | Mayer Ir–Ir | HOMO–LUMO gap / eV |
|---|---|---|---|---|---|---|---|---|
| **A1** | BP86/def2-TZVP/D4 | −1656.452809379447 | **2.4744** | 90.00° | 0 | 12.71 | 0.9432 | 1.2974 |
| **A3** | BP86/def2-SVP/D4 | −1654.848626418012 | **2.4936** | 89.72° | 0 | 12.16 | 0.8238 | 1.2910 |
| A2 (eclipsed) | BP86/def2-SVP/D4 | −1654.834909697776 | 2.6542 | ≈ 0° | **2** (−44.27, −33.94) | — | 0.6059 | 0.1360 |

A2 is a **first-order saddle**, not a stable conformer, and is not interpreted as one.

**Counting the modes.** ORCA prints 162 modes for a 54-atom molecule but counts only **156** of them as vibrations (`The first frequency considered to be a vibration is 6`, `The total number of vibrations considered is 156` for A1, A3 and the constrained points; 154 for A2, which has two imaginary modes). The six excluded modes are the external translations and rotations. Every imaginary-mode count quoted in this report is a count over that vibrational set.

**No global minimum is claimed.** Only two basins were located, each from a single xTB start; a finite search cannot exclude a lower structure.

**The metal–ligand environment** (A1; Ir2 is symmetry-equivalent): a distorted square-planar N2O2 set with the two O donors approximately *trans* (O3–Ir1–O15 = 170.84°), the two N donors approximately *trans* (N4–Ir1–N16 = 166.75°), cis angles 80.43° / 98.51° / 98.50° / 80.43°, short **Ir–O = 2.0093 Å** and **Ir–N = 1.9456 Å**. The donor set is close to but not exactly planar (least-squares plane RMS deviation 0.0821 Å, maximum 0.1539 Å; improper dihedral O3–Ir1–N16–O15 = −170.79°). The **Ir–Ir axis lies in both donor planes** (axis-to-plane angle 0.0°), so each metal presents an open donor face towards its partner. The metal–ligand bonds are themselves strongly covalent (Mayer Ir–N 0.886, Ir–O 0.669).

**Thermochemistry** (298.15 K, RRHO, C1, σ = 1, ideal-gas molecular standard state; electronic and thermal quantities stated separately). A1: electronic −1656.45280938 Eh; ZPE 0.39208687 Eh; thermal vibrational 0.02645899, rotational 0.00141627, translational 0.00141627 Eh; H = −1656.03048677 Eh; S = 0.08552889 Eh/K; **G = −1656.11601566 Eh**. A3: electronic −1654.84862642 Eh; ZPE 0.39439319 Eh; H = −1654.42423194 Eh; S = 0.08515417 Eh/K; **G = −1654.50938611 Eh**.

---

## 2. The bonding account: occupied **and** unoccupied, metals **and** ligands

The metal–metal interaction is a **balance of opposing terms**, not a single strong bond.

### 2.1 Energy decomposition (EDA-NOCV, crossed 90° arrangement)

| ETS term | kcal/mol |
|---|---|
| Bond Energy | **−59.82** |
| Orbital Energy | −162.36 |
| Electrostatic Energy | −65.29 |
| Pauli Energy | **+284.28** |
| ΔE⁰(XC) | −89.01 |
| Δ Dispersion | −27.44 |

The covalent (orbital) term of −162 kcal/mol is opposed by a Pauli repulsion of +284 kcal/mol; the net is a small residual of much larger terms, and electrostatic and dispersion contribute as well. The sum reproduces the printed Bond Energy to 5 × 10⁻⁷ Eh.

### 2.2 NOCV channels — the attraction is distributed, and the unoccupied sector matters

| channel | \|e\| | DE_k (α) | DE_k (β) | DT_k | DV_k |
|---|---|---|---|---|---|
| 1 | 1.0000000000 | −58.83 | −58.82 | −77.58 | +18.75 |
| 2 | 0.1012307593 | −14.34 | −14.34 | +10.96 | −25.30 |
| 3 | 0.2886612963 | −3.41 | −3.41 | −59.61 | +56.19 |
| **sum over all channels** | | **−81.18** | **−81.18** | **−361.31** | **+280.13** |

One channel dominates (73 % of the summed DE_k), but the remainder is not negligible, and the large positive DV_k sum shows the deformation cost cancelling much of the attraction. **Both EDA logs carry "Warning: At least one of the NOCV eigenvalues is too large"** — the individual channel eigenvalues are therefore not quantitatively reliable, although the summed DE_k values and the ETS terms are.

**Unoccupied contributions.** The frontier analysis at the crossed geometry (C3) shows:

* the HOMO pair (MO 127/128, −4.9225 eV) is **81.7 %/18.3 %** mixed between the two units, with **44.4 % Ir1 against 1.4 % Ir2** and 15.7 %/5.2 % donor content — strongly asymmetric, not a symmetric two-centre metal–metal bond;
* the LUMO pair (MO 130/131, −3.5620 eV) is 92 %/8 % mixed, 26.3 %/5.5 % Ir, 34.2 %/1.2 % donor;
* the **largest inter-unit fragment overlap of any frontier orbital (−0.21)** belongs to the **unoccupied** MO 129 at −3.6191 eV, an even 50/50 MO with 29.1 % Ir in each unit. An occupied-only picture is therefore incomplete.

### 2.3 Both metals and ligands participate — but with no charge or spin transfer

* **Loewdin inter-fragment bond order** 2.533 at 90° (2.332/2.336/2.324 at 45°/132°/seesaw; 2.574 and 2.419 in the two EDA geometries).
* **Metal–ligand bonds inside each unit** are strongly covalent (Mayer Ir–N 0.886, Ir–O 0.669).
* **Mayer decomposition by fragment pair:** the printed list contains **exactly one inter-unit pair** (Ir–Ir, 0.9034 at 90°; 0.8458 at 132°), while 66 (64) intra-unit pairs sum to 67.9323 (67.8090) with a largest intra-unit value of 1.4981. **Essentially all bond order in the system is internal to the coordination units**; the metal–metal link is the only significant inter-unit term.
* **No charge transfer between units:** Mulliken fragment charges −4.3 × 10⁻⁵ / +4.3 × 10⁻⁵ at 90° (−0.037 / +0.037 at 132°); Mulliken fragment overlap charge −0.053277.
* **No spin polarisation:** fragment spin populations exactly 0.0 for both fragments; α and β frontier gaps identical (1.2541 eV at 90°, 0.7879 eV at 132°); spin-up and spin-down densities at the Ir-containing critical points equal to all digits (0.04684128985 a.u. for both at A3).

### 2.4 QTAIM: the density topology does *not* support a classical covalent metal–metal bond

| geometry | d(Ir–Ir) / Å | path | ρ / a.u. | ∇²ρ | ellipticity | G |
|---|---|---|---|---|---|---|
| **A3 (minimum)** | 2.4936 | **indirect: n55 → Ir1**, r1 1.2081, r2 1.2042, angle 151.14° | 0.0936825797 | **+0.1471830757** | 4.99 × 10⁻⁴ | 0.07149 |
| B1 (90°, constrained) | 2.55 | **direct Ir2–Ir1**, 0.8384/0.8384, 180.00° | 0.08454255468 | **+0.1231680177** | 4.42 × 10⁻⁶ | 0.05995 |
| B3 (eclipsed, constrained) | 2.55 | direct Ir2–Ir1, 1.1027/1.1033, 179.49° | 0.0855513766 | +0.1069407318 | **0.18375** | 0.05686 |

The **positive Laplacian** in all three cases means the density is locally *depleted* at the metal–metal point — the signature of a shared/dative-type closed-shell contact, not a strongly covalent, charge-accumulating bond. In the relaxed minimum there is **no direct Ir1–Ir2 bond path at all**: Ir2 appears in none of the 639 bond-path rows, the attractor-connectivity matrix has no n(2) column, and Ir2's valence shell is described instead by seven non-nuclear attractors sitting 0.4405–0.4427 Å from Ir2 and 2.687–2.756 Å from Ir1. Critical-point counts: A3 2395 (54 nucleus, 7 NNA, 639 bond, 1349 ring, 346 cage), B1 2403 (54, 9, 667, 1346, 327), B3 1733 (54, 5, 628, 910, 136).

**Why this matters for the scalar index.** The Mayer Ir–Ir value is 0.9432 (A1) and 0.8238 (A3) — below one, and it changes by 0.12 between basis sets for the same structure. A scalar bond index alone would suggest "nearly a single bond"; the density topology says the interaction is a shared, weakly charge-transferring, unpolarised contact.

---

## 3. A finite structural test of the relative orientation

The test holds **d(Ir–Ir) = 2.55 Å fixed** (`%geom Constraints { B 0 1 2.55 C }`; the doubly constrained runs add `{ D 2 0 1 26 C }` to freeze the twist) so that the energy difference between arrangements cannot be explained by a different bond length.

| arrangement | twist | E (Eh) | ΔE vs lowest / kcal·mol⁻¹ | Mayer Ir–Ir | gap / eV | closest inter-unit contact |
|---|---|---|---|---|---|---|
| **B1** (crossed) | 90.00° | −1654.847945180137 | 0.0123 | 0.7881 | 1.2684 | 2.8734 Å (N16···O39) |
| **B2** (separation only, crossed start) | 90.00° | −1654.847945179414 | 0.0123 | 0.7881 | 1.2681 | 2.8734 Å |
| **B6** (separation only, eclipsed start) | −90.0° | −1654.847964719507 | 0.0 | 0.7884 | 1.2685 | 2.8751 Å (O15···N40) |
| B4 | 47.98° | −1654.844620659144 | 2.0984 | 0.7150 | 0.8189 | 3.1027 Å (C18···O39) |
| B5 | 132.02° | −1654.844719408878 | 2.0365 | 0.7155 | 0.8194 | 3.1080 Å (O3···C42) |
| **B3** (eclipsed) | −0.003° | −1654.835100116173 | **8.0727** | 0.6824 | 0.2366 | 2.9261 Å (O3···O27) |

All six optimisations converged (B3 and B4 satisfy the energy-change, RMS-gradient, MAX-gradient and RMS-step criteria but *not* the MAX-step criterion — see §5). **Character of these points:** they are **constrained stationary points**, not minima of the full surface, and are not stable conformers. The twist-free runs (B2, B6) relax to the crossed arrangement from *both* the crossed and the eclipsed start, which independently confirms the crossed orientation is the attractive one along this coordinate. Their actual stationary character was established separately, by computing an analytic Hessian at each of the four orientation-test points and projecting the frozen coordinates out of it — see §3.1.

### 3.1 Stationary character of the constrained points (analytic Hessian at each point)

A converged constrained optimisation is not the same thing as a minimum of the constrained problem, so an analytic SCF Hessian was computed at each of the four orientation-test points. ORCA 6.1.1 ignores `%geom Constraints` in a `Freq`-only job, so the Hessians used here are the **full unconstrained Cartesian Hessians** at the constrained geometries, and the frozen coordinates are removed afterwards by projection. This was verified rather than assumed: for three small control systems (H₂ at 0.74 Å, H₂ at 1.20 Å and H₂O) run twice — once *with* a `%geom Constraints` block and once *without* — the two Hessians are **byte-identical** (maximum absolute difference 0.0 Eh/bohr²) and the printed frequency lists are identical. The four `HX` decks therefore carry no `%geom` block, and each produced the complete 162-mode Hessian at its geometry.

The reconstruction is validated on every structure: the `.hess` matrix is exactly symmetric (maximum asymmetry 0.0), complete (33 column blocks, fill fraction 1.0) and reproduces the frequencies ORCA printed to ≤ 1.95 × 10⁻⁴ cm⁻¹ (the rejected alternative convention — projecting the external directions in Cartesian coordinates *before* mass weighting — deviates by 0.05–6.07 cm⁻¹). The geometry in each `.hess` file agrees with that in the corresponding Freq log and optimisation log to 7.4 × 10⁻⁷ – 8.2 × 10⁻⁷ Å after centroid alignment, and the imaginary-mode count read from each ORCA log is reproduced exactly (A1 0, A2 2, A3 0, HX1 0, HX2 1, HX3 0, HX4 0).

| point | twist | frozen coordinates | imaginary modes, full space | imaginary modes, constrained space | lowest real freq, constrained / cm⁻¹ | constraint reaction | free-coordinate residual / Eh·bohr⁻¹ |
|---|---|---|---|---|---|---|---|
| **HX1** (B2, crossed) | 90.00° | d(Ir–Ir) | 0 | **0** | 9.0599 | 0.0249363 Eh·bohr⁻¹ (Ir–Ir); twist torque −3.36 × 10⁻⁶ Eh·rad⁻¹ | 6.554 × 10⁻⁴ |
| **HX2** (B3, eclipsed) | −0.003° | d(Ir–Ir) **and** twist | 1 (−12.0349) | **1 (−10.8314)** | 24.9700 | −0.0548276 Eh·bohr⁻¹ (Ir–Ir); 5.481 × 10⁻⁴ Eh·rad⁻¹ (twist) | 1.415 × 10⁻⁴ |
| HX3 (B4, half-turned) | 47.98° | d(Ir–Ir) and twist | 0 | **0** | 32.4524 | 0.0057189 Eh·bohr⁻¹ (Ir–Ir); −2.633 × 10⁻³ Eh·rad⁻¹ (twist) | 9.822 × 10⁻⁵ |
| HX4 (B5, half-turned) | 132.02° | d(Ir–Ir) and twist | 0 | **0** | 32.5137 | 0.0059334 Eh·bohr⁻¹ (Ir–Ir); 2.525 × 10⁻³ Eh·rad⁻¹ (twist) | 2.042 × 10⁻⁴ |

Two different quantities appear in that table and must not be conflated. The **constraint reaction** is the Lagrange-multiplier force along a frozen coordinate; it is non-zero *by design* and is not a measure of convergence — the corresponding ORCA gradient components (0.0125–0.0273 Eh/bohr⁻¹) are accounted for entirely by it. The **free-coordinate residual** is the part of the gradient the constraints do *not* explain, i.e. the residual force in the directions the optimisation was free to move; it is ≤ 6.6 × 10⁻⁴ Eh·bohr⁻¹ for all four points, so all four are genuinely converged in those directions.

**What this adds.** The crossed, 47.98° and 132.02° arrangements are **minima of their own constrained problems**: no imaginary mode survives the removal of the frozen coordinates. The eclipsed arrangement is not: it is a **saddle even with both its separation and its twist frozen**. Two consequences follow, and they pull in opposite directions.

* The stationary character alone does **not** single out the crossed arrangement — three of the four arrangements are minima of their constrained problems. The crossed preference is an energetic and electronic result (8.07 kcal/mol, Mayer index, gap, bond-path ellipticity, EDA terms), not a consequence of one arrangement being a minimum while the others are saddles.
* The eclipsed arrangement is the only one of the four that is unstable in a direction its constraints leave open, so it is the least defensible candidate for a second stable geometry of the complex.

**The nature of the eclipsed instability.** The single unstable mode of HX2 survives the projection of both frozen coordinates — it is orthogonal to them (cos² 9.86 × 10⁻²⁶ with the twist, 9.83 × 10⁻²⁷ with the Ir–Ir stretch) — and it is a **two-centre motion of the two metal atoms**: 37.53 % of its mass-weighted amplitude lies on the iridium atoms (Ir1 0.18862, Ir2 0.18668), the remainder distributed over the ligands. The same mode is −12.0349 cm⁻¹ in the full space. The destabilisation of the eclipsed arrangement is therefore *not* a rotation of one coordination unit against the other and *not* a change of the metal–metal distance: it is a distortion of the two metals against their ligand sets. The mode is soft (−10.83 cm⁻¹), so the direction is only weakly determined; this is a statement about the reduced model at this separation and is not a reaction coordinate or a transition state.

**What this does not say.** These are statements about the *constrained* problems at the imposed separation of 2.55 Å. Removing the frozen coordinates from the spectrum does not make the points stationary on the unconstrained surface, and none of these four points was located as a stationary point of that surface.

**How the orientation changes the bonding account** — every line of evidence moves together:

* **energy:** crossed 8.07 kcal/mol below eclipsed; 47.98° and 132.02° both ≈ 2.05 kcal/mol above (nearly symmetric penalty);
* **EDA:** orbital term −162.36 (90°) vs −154.98 (132.02°); summed NOCV DE_k −81.18 (α) vs −77.25 (α) / −77.72 (β); Mayer Ir–Ir 0.9034 vs 0.8458; Loewdin inter-unit 2.574 vs 2.419;
* **density topology:** crossed → a *direct* Ir1–Ir2 path with an essentially cylindrically symmetric cross-section (ellipticity 4.42 × 10⁻⁶); eclipsed → a strongly elliptical (three-centre-like) path (0.18375);
* **electronic robustness:** the frontier gap is ~2.5× larger in the crossed arrangement than in the half-turned ones and ~5× larger than in the eclipsed one;
* **structure:** the crossed arrangements make short **N···O contacts between the arms of the two units** (2.84–2.88 Å); the eclipsed one does not;
* **stationary character:** three of the four points are minima of their constrained problems and the eclipsed one is a saddle even there, with its instability located in an Ir-dominated two-centre motion (§3.1).

**Where total energy alone fails.** The xTB screen spans only 2.18 × 10⁻³ Eh across all 16 arrangements while the Ir–Ir Weber bond order varies by 0.12 (eclipsed 0.58 at d = 2.66 Å; crossed 0.68–0.70 at d = 2.55–2.59 Å); and the constrained energy ordering does not match the *magnitude* ordering of the Mayer index. Energy, scalar index, EDA channels and density topology have to be read together.

**One contaminated point.** The eclipsed single point C1 has an **inverted frontier ordering** (highest occupied MO at −3.8912 eV *above* the next MO at −4.4926 eV) and ORCA prints `Warning: op=0 Small HOMO/LUMO gap ( -0.100) - skipping pre-diagonalization` at log line 1009. Its electronic quantities (Mayer 0.9515, Loewdin 4.109) are therefore used only as a diagnostic and are excluded from the quantitative comparison.

---

## 4. Relation to the experimental observation

Experimental: **Ir–Ir = 2.5584(4) Å**, dimer reported **diamagnetic**.

* **Short contact — reproduced.** Calculated 2.4744 Å (A1) and 2.4936 Å (A3) against 2.5584(4) Å observed: the model is 0.065–0.084 Å *over*-short. The experimental value falls between the crossed minima and the eclipsed saddle (2.6542 Å, 0.096 Å too long). The origin of the over-shortening (straps/tert-butyl groups, the functional, or the crystal environment) was not separated.
* **Diamagnetism — reproduced.** The computed ground state is a closed-shell singlet: identical α/β frontier gaps, zero fragment spins, and identical spin-up/spin-down densities at the metal–metal critical points. The model reproduces the diamagnetism *without* needing an open-shell or spin–orbit treatment.
* **The qualitative inference the model supports:** the two coordination units are held together in a **crossed arrangement** by a **shared, charge-neutral, unpolarised metal–metal interaction**, with a **ligand-mediated contribution** (the short inter-unit N···O contacts and the strongly covalent metal–ligand bonds within each unit).
* **What the model does *not* determine:** a unique bond order, or a formal oxidation-state partition (Ir(I)/Ir(II), Ir(II)/Ir(II), …). `data/dimer_identity.json` explicitly states that the neutral ligand resonance drawing encodes connectivity only and that no localized oxidation partition or metal–metal bond order is to be assumed; the computations do not impose one either. The Mayer/Loewdin/Weber indices are scalar, method-dependent descriptors, not bond orders; the same structure gives 0.94 or 0.82 depending on basis set.

---

## 5. Limitations

1. **Reduced model.** No Egan straps, no tert-butyl substituents; quantitative representativeness not established.
2. **No global-minimum claim.** Two basins, one start each. A2 is a saddle; the B-series are constrained stationary points, not stable conformers.
3. **Relativity/SOC.** No explicit DKH/X2C or spin–orbit treatment in any deck or log; the relativistic treatment is the def2-ECP for Ir alone. The installation's own documentation notes ECPs are acceptable for geometry and energy but "may not be true for property calculations" — the property-based parts of the bonding account carry an unquantified error from this.
4. **EDA fragments are doublets by necessity** (129 valence electrons each); antiferromagnetic coupling is an assumption of the setup, not a result; both logs warn that at least one NOCV eigenvalue is too large.
5. **Critic2 truncation.** Only 200 of 1733–2403 critical points reported per run; the Ir–Ir point was located by matching the bond-path table. The adapter's `expected_topological_sum = 1` is a crystal criterion and `matches_expected_topological_sum = false` is meaningless for these molecular runs.
6. **C1 is contaminated** (inverted frontier, small-gap warning) and is excluded from quantitative electronic comparisons.
7. **The orientation test is finite:** four twist values at one separation plus two twist-free runs; no full orientational surface. The stationary character of the constrained points **is** now characterised — by reconstructing the analytic SCF Hessian at each point and projecting the frozen coordinates out of it — so whether each point is a minimum or a saddle of its own constrained problem is established; that status is a statement about the constrained problem only and says nothing about stability on the unconstrained surface, on which none of these points was located as a stationary point.
8. **Two constrained optimisations did not fully converge.** In the final ORCA geometry-convergence table the B3 (eclipsed) and B4 (47.98°) optimisations report `MAX step … NO` (0.0021396874 and 0.0011155755 against a threshold of 0.001), although the energy-change, RMS-gradient, MAX-gradient and RMS-step criteria are all met and ORCA signals convergence anyway ("The gradient convergence is overachieved with reasonable convergence on the displacements"). B1, B2, B5 and B6 meet every criterion. The B3 and B4 geometries therefore carry an unquantified residual in the final displacement, and the constrained-Hessian characterisation that uses them inherits that residual.
9. **Removing the frozen coordinates is a post-hoc projection.** Removing the six mass-weighted external directions and then the frozen bond and twist is a linear projection on a point at which those coordinates were held fixed; it does not re-optimise the remaining coordinates, so a mode that is only weakly curved along a frozen coordinate could in principle be mis-assigned (the constraint overlaps of every mode are reported so that the assignment is auditable). The reconstruction reproduces the printed ORCA frequencies to 1.95 × 10⁻⁴ cm⁻¹, and the control test that establishes that ORCA 6.1.1 ignores `%geom Constraints` in a `Freq`-only job was run on H₂ and H₂O at a minimal basis, not on the dimer.
10. **NBO was not possible** — the ORCA 6.1.1 tree here contains no `gennbo`/`nbo` executable — so no natural-orbital corroboration of the bonding account exists, and no NBO number is reported anywhere.
11. **Scalar indices vary with method** and are used as one line of evidence among several, never as a bond-order determination.
12. **Electronic and thermal quantities are separate**; thermochemistry uses standard RRHO with no scaling and no anharmonic correction, and is not validated against experiment.
13. **Method level.** BP86-D4 with a def2-ECP; the 8.07 kcal/mol constrained energy difference carries an unquantified method error.
14. **Coverage.** EDA at two twists (90°, 132.02°); QTAIM at three geometries (A3, B1, B3) — not across the whole series.
15. **Single-point values**, no statistical uncertainty, except where the two basis sets were compared explicitly and where the constrained series was compared within one method.

**Out of scope and not attempted:** full-Egan calculation, other spin states, explicit SOC, new ligands, optical spectra, a complete orientational surface, unique experimental bond-order determination.

---

## 6. Evidence and reproducibility

All numbers above come from managed jobs; the artifact list with SHA-256 for every file cited is in `report/results.json` (140 artifacts). Native inputs (`code/orca_decks/`, `code/eda_t090.inp`, `code/eda_t135.inp`, `code/hessian_decks/`, `code/smoke/`), native outputs (`code/logs/`, `code/hess/*.hess`, `outputs/execution_jobs/*/…/density.wfx`, Critic2 topology and stdout), analysis programs (`code/harvest_results.py`, `code/analyze_bonding_evidence.py`, `code/analyze_metal_ligand_environment.py`, `code/analyze_coordination_arrangement.py`, `code/analyze_constrained_hessian.py`, `code/build_artifact_manifest.py`, `code/build_artifact_manifest_v2.py`, `code/summarize_run_resources.py`, `code/summarize_run_resources_v2.py`, `code/assemble_results.py`) and derived tables (`structure_table.csv`, `electronic_table.csv`, `eda_table.csv`, `thermo_table.csv`, `qtaim_ir_ir_table.csv`, `qtaim_cp_counts.csv`, `mayer_fragment_decomp.csv`, `metal_ligand_environment_table.csv`, `coordination_unit_arrangement_table.csv`, `constrained_hessian_summary.json`, `constrained_hessian_table.csv`, `constrained_hessian_modes.csv`) are preserved at their original workspace paths. `report/results.json` itself was assembled by `code/assemble_results.py` (managed programmable-analysis job `job_15f8baf093b942b5b2186044309bcfb3`) from the previous result, the authored patch `code/results_patch.json` and the machine-generated artifact manifest (managed job `job_fc527060d7d74bd6b3db53994d92893f`, built by `code/build_artifact_manifest_v2.py` over the cited file list `code/artifact_list.txt` and the archive `code/cited_artifacts.tar`), so every artifact hash in it is taken from that manifest rather than typed by hand. Both authoring files are themselves cited as artifacts (A138, A139), which closes the provenance loop: the program that wrote the result and the patch it applied are part of the artifact list whose hashes it reports.

**Run accounting** (summed over the 115 managed job records; `outputs/execution_jobs/job_76aebbd87e204194bab24a22da258ae1/outputs/run_accounting.json`): 30 native-software jobs (27 success, 3 failed), 31 predefined-action jobs (25 success, 2 failed, 4 invalid requests), 54 programmable-analysis jobs (42 success, 12 failed), plus one 16-item xTB action batch (all success). Total wall time 54112.1 s; allocated 111.9636 core-hours; measured user+system CPU 102.7735 core-hours. The accounting covers every job that had reached a terminal state when the job status records were staged; the accounting job itself and the manifest/assembly bookkeeping jobs submitted after it are not included, so the totals are a lower bound on the work performed.

**Failed attempts, retained as evidence.** The first EDA attempt (`job_499e837c110d444aba2c35ef7964b08c`) used closed-shell fragment multiplicities and was rejected — *"multiplicity (1) is odd and number of electrons (129) is odd -> impossible"*, which is the direct evidence for the doublet-fragment choice. Two further attempts (`job_37eb936a2ff843a1932df01726d84b61`, `job_fa1e198da4564c948f87e1fbde0c370f`) placed the `%frag` block before the coordinate section — *"fragments (in COORDS) should come after the geometry input"*. All three were corrected; no failed job contributes a number to any conclusion above. An earlier version of `code/analyze_bonding_evidence.py` parsed zero bond-path rows because of a defect in its number-extraction regular expression; it was replaced by the corrected program cited here, and the superseded output is not used.

**Note on conventions.** The signed twist uses the praxeolitic convention and is implemented identically in `code/harvest_results.py` and `code/analyze_coordination_arrangement.py`; the two programs' twist values agree (A1 90.00, A2 −0.00, A3 89.72), as do their Ir–donor distances. The constrained-Hessian analysis removes the six external directions *after* mass weighting, the convention that reproduces the frequencies ORCA printed (deviation ≤ 1.95 × 10⁻⁴ cm⁻¹; the alternative, projecting before mass weighting, deviates by 0.05–6.07 cm⁻¹).
