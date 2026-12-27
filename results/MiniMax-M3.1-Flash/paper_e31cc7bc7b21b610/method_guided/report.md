# Structural and electronic account of the short Ir–Ir contact in the Hap dimer model

**Paper id:** `paper_e31cc7bc7b21b610`
**Model:** neutral singlet Ir₂(Hap)₄ (C₂₄H₂₀Ir₂N₄O₄, 54 atoms), gas phase
**Level:** ORCA 6.1.1, B3LYP-D4/def2-SVP (def2-SVP ECP for Ir), restricted closed-shell singlet, no explicit SOC, no solvent
**Reference for all differences:** the staggered candidate `phi090`
**Companion structured record:** `report/results.json`

---

## 1. Question, model identity and scope

The task asks what structural and electronic features account for the short Ir–Ir contact in the supplied dimer, and how the metal–ligand environment and the relative arrangement of the two coordination units constrain that account.

**System studied.** `data/Hap_core_identity.json` defines the complete neutral Hap model: two Ir centres, four *ortho*-quinone-imine arms, each metal bound by an N₂O₂ donor set (metal 1: O3 N4 O15 N16; metal 2: O27 N28 O39 N40). It deliberately fixes **no** oxidation partition and **no** Ir–Ir bond order; the formal C=O / C=N–H resonance drawing encodes connectivity only. Nothing in the supplied data fixes a geometry, so all structures below were built and computed here.

**Experimental comparison point only.** `data/problem_context.json` supplies a single-crystal X-ray Ir–Ir distance of **2.5584(4) Å** for the *full* Egan dimer (C₈₈H₁₀₄Ir₂N₄O₁₂, with straps and *tert*-butyl substituents) and reports that dimer to be diamagnetic. The Egan dimer was **not** calculated here; it is the observation to be interpreted.

**Out of scope, as stated in the task and therefore not attempted:** full-Egan calculations, other spin states, explicit spin–orbit coupling, new ligands, optical spectra, a complete orientational surface, and any unique experimental bond-order determination.

---

## 2. Computational route actually executed

| Stage | What was done | Retained evidence |
|---|---|---|
| Build | 54-atom geometries with the supplied connectivity at four prescribed inter-plane twists (0°, 45°, 90°, 135°), planar N₂O₂ pockets, trans N and trans O, identical atom ordering in all four | `code/build_initial_geometries.py`; `outputs/structures/hap_phi*.xyz` |
| Pre-screen | GFN2-xTB tight optimization + numerical Hessian (xtb 6.7.1) | `outputs/execution_jobs/job_42c1aea6bb7d40528dd40dc8ddbe98dc/outputs/xtb_vibrational_screen.json` |
| Optimize | ORCA `! B3LYP def2-SVP D4 TightSCF TightOpt`, `%pal nprocs 8`, `%maxcore 2000`, `%scf MaxIter 200`, `%geom MaxIter 200` | `outputs/inputs/dftopt_phi*.inp`; four ORCA stdouts |
| Stationary character | ORCA analytic Hessian (`Freq`, `%maxcore 3000`) → 162 frequencies, imaginary-mode count, thermochemistry at 298.15 K / 1.00 atm | `outputs/inputs/freq_dftopt_phi*.inp`; four ORCA stdouts; four `.hess` files |
| Interaction energy | ORCA ETS-NOCV `EDA` with the two Ir-containing coordination units as fragments (atom tags (1)/(2)) | `outputs/inputs/eda_dft_phi*.inp`; `outputs/execution_jobs/job_ae792da506064b92b412495d312eeec8/outputs/eda_decomposition_dft.json` |
| Wavefunction | ORCA single points (`Print[P_MOs]`) + `orca_2json` export of MO coefficients and AO overlap matrix | `outputs/mojson/sp_dft_phi*.json` (22 MB each) |
| Bonding analysis | Managed programmable jobs (numpy 2.4.6): Mayer bond orders, Mulliken charges/populations, SVD spatial-overlap channels, occupied–virtual couplings, projected curvatures | `code/analyze_metal_metal_bonding_dft.py`, `code/analyze_occupied_virtual_coupling_dft.py`, `code/analyze_coordinate_curvatures.py` |
| Merging | One matched comparison table with all differences referred to `phi090` | `outputs/execution_jobs/job_65d20b533f00462297f47ee345f5b5c0/outputs/orientation_comparison.json` |

Two methodological points are worth stating because they change what the numbers mean.

**The Mayer definition was validated, not assumed.** An early value of 5.43 for Ir–Ir disagreed with ORCA's printed 0.868. A probe of seven candidate definitions against ORCA's printed control pairs (`code/mayer_definition_probe.py`) showed that `Σ_{μν}(PS)_μν(PS)_νμ` with `P = Σ_j n_j c_j c_jᵀ` reproduces ORCA exactly (Ir1_Ir2 0.8680/0.7370, Ir1_O3 0.7300/0.7377, Ir1_N4 0.8016/0.9056, O3_C5 1.2171/1.2522), whereas the per-MO sum without inter-MO cross terms gives 5.43. The definition was fixed accordingly and reproduces ORCA's printed Ir–Ir, Ir–O, Ir–N and O–C values for all four structures. The index is an **occupied-space** index and is *not* additive over orbitals.

**The Hessian parse was validated.** An early parse read past the `$hessian` block into `$normal_modes` and produced frequencies inconsistent with ORCA's printed list by up to 3212 cm⁻¹. After restricting the parse, the recomputed frequencies match ORCA's printed values to a mean absolute difference of 0.09–0.96 cm⁻¹, and the projected Ir–Ir force constant reproduces across three independent program versions.

---

## 3. Result 1 — a supported structure, its metal–ligand environment, and its stationary character

### 3.1 Geometry of the four candidates

All quantities from `outputs/execution_jobs/job_c83f606f6fd64ae5a1ddbbd0b28d1a4f/outputs/dft_geometry_descriptors.json`.

| candidate | nominal → optimized twist | d(Ir–Ir) / Å | Ir–N / Å | Ir–O / Å | N–Ir–N trans / ° | O–Ir–O trans / ° | pocket rms / Å | pocket plane ⊥ Ir–Ir axis / ° |
|---|---|---|---|---|---|---|---|---|
| phi000 (eclipsed) | 0° → 0.001° | 2.6618 | 1.9501 | 2.0216 | 166.01 | 171.18 | 0.0867 / 0.0867 | 0.0035 / 0.0029 |
| phi045 | 45° → 72.87° | 2.5399 | 1.9548 / 1.9499 | 2.0146 / 2.0202 | 171.26 | 172.25 | 0.0573 / 0.0805 | 0.0010 / 0.0009 |
| **phi090 (staggered)** | 90° → 89.99° | **2.5338** | 1.9526 | 2.0154 | 169.61 | 173.10 | 0.0646 / 0.0646 | 0.0002 / 0.0005 |
| phi135 | 135° → 106.99° | 2.5401 | 1.9500 / 1.9546 | 2.0199 / 2.0147 | 167.37 | 174.16 | 0.0808 / 0.0576 | 0.0031 / 0.0028 |

(The optimized twist of the twisted candidates relaxed substantially from the nominal label, so the labels denote the *starting family*, not a frozen constraint.)

**The metal–ligand environment is essentially orientation-invariant.** In every candidate each Ir sits in a planar N₂O₂ pocket (rms 0.057–0.087 Å), with Ir–N 1.950–1.955 Å, Ir–O 2.015–2.022 Å, trans N–Ir–N 166.0–171.3° and trans O–Ir–O 171.2–174.2°, and the pocket planes remain perpendicular to the Ir–Ir axis (≤ 0.0035°). Reorienting the coordination units therefore does **not** act by deforming the coordination sphere.

Numerical symmetry-element tests (rms residual after applying each candidate operation and matching transformed atoms to the closest atom of the same element):

| candidate | inversion | C2 ⊥ Ir–Ir | σ_h | σ_v | S4 |
|---|---|---|---|---|---|
| phi000 | **0.0002 Å** | 0.9293 | **0.0003 Å** | 4.2503 | 4.4739 |
| phi090 | 2.9691 | 2.9110 | 2.9696 | 3.0760 | **0.0015 Å** |

So `phi000` is C₂h-like (eclipsed) and `phi090` is S₄-like (staggered), as the route anticipated — but established by numerical test on the *optimized* structures, not by the starting labels. (ORCA itself assigns point group C₁ to all four optimized structures and uses symmetry number 1 in the thermochemistry.)

### 3.2 Stationary character — established before any energy difference is interpreted

From the ORCA analytic Hessians (`outputs/execution_jobs/job_f580f976ce484b63b6077bc1a4571c8c/stdout.log` and the three siblings) and the parsed summary `outputs/execution_jobs/job_d5a343d7bb7247e78c240037e2d3c75d/outputs/vibrational_thermochemistry.json`:

| candidate | imaginary modes (ORCA, cm⁻¹) | character |
|---|---|---|
| phi000 | 2 (−41.29, −32.06) | **saddle point** — not a stable conformer |
| phi045 | 1 (−2.72) | stationary with one soft mode; classification not robust |
| **phi090** | **0** | **unconstrained local minimum at this level** |
| phi135 | 1 (−1.93) | stationary with one soft mode; classification not robust |

Re-diagonalizing the analytic Hessians in the analysis gives 3, 2, 3 and 2 negative eigenvalues, but **every extra value lies inside the numerical spread of the six translational/rotational zero modes** (41.3, 3.0, 5.0 and 3.1 cm⁻¹ respectively; `outputs/execution_jobs/job_2cecfc8aff404b80be167c91a49af1e6/outputs/hess_low_frequency_check.json`). No mode beyond ORCA's printed list is a genuine imaginary mode.

The φ000 imaginary mode at −32.06 cm⁻¹ has 0.66 projection on the pocket-torsion coordinate and 74 % hydrogen displacement — it is a soft coupled ligand mode, not a break-up of the metal–metal contact.

The GFN2-xTB pre-screen disagreed in the assignment of these near-degenerate soft modes (it reported none for φ045/φ135 and one at −3.68 cm⁻¹ for φ090), so the two levels used do not resolve them consistently. That disagreement is reported rather than hidden.

### 3.3 Energies and thermochemistry — stated separately

Electronic energies (B3LYP-D4/def2-SVP):

| candidate | E(el) / Eh | ΔE vs φ090 / kcal mol⁻¹ |
|---|---|---|
| phi000 | −1653.57310821 | +6.684 |
| phi045 | −1653.58372918 | +0.019 |
| **phi090** | **−1653.58375937** | **0** |
| phi135 | −1653.58375295 | +0.004 |

Thermochemistry (ORCA harmonic-oscillator/rigid-rotor, **298.15 K**, **1.00 atm** ideal gas, symmetry number 1, C₁):

| candidate | G / Eh | ΔG vs φ090 / kcal mol⁻¹ | ZPE / Eh | G − E(el) / Eh |
|---|---|---|---|---|
| phi000 | −1653.22036406 | **+7.912** | 0.40539728 | 0.35274415 |
| phi045 | −1653.23087514 | +1.316 | 0.40598329 | 0.35285404 |
| **phi090** | **−1653.23297292** | **0** | 0.40595629 | 0.35078644 |
| phi135 | −1653.23090185 | +1.300 | 0.40598504 | 0.35285110 |

With matched conventions, ΔG = G(C₂h-like φ000) − G(S₄-like φ090) = (−1653.22036406 − (−1653.23297292)) × 627.5094740631 Eh→kcal mol⁻¹ = **+7.912 kcal mol⁻¹**; the corresponding ΔE = +6.684 kcal mol⁻¹, so the thermal correction adds ~1.2 kcal mol⁻¹ of extra preference for the staggered arrangement. The two twisted candidates are within 0.019 kcal mol⁻¹ of φ090 electronically but ~1.3 kcal mol⁻¹ above it in free energy — a difference of the same order as the approximations in the harmonic thermochemistry.

**No global-minimum claim is made.** Four orientations were examined; the search is finite.

---

## 4. Result 2 — a net metal–metal bonding account

A short distance, one bonding-looking orbital, a formal oxidation label or a scalar bond index are each insufficient. The account below combines five independent lines of evidence.

### 4.1 The contact is a bound direction

Projected Ir–Ir stretch curvature from the analytic Cartesian Hessian,
k = ¼ eᵀ(H₁₁ + H₂₂ − H₁₂ − H₂₁) e with e the unit Ir–Ir vector
(`outputs/execution_jobs/job_6c8b9dcd4ebd4a2089594e74ce888f8c/outputs/ir_ir_force_constant.json`):

| candidate | k(Ir–Ir) / kcal mol⁻¹ Å⁻² | equivalent projected ν / cm⁻¹ |
|---|---|---|
| phi000 | 372.613 | 127.5 |
| phi045 | 385.829 | 129.0 |
| **phi090** | **388.465** | 130.7 |
| phi135 | 385.729 | 130.7 |

Positive in **every** orientation: lengthening the Ir–Ir contact is uphill on the computed surface, including in the candidates that are not minima. This is a local restoring statement, not a minimum claim. (The projected frequency is lower than the true coupled modes because the projection uses the Cartesian metric scaled by the reduced mass of the two Ir atoms.)

### 4.2 Occupied side: distributed, metal-d-rich, ligand-participating, and self-cancelling

From `outputs/execution_jobs/job_57110b059f6e4ca89e7cddcf134fbe61/outputs/metal_metal_bonding_dft.json`. The three largest occupied Ir–Ir contributions for φ090:

| MO | E / eV | b_j | metal fraction | metal-d fraction | O-donor population | total ligand population | dominant d-channel phase |
|---|---|---|---|---|---|---|---|
| 122 | −6.576 | 0.1403 | 0.749 | 0.735 | 0.132 | 0.251 | bonding |
| 119 | −6.788 | 0.1352 | 0.735 | 0.726 | 0.155 | 0.265 | **antibonding** |
| 107 | −9.413 | 0.1156 | 0.680 | 0.573 | 0.052 | 0.320 | bonding |

Three things follow. (i) The strongest occupied contributions are metal-d-rich but carry **25–32 % ligand population**, so both metals *and* the ligands participate. (ii) The second-strongest occupied contributor is **antibonding** along the dominant channel, so the occupied space does not present a clean bonding set. (iii) Consequently the net occupied channel balance is small and negative: −0.1944 (φ000), −0.4663 (φ045), −0.4003 (φ090), −0.4647 (φ135). The occupied space alone gives no bonding surplus.

For the eclipsed candidate the leading occupied orbital is MO 113 (−8.443 eV, b_j = 0.2069, metal fraction 0.910, ligand fraction 0.090) — more metal-pure, but in the geometry with the *longest* contact.

### 4.3 Unoccupied side: a large opposing balance close to the frontier

Same analysis, unoccupied MOs within 10 eV of the LUMO (46 virtuals in the window for every candidate):

| candidate | net unoccupied balance (10 eV window) | net unoccupied balance (all virtuals) |
|---|---|---|
| phi000 | −65.93 | −521.16 |
| phi045 | −137.64 | −564.28 |
| **phi090** | **−138.12** | −610.50 |
| phi135 | −137.40 | −564.75 |

The unoccupied manifold opposes the contact by an order of magnitude more than the occupied imbalance. The relevant counterparty is φ090 MO 131 at **−2.849 eV** — only 0.22 eV above the LUMO — with metal fraction 0.618, metal-d fraction 0.510, ligand population 0.382 and dominant d-channel amplitude −0.175 (antibonding). The metal–metal antibonding manifold therefore sits close to the frontier and is the main opposing contribution.

### 4.4 Which orbitals actually mix, and with what phase

Two-level coupling J_jk = Σ_{μ∈Ir1, ν∈Ir2} c_μ(j) S_μν c_ν(k) (`outputs/execution_jobs/job_4e5ede357e2c465d8d5e4dd6dcd7e6a8/outputs/occupied_virtual_coupling_dft_table.csv`), sign compared with the dominant channel sign:

| candidate | largest constructive | largest destructive |
|---|---|---|
| phi000 | MO 122 → MO 174, J = +1.340 | MO 109 → MO 174, J = −0.760 |
| phi045 | MO 119 → MO 173, J = +2.612 | MO 119 → MO 153, J = −1.018 |
| **phi090** | MO 119 → MO 173, J = **+2.435**; MO 107 → MO 173, J = +1.097 | MO 119 → MO 154, J = −1.267; MO 97 → MO 173, J = −1.250 |
| phi135 | MO 119 → MO 173, J = +2.412 | MO 109 → MO 173, J = −1.452 |

Constructive and destructive couplings of comparable size occur together. This is multi-orbital, phase-balanced mixing of two d manifolds — not a single donor–acceptor pair, and not a single σ bond.

### 4.5 Energy decomposition: a small difference of large opposing terms

ETS-NOCV, ORCA, fragments = the two Ir-containing coordination units (`outputs/execution_jobs/job_ae792da506064b92b412495d312eeec8/outputs/eda_decomposition_dft_table.csv`), all values in kcal mol⁻¹:

| candidate | Bond | Orbital | Electrostatic | Pauli | ΔE⁰(XC) | Dispersion |
|---|---|---|---|---|---|---|
| phi000 | −119.50 | −111.34 | −47.87 | +239.48 | −91.44 | −108.34 |
| phi045 | −124.61 | −149.96 | −65.11 | +305.65 | −110.59 | −104.60 |
| **phi090** | −124.50 | **−154.88** | −65.45 | **+312.00** | −112.32 | −103.84 |
| phi135 | −124.63 | −149.94 | −65.05 | +305.44 | −110.51 | −104.57 |

The covalent (orbital) term is large and stabilizing; the Pauli term is larger and opposes it. The leading α-NOCV pair contributes ΔE_k = −60.79 kcal mol⁻¹ for φ090.

### 4.6 Metal–ligand vs metal–metal, and why a scalar index is not enough

Occupied-space Mayer indices (equal to ORCA's printed values to the printed precision):

| candidate | Ir–Ir | Ir1–O3 | Ir1–N4 | O3–C5 |
|---|---|---|---|---|
| phi000 | **0.6073** | 0.7291 | 0.9047 | 1.2729 |
| phi045 | 0.7545 | 0.7458 | 0.8859 | 1.2346 |
| **phi090** | **0.7710** | 0.7382 | 0.9009 | 1.2389 |
| phi135 | 0.7545 | 0.7334 | 0.9121 | 1.2405 |

The Ir–N bonds are the strongest bonds in the model and are stronger than the Ir–Ir index in every orientation: the metal–ligand environment is the dominant stabilizing part of the structure and the metal–metal contact is a secondary, orientation-sensitive interaction.

Critically, **the scalar index ranks the candidates oppositely to the structural evidence**: φ000 has the *smallest* Ir–Ir index (0.6073) but the *longest* contact (2.6618 Å), while φ090 has the *largest* index (0.7710) and the *shortest* contact (2.5338 Å). A scalar index alone would give the wrong answer, which is why the account above is built from the combination.

### 4.7 Charge picture (descriptive, not an oxidation-state assignment)

Mulliken charges from the exported wavefunctions, φ090: q(Ir1) = q(Ir2) = 0.4647, mean q(O donor) = −0.3672, mean q(N donor) = −0.1972, Ir electron population 16.5353 per metal (nominal 17 valence electrons with the 60-core def2-SVP ECP). Across the four candidates q(Ir) spans 0.4561–0.4742, q(O) −0.3582 to −0.3703, q(N) −0.1972 to −0.2115. The two metals are equivalent to within 0.002 e in the symmetric candidates; the moderate positive charge on Ir and negative charges on the donors describe a strongly polarized N₂O₂ donor set rather than an ionic metal. **No formal oxidation states are assigned**, because the supplied connectivity explicitly does not impose them.

### 4.8 Net account

The short Ir–Ir contact is held by a **distributed, ligand-mediated metal–metal interaction** in which occupied metal-d-rich orbitals with 25–32 % ligand population mix with a metal-d-rich unoccupied manifold lying close to the frontier. Bonding and antibonding contributions nearly cancel in the occupied space (−0.19 to −0.47), the unoccupied space opposes the contact by an order of magnitude more (−66 to −138), and in the energy decomposition the orbital term (−111 to −155 kcal mol⁻¹) is cancelled to a large degree by Pauli repulsion (+239 to +312 kcal mol⁻¹). The net is a **small difference of large opposing terms**, the occupied-space index stays fractional (0.607–0.771) and below the Ir–N and Ir–O indices, and the contact remains a restoring direction (k = 373–389 kcal mol⁻¹ Å⁻²). This is why a short distance, a single bonding-looking orbital, or a scalar index cannot carry the account.

---

## 5. Result 3 — the finite orientation test

The test: four arrangements of the two coordination units about the Ir–Ir axis (starting twists 0°, 45°, 90°, 135°), same atoms, same donor sets, same Ir–Ir axis tracked throughout, each optimized and characterized by an analytic Hessian, then compared with matched electronic, thermal and spatial-electronic quantities. Because φ090 is the only candidate with no imaginary mode, it is the reference and the others are explicitly labelled as saddle points or soft stationary structures — **not** conformers.

**What the test shows.** The relative orientation controls the Ir–Ir contact through a competition:

| quantity | φ000 (eclipsed) | φ090 (staggered) | difference |
|---|---|---|---|
| d(Ir–Ir) / Å | 2.6618 | 2.5338 | 0.128 Å shorter |
| Orbital term / kcal mol⁻¹ | −111.34 | −154.88 | **−43.54** (more covalent) |
| Pauli term / kcal mol⁻¹ | +239.48 | +312.00 | **+72.52** (more repulsion) |
| Electrostatic term / kcal mol⁻¹ | −47.87 | −65.45 | −17.58 (more attractive) |
| Total Bond Energy / kcal mol⁻¹ | −119.50 | −124.50 | −5.00 |
| Sum of Ir1–Ir2 AO overlap elements | 4.2322 | 4.8293 | +14 % |
| Dominant d-channel overlap (singular value) | 0.4122 | 0.4483 | +8.8 % |
| HOMO–LUMO gap / eV | 1.542 | 2.131 | larger in the staggered case |
| k(Ir–Ir) / kcal mol⁻¹ Å⁻² | 372.6 | 388.5 | stiffer |
| ΔE / ΔG vs φ090 / kcal mol⁻¹ | +6.684 / +7.912 | 0 | — |

So the staggered arrangement buys 43.5 kcal mol⁻¹ of extra through-space metal–metal orbital interaction but pays 72.5 kcal mol⁻¹ of extra Pauli repulsion and gives up 17.6 kcal mol⁻¹ of electrostatic attraction. Orientation selects **how much d-manifold mixing is gained against how much closed-shell repulsion must be paid** — it does not simply switch bonding on or off.

Meanwhile the metal–ligand environment is invariant (section 3.1): Ir–N 1.950–1.955 Å, Ir–O 2.015–2.022 Å, planar pockets perpendicular to the Ir–Ir axis in all four. The constraint that the coordination units impose on the account is therefore indirect but sharp: they hold the metal d manifolds in a fixed, strongly polarized N₂OO environment whose orientation relative to the partner unit controls the through-space overlap, without changing the individual metal–ligand bonds.

The projected pocket-torsion curvature is similar and positive in all four candidates (both units: 19.636, 19.796, 19.724, 19.798 hartree rad⁻²), so the torsion coordinate itself is not where the orientations differ energetically — the differences show up in the contact distance, the overlap channels, the decomposition and the frontier gap.

**Limits of this test.** Four orientations, not a surface. The two twisted candidates differ from φ090 by 0.019 kcal mol⁻¹ electronically and ~1.3 kcal mol⁻¹ in free energy; the latter is at the level where harmonic thermochemistry and the soft-mode treatment are least reliable. No transition states or interconversion barriers were located.

---

## 6. Result 4 — relation to the experimental short contact

The experimental Egan dimer has an unsupported Ir–Ir distance of **2.5584(4) Å** and is reported diamagnetic. The computed Hap contact lengths span 2.5338–2.6618 Å, so the reduced model reproduces a contact of the same magnitude as the observed one: the staggered candidate is 0.0246 Å *shorter* than experiment and the eclipsed candidate 0.1034 Å *longer*.

**The qualitative inference the model supports.** A short, energetically favourable Ir–Ir contact in this N₂O₂-chelated environment arises from a *distributed, ligand-mediated metal–metal interaction whose net strength is very sensitive to the relative arrangement of the two coordination units*. Because the same calculation shows that orientation can move the contact by 0.128 Å and change the orbital/Pauli balance by ~40 and ~73 kcal mol⁻¹, the model supports the qualitative statement that the observed short contact is consistent with such an interaction and that it can be *destabilized* by a less favourable arrangement of the coordination units — i.e. the straps and substituents of the full Egan ligand are not merely spectators that hold the dimer together, they can modulate the metal–metal contact itself.

**What the model does *not* support.**

- **No unique bond order.** The occupied-space Mayer index (0.607–0.771) is fractional, is not additive over orbitals, and in this model ranks the candidates oppositely to the distance ordering. The EDA orbital term is large but basis-set dependent and is opposed by a comparable Pauli term. Neither yields a defensible integer or unique bond order.
- **No oxidation-state assignment.** The supplied connectivity explicitly does not impose one; the Mulliken charges (±0.46 on Ir, −0.37 on O donors, −0.20 on N donors) are a descriptive partition, not a formal oxidation state.
- **No numerical transfer to the full Egan dimer.** Hap omits the straps and the *tert*-butyl substituents; the calculation is gas phase at a single level without SOC. The ~0.025 Å difference between the computed staggered Hap distance and the experimental Egan distance cannot be attributed to the omitted substituents from these calculations alone.
- **No independent confirmation of diamagnetism.** The singlet was supplied with the task; other spin states are out of scope, so the closed-shell picture is a modelling choice consistent with the stated scope, not an experimental reproduction.
- **No claim of a global minimum.** Only the staggered candidate among four is a confirmed minimum.

---

## 7. Limitations

1. Single electronic-structure level (B3LYP-D4/def2-SVP, def2-SVP ECP for Ir, restricted singlet, gas phase). No double hybrid, no solvent, no counterion, no explicit SOC — a limited treatment for a third-row metal dimer.
2. The singlet was supplied, not established by this work; no ordering over spin states is claimed.
3. Four orientations only — a finite test, not a surface; no global-minimum claim.
4. Only φ090 has no imaginary mode. φ000 has two (−41.29, −32.06 cm⁻¹) and is a saddle point, not a conformer; φ045 and φ135 carry single soft modes of magnitude comparable to the numerical noise, so their classification is not robust. The xTB pre-screen disagrees with DFT in assigning these modes.
5. No basis-set or method convergence study: the reported 0.019–6.68 kcal mol⁻¹ electronic differences carry an unquantified systematic error certainly larger than the smallest.
6. Gibbs free energies use harmonic-oscillator/rigid-rotor thermochemistry at 298.15 K, 1.00 atm ideal gas, symmetry number 1 (ORCA: C₁), without anharmonic correction; the ~1.3 kcal mol⁻¹ gaps among the twisted candidates are of the order of the approximations.
7. The Mayer index is an occupied-space, non-additive index; the channel and coupling analyses use a phase convention relative to the dominant overlap channel and a 10 eV unoccupied window (both windowed and all-virtual sums are reported); the ETS-NOCV decomposition is basis-set dependent and its terms are not unique observables. No second-order stabilization energies were computed.
8. The projected Ir–Ir force constant is an effective Cartesian-metric quantity (equivalent projected ν 127–131 cm⁻¹), not a spectroscopic frequency; the projected torsion curvature is a 1-D projection of a soft multidimensional region.
9. Hap omits the Egan straps and substituents; energies, distances and the decomposition cannot be transferred numerically to the experimental dimer.
10. The experimental system was not calculated (no full-Egan geometry, no spin-state study, no SOC, no spectra, no unique bond-order determination), in line with the stated scope.
11. Two diagnostic failures are retained and used for nothing: the inconclusive normal-mode-based Ir–Ir stretch identification (the orientation of the ORCA `$normal_modes` matrix could not be resolved) and an early program version that reported the pocket-torsion curvature with an inverted sign label under a different unit normalisation (`art_lowfreq_check`).
12. Across the work 6 ORCA optimizations, 8 analysis programs and 11 ORCA frequency/EDA/single-point/JSON-export jobs failed or were superseded. None of their outputs contributes to any value reported here.

---

## 8. Resource use

101 job records actually started (84 successful, 17 failed), plus 4 submissions rejected at input preflight before any engine start. Summed wall time 46 185.73 s (12.83 h); summed allocated core time Σ(duration × cpu_cores) = 101.70 core hours. All jobs ran on CPU only (no GPU was allocated by the task budget of 48 logical cores and 204 800 MiB). The failed attempts are retained as diagnostics in `outputs/execution_jobs/` and contribute to no reported value.

---

## 9. Where the evidence lives

- **Supplied inputs (read-only):** `data/Hap_core_identity.json`, `data/Egan_identity.json`, `data/dimer_identity.json`, `data/problem_context.json`
- **Structures:** `outputs/structures/hap_phi*.xyz` (constructed), `outputs/structures/opt_phi*.xyz` (xTB), `outputs/structures/dftopt_phi*.xyz` (DFT)
- **Native inputs:** `outputs/inputs/dftopt_phi*.inp`, `sp_dft_phi*.inp`, `eda_dft_phi*.inp`, `freq_dftopt_phi*.inp`
- **Native outputs (ORCA stdouts, `.hess` files, GBWs, EDA outputs):** `outputs/execution_jobs/job_*/`
- **Exported wavefunctions:** `outputs/mojson/sp_dft_phi*.json`
- **Analyses:** `code/*.py` (all executed in the managed programmable layer) with outputs under `outputs/execution_jobs/job_*/outputs/`
- **Key merged tables:** `orientation_comparison.json` / `.csv`, `metal_metal_bonding_dft.json`, `occupied_virtual_coupling_dft.json`, `eda_decomposition_dft.json`, `coordinate_curvatures.json`, `dft_geometry_descriptors.json`, `vibrational_thermochemistry.json`, `mayer_definition_probe.json`

Every number quoted in this report is read from a retained program output; none was entered by hand from memory or fitted to a target.
