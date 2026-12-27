# What holds the two iridium centres of Ir2(Hap)4 at 2.50 A?

**Paper:** `paper_e31cc7bc7b21b610` - **Structured result:** `report/results.json`

## 1. Answer in brief

The short Ir-Ir contact in the supplied dimer is **not** the signature of a metal-metal bond. It is a
**chelate-enforced close approach** of two square-planar N2O2 units that share the Ir-Ir axis and are
mutually twisted by 90 degrees.

* The r2SCAN-3c gas-phase minimum has **r(Ir-Ir) = 2.5000 A** (2.500036 A in the optimised geometry),
  Ir-O = 2.0232 A, Ir-N = 1.9522 A, chelate bite 79.88 deg, O-Ir-O 170.97 deg, N-Ir-N 166.64 deg, and
  dihedral O8-Ir1-Ir2-O34 = -90.01 deg. All 162 harmonic frequencies are real (lowest real mode 13.82 cm-1),
  so it is a genuine **local** minimum of the finite search.
* The **net Ir-Ir Mulliken overlap population is -0.1795 e**, i.e. slightly *antibonding*, built from
  +0.4502 (bonding) and -0.6297 (antibonding) orbital contributions. The one clearly bonding occupied
  orbital, the dz2 sigma (MO 104, -8.99 eV, 95.7 % Ir), contributes only **+0.1077**; it is cancelled by an
  occupied dx2-y2-based orbital (MO 122, -6.02 eV, 72.4 % Ir) at **-0.0991**, and the metal s and s-p
  channels contribute -0.2050 and -0.1974. The ten lowest virtual orbitals are *also* Ir-Ir antibonding
  (-0.0761 in total; LUMO pair -0.0365 each, sigma* at -0.0564), so there is no bonding reservoir.
* The Ir-Ir coordinate is **soft**: curvature k_r = **272.4 N/m** (an isolated Ir2 would vibrate at 219 cm-1),
  the energy changes by only 1.4-1.7 kJ/mol within +-0.05 A of the minimum, and the stretching direction is
  spread over three normal modes (161.1, 206.4, 243.4 cm-1). The chelate bite and the O-Ir-O / N-Ir-N angles
  are essentially invariant across the whole distance series - the ligand cage, not the metal-metal term,
  fixes the separation.
* The **90 deg twist is the electronic optimum**: 6.09 (60 deg), 13.36 (45 deg), 22.07 (30 deg) and
  59.28 kJ/mol (0 deg, broken-symmetry solution) above it; the preference is electronic (electronic-only
  decomposition gives +89.9 kJ/mol at 0 deg) while D4 dispersion *favours* eclipsing by 11.3 kJ/mol. The
  torsion is a single, extremely soft normal mode at **13.82 cm-1** carrying 99.2 % of the rigid
  counter-rotation direction.
* The **eclipsed (0 deg) structure is a constrained saddle, not a conformer**: one imaginary mode at
  -461.29 cm-1 (ligand-local, not torsional), an *unstable* restricted solution (lowest electronic-Hessian
  eigenvalue -0.0154 Eh) and a broken-symmetry solution (<S^2> = 1.054) 18.62 kJ/mol lower.

Relative to the supplied experimental contact of 2.5584(4) A the model gives **-0.0584 A (-2.3 %)** with
r2SCAN-3c and -0.0741 A with PBE0. The model therefore supports the *qualitative* inference that the
experimental contact is a short, ligand-enforced approach of two closed-shell, reduced-amidophenolate-ligated
Ir centres **without a strong net metal-metal bond**. It does **not** support assigning a formal Ir-Ir bond
order: the net metal-metal population is small and its sign is functional-dependent (r2SCAN-3c -0.180 vs
PBE0 +0.199), and the Egan straps, tert-butyl substituents and spin-orbit coupling are outside the model.

## 2. Model identity and scope

The object studied is the **complete neutral Hap model, C24H20Ir2N4O4, 54 atoms, charge 0, multiplicity 1**,
built strictly from the supplied connectivity (`data/Hap_core_identity.json`: Ir1 -> donors 3, 4, 15, 16;
Ir2 -> 27, 28, 39, 40). Each ligand is an ortho-O/NH-substituted benzene ring, C6H4(NH)O, chelating through
one O and one N; each Ir carries two such chelates.

**This is not the Egan ligand.** Hap is a truncated model: the Egan straps, the tert-butyl substituents and
the different backbone (C44H52N2O6) are absent. All conclusions transfer only through the feature the two
systems share - four chelating N,O donors holding two Ir centres on a common axis. **No Egan calculation was
performed.** Gas phase only; no solvent, no applied field, no spin-orbit coupling, no other spin state.

## 3. What was done (action sequence)

| stage | action | outcome |
|---|---|---|
| design | analytic construction of 7 starting candidates from connectivity (2 topologies x 2 donor arrangements x twists) | 7 structures, 54 atoms each (`outputs/build/`) |
| screening | GFN2-xTB optimisation of all 7 (7 predefined-action jobs) | A-type "stacked squares", 90 deg twist lowest; B-type +6 to +380 kJ/mol |
| structure | r2SCAN-3c optimisation of the best candidate (ORCA 6.1.1) | converged, r(Ir-Ir) = 2.500036 A |
| characterisation | numeric harmonic frequencies (162) + RRHO thermochemistry | 0 imaginary modes; ZPE 0.401922 Eh |
| orientation test | 4 constrained optimisations with dihedral O8-Ir1-Ir2-O34 = 0, 30, 45, 60 deg | +77.90, +22.07, +13.36, +6.09 kJ/mol |
| distance test | 4 constrained optimisations with r(Ir-Ir) = 2.45, 2.55, 2.70, 2.80 A | +1.67, +1.42, +18.62, +36.69 kJ/mol |
| wavefunction | `orca_2json` export of 4 wavefunctions (min, 0 deg, 60 deg, 2.55 A) -> per-MO, per-channel overlap populations | net -0.1795 e; channel and MO decomposition |
| electronic stability | 4 SCF stability analyses (STABNRoots 3) | min/45/60 deg stable; 0 deg unstable -> broken symmetry |
| vibrations | analytic-Hessian projections + normal-mode decomposition | k_r 272.4 N/m; torsion 13.82 cm-1 (99.2 %) |
| cross-check | PBE0-D4/def2-TZVP re-optimisation + full wavefunction partition (820 -> 1192 basis functions) | r(Ir-Ir) = 2.4843 A, -90.01 deg; net +0.1987 e |
| cross-check (incomplete) | PBE0 harmonic frequencies at the PBE0 geometry | cancelled in the CP-SCF solver; no frequencies (see section 9) |
| ligand references | 3 independently optimised C6H4(NH)O states (dianion, radical anion, neutral quinone) | oxidation-state bracket |

Execution: 99 managed job records in total (57 programmable-analysis, 31 native-software, 11 predefined
action): 81 succeeded and 18 were unsuccessful (12 failed executions, 4 invalid requests, 2 cancellations);
none of the unsuccessful records contributes a number (see section 9 and the limitations). All numerical work ran as managed MCP jobs (`submit_analysis_program`, `submit_native_job`,
`execute_action`) with declared named inputs and outputs; no bare interpreter was used for a calculation.

## 4. Software, method and settings

* **ORCA 6.1.1**, invoked natively through `submit_native_job` (job directories preserved under
  `outputs/execution_jobs/<job_id>/`).
* Production level: **r2SCAN-3c** - r2SCAN meta-GGA, def2-mTZVPP-quality basis, D4 dispersion, gCP
  counterpoise correction - `TightSCF`, default grid, tight optimisation thresholds. Frequencies by numerical
  differentiation of analytic gradients; the analytic Hessian (`.hess`) was used for the collective-coordinate
  projections.
* Cross-check level: **PBE0-D4/def2-TZVP** (1192 basis functions, RIJCOSX).
* Constraints: `%geom Constraints { B 0 1 r C }` and `{ D 8 0 1 34 C }` (zero-based atom indices); all other
  coordinates fully relaxed. Each constrained structure is therefore a *constrained stationary point of the
  full PES*, **not** a minimum, and is never referred to as a conformer.
* Wavefunction export: `orca_2json` with `{"MOCoefficients": true, "Basisset": true, "1elIntegrals": ["S"],
  "JSONFormats": ["json"]}`; analyses in Python/numpy use the exported MO coefficients and overlap matrix only.
* Overlap-population definition: OP_AB(i) = sum_{mu in A} sum_{nu in B} c_{mu,i} S_{mu,nu} c_{nu,i} (ordered
  double sum; no additional factor 2), summed over occupied MOs with occupancy weights, or over a chosen
  virtual window with unit weight. Channel decomposition uses the metal s/p/d shells and the d-pair classes
  sigma(dz2/dz2), pi(dxz,dyz), delta(dxy,dx2-y2) in the molecular frame (z = Ir-Ir axis by construction), with
  the remainder ("cross") split into s-s, s-p, p-p, d-d, s-d and p-d sub-blocks.
* **Thermochemistry**: RRHO ideal gas, **T = 298.15 K, p = 1 atm**, standard state = ideal gas at 1 atm.
  Electronic and thermal quantities are reported separately; all relative energies quoted above are
  *electronic* energies at the respective optimised geometries, without thermal correction.

## 5. Structural result (required result 1)

`outputs/orca_geoms/hap_min_r2scan3c.xyz`, `outputs/dft/hap_min_r2scan3c_freq.out`,
`outputs/execution_jobs/job_8b260a32615049fa8226656329360d82/outputs/analysis/dft_structure_summary_v2.json`

| quantity | r2SCAN-3c | PBE0-D4/def2-TZVP |
|---|---|---|
| r(Ir-Ir) / A | 2.5000 (2.500036) | 2.4843 |
| dihedral O8-Ir1-Ir2-O34 / deg | -90.01 | -90.01 |
| Ir-O / A | 2.0232 | 1.9942 |
| Ir-N / A | 1.9522 | 1.9207 |
| bite O-Ir-N / deg | 79.88 | 79.97 |
| O-Ir-O / deg | 170.97 | 171.43 |
| N-Ir-N / deg | 166.64 | 166.44 |
| C-O / C-N / A | 1.3195 / 1.3581 | 1.3064 / 1.3526 |
| ring C-C alternation / A | 0.0451 | 0.0427 |
| Ir out of aryl plane / A | 0.0927 | 0.0890 |

Metal-ligand environment: each Ir is bound by two chelating N,O pairs; the four Ir-donor bonds make angles of
85.5 deg (Ir-O) and 83.3 deg (Ir-N) with the Ir-Ir axis, i.e. the two N2O2 planes are nearly perpendicular to
that axis. The aryl plane normals are 85.69 deg from the axis, so **each aryl plane lies within 4.3 deg of
containing the Ir-Ir axis**. The closest inter-unit contacts are N...O 2.907 A (four symmetry-equivalent
pairs), O...H 3.005 A and C...O 3.382 A; each Ir is 3.338 A (O) and 3.346 A (N) from the *other* unit's
donors, so the two units interlock without a direct donor-metal bond across the gap.

**Stationary character**: 162 frequencies, none imaginary; lowest real modes 13.82, 28.36, 33.14, 36.66 cm-1.
The `HURRAY` marker and normal termination are present, RMS gradient 3.9e-5 Eh/bohr. SCF stability at this
geometry is positive (lowest eigenvalue +0.0255 Eh), so the closed-shell solution used for the bonding
analysis is a minimum in orbital-rotation space. **No global-minimum claim is made**: the search covered seven
analytic candidates and one DFT starting point.

**Oxidation-state bookkeeping (not the bonding argument).** Each Ir carries 6.995 Mulliken d electrons
(PBE0: 7.144) and a Mulliken charge of +0.722 (Loewdin +0.880, Hirshfeld +0.219). The coordinated ligand has
C-O 1.3195 A and C-N 1.3581 A against independently optimised references: dianion 1.2826/1.3520 (alternation
0.118), radical anion 1.2532/1.3264 (0.124), neutral quinone 1.2178/1.2821 (0.190). The bound C-O length sits
at the reduced end of that window, but the ring alternation in the complex (0.045) is far *below* every
isolated reference, i.e. the ring is delocalised by coordination. The four ligands are symmetry-equivalent
(Mulliken fragment populations 56.361 e each). The consistent reading is four reduced, non-innocent
amidophenolate-type ligands and formally Ir(II)-like d7 centres - a bookkeeping label, not a bonding argument,
and deliberately *not* used to explain the short contact.

## 6. Bonding account (required result 2)

Source: `outputs/execution_jobs/job_60abb098e2584e39980e9b6bb07e186e/outputs/analysis/mm_channel_partition_v3.json`,
`.../job_5b929484141f4af4a0364f185b4e311e/.../mo_channel_top_v2.json`,
`.../job_eadd5688a03d42d49b8fc715c3728b1e/.../orca_mo_angular.json`,
`.../job_dff55e84fccc4733a2fcc32598c3cebd/.../mo_fragment_analysis.json`.

**Occupied manifold (129 MOs), r2SCAN-3c, net OP(Ir-Ir) = -0.1795 e**

| channel | OP / e | comment |
|---|---|---|
| sigma (dz2.dz2) | +0.0329 | small net bonding |
| pi (dxz, dyz) | +0.0580 | small net bonding |
| delta (dxy, dx2-y2) | +0.0120 | small net bonding |
| cross (s/s-p/p-p/d-cross) | **-0.2823** | dominates and opposes |
| **total** | **-0.1795** | bonding +0.4502 / antibonding -0.6297 |

Sub-blocks of the cross term: s-s **-0.2050**, s-p **-0.1974** (both directions), p-p -0.0044, d-d **+0.1029**,
s-d +0.0564, p-d +0.0680. Thus **the d manifold alone would be weakly bonding** (d-only + d-cross = +0.2273 e);
what makes the total slightly antibonding is metal **s and s-p mixing induced by the ligand field** (-0.4024 e
combined). The four ligands therefore do not merely decorate the metal-metal account - they supply the very
orbitals that reverse its sign.

Individual orbitals (`mo_channel_top_v2.json`, `orca_mo_angular.json`):

* **MO 104** (-8.988 eV, 95.7 % Ir, 1.1 % per ligand): dz2 on both metals in phase, the sigma orbital;
  OP = **+0.1077**. This is the strongest single metal-metal bonding contribution in the molecule.
* **MO 122** (-6.021 eV, 72.4 % Ir): dx2-y2 dominant on both metals, OP = **-0.0991** - an occupied
  metal-based *antibonding* orbital of the same size, which cancels MO 104 almost exactly.
* MO 105 (-8.960 eV, only 2.5 % Ir, ligand-based) OP = -0.0472 and MO 85 (-11.229 eV, 8.6 % Ir)
  OP = -0.0293 (of which s-only -0.0490): ligand orbitals with metal tails contribute the remaining
  antibonding weight.
* **Unoccupied side**: LUMO pair MO 129/130 (-3.581 eV, pi* dxz/dyz) -0.0365 each; MO 131 (-3.407 eV,
  sigma* dz2) -0.0564; the ten lowest virtuals sum to **-0.0761 e**. There is no low-lying empty orbital that
  would become metal-metal bonding on occupation, so the metals cannot gain bonding by accepting electron
  density. (Virtuals beyond this window are excluded: diffuse functions produce numerically enormous,
  physically meaningless overlap populations - the full virtual manifold sums to -1904.7.)

**Ligand participation**: the net Ir-ligand overlap population is -0.7962 e, but it is the small residue of
+1.2274 (bonding) and -2.0236 (antibonding) - the signature of strong donation *and* back-donation rather than
a simple ionic or single covalent bond. This is why the ligand field can control the metal-metal sign.

**Method sensitivity (honest statement).** PBE0-D4/def2-TZVP gives net **+0.1987 e** with the same channel
pattern (sigma +0.0371, pi +0.0176, delta +0.0069, cross +0.1371; s-only +0.0116, s-p +0.0037, d-only +0.0616,
d-cross +0.1038) and the same antibonding virtual window (**-0.3015 e**). The *sign* of the tiny net
metal-metal term is therefore not robust; its *magnitude* (about 0.2 e against about 0.8 e of Ir-ligand
population) and the channel structure are. That is precisely why the answer rests on the magnitude and the
channel/orbital structure, and not on the sign of one number.

**Why a scalar index is not evidence.** The Mayer bond order is 1.1284 at the minimum but **1.4021** in the
eclipsed structure that is 78 kJ/mol higher in energy and electronically unstable, and 0.979 at 2.80 A. The
index tracks short-distance overlap, not stability; it was withdrawn as evidence (`cl_mayer_withdrawn`).

## 7. Orientation test (required result 3)

Source: the 0/30/45/60 deg structures (`outputs/dft_geoms/hap_t0*.xyz`, `outputs/dft_outs/hap_t0*.out`) and
`.../job_8b260a32615049fa8226656329360d82/.../dft_structure_summary_v2.json`,
`.../job_fe87851613b44986ad01a748400c779b/.../energy_decomposition.json`.

| dihedral / deg | r(Ir-Ir) / A | dE(electronic, total) / kJ/mol | dE(electronic only) | dE(D4) | character |
|---|---|---|---|---|---|
| 0 (eclipsed) | 2.4220 | +77.90 (RKS) / +59.28 (BS) | +89.9 | -11.3 | constrained saddle, 1 imaginary mode |
| 30 | 2.5729 | +22.07 | +28.4 | -4.9 | constrained stationary point |
| 45 | 2.5402 | +13.36 | +17.9 | -3.3 | constrained stationary point |
| 60 | 2.5217 | +6.09 | +9.0 | -2.0 | constrained stationary point |
| 90 (minimum) | 2.5000 | 0 | 0 | 0 | unconstrained minimum |

The same test applied to the *distance* coordinate: 2.45 A +1.67, 2.55 A +1.42, 2.70 A +18.62, 2.80 A
+36.69 kJ/mol - the energy rises on both sides of 2.50 A, so shortening the contact is not favourable and the
contact does not behave like a bond coordinate. The Mayer order falls smoothly from 1.153 (2.45 A) through
1.128 (2.50 A) to 0.979 (2.80 A) while the energy minimum sits at 2.50 A.

Spatial-electronic evidence for the torsional preference:

* **Torsion is one soft mode**: at the minimum, mode 7 (13.82 cm-1) carries 99.21 % of the rigid
  counter-rotation direction; the rigid-rotor estimate from the Hessian is 14.58 cm-1 (k_theta = 0.17222
  Eh/rad^2). At 0 deg the corresponding mode is 20.06 cm-1 (99.11 %), k_theta = 0.388637 Eh/rad^2 - a factor
  **2.26** stiffer, which is why 0 deg is a maximum along this coordinate.
* **The barrier is electronic, not dispersive**: decomposing the composite energy shows the electronic part
  (+89.9 kJ/mol at 0 deg) exceeds the total (77.9) because D4 dispersion *prefers* eclipsing (-11.3).
* **The eclipsed structure is not a conformer**: its single imaginary mode (-461.29 cm-1) is *not* torsional
  (only 0.02 % of the torsion direction; it is a ligand-local distortion). Its restricted closed-shell
  solution has a negative electronic-Hessian eigenvalue (-0.0154 Eh), and the broken-symmetry solution reached
  from it (<S^2> = 1.054) lies 18.62 kJ/mol lower. It is reported as a **constrained saddle**, and the
  appropriate reference energy at that geometry is the broken-symmetry value (+59.28 kJ/mol).
* The 45 and 60 deg members and the minimum are stable as closed-shell solutions (+0.0151, +0.0191,
  +0.0255 Eh).

## 8. Relation to the experimental 2.5584(4) A contact (required result 4)

Computed minus experimental = **-0.0584 A (-2.3 %)** at r2SCAN-3c (2.5000 vs 2.5584 A) and -0.0741 A at PBE0.

**Supported qualitative inference.** The model reproduces a short Ir-Ir separation of the right magnitude
while showing *no* net metal-metal bonding: the distance is set by the chelate cage (invariant bite and
O-Ir-O / N-Ir-N angles across the series; inter-unit N...O 2.91 A and Ir...donor 3.34 A contacts), the Ir-Ir
coordinate is soft (272 N/m), and the near-90 deg twist is the stable arrangement with the eclipsed one a
saddle. Applied to the experiment, this says the 2.5584 A contact is a ligand-enforced close approach of two
reduced-ligand, closed-shell Ir centres, not a formal Ir-Ir multiple bond.

**What the model cannot support.** (i) A formal bond order for the experimental dimer: the net metal-metal
population changes sign between two functionals, and the Mulliken partition is basis-dependent. (ii) An
explanation of the residual 0.06-0.07 A: Hap lacks the Egan straps, the tert-butyl substituents and the
different backbone, and the Egan complex was not calculated. (iii) Anything requiring spin-orbit coupling,
other spin states or the singlet-triplet ordering; the closed-shell singlet is stable here, which is
qualitatively consistent with the reported diamagnetism, but that is not a ground-state proof.

**Thermochemistry (reported separately).** At 298.15 K / 1 atm, RRHO ideal gas: ZPE 0.401922 Eh
(1055.2 kJ/mol), H(298) = -1654.797769 Eh, -TdS = -0.084845 Eh (-222.8 kJ/mol), G(298) = -1654.882614 Eh.
These are absolute values for one structure and are **not** used for the conformational comparison; the two
lowest real modes (13.8, 28.4 cm-1) lie outside the reliable RRHO range, so the absolute entropy carries an
additional uncertainty.

## 9. Important intermediate tool results

* **xTB screening** (`.../job_ae658619d3404b9a841c66c2d9c79114/.../screen_summary.json`): all seven candidates
  converged; the A-type 90 deg structure was lowest at Ir-Ir about 2.55 A, the B-type "vertical fin" topologies
  6-380 kJ/mol higher. This selected the topology taken to DFT.
* **Failures and corrections**: the first ligand reference deck used a closed-shell monoanion for a
  57-electron fragment and ORCA refused it ("multiplicity (1) is odd and number of electrons (57) is odd",
  exit 55); the rebuild was then written as a doublet for a 56-electron fragment and was refused in the same
  way. The fragment can only be [C6H4(NH)O]2- (58 e-, singlet), the radical monoanion (57 e-, doublet) or the
  neutral quinone (56 e-, singlet), and the three references were rebuilt with those states. Three ORCA decks
  were also rejected for an unsupported OUTPUT-block keyword (`P_REDUCEDORBPOP_MO`, `P_ORBITALENERGIES`,
  exit 3) and were rewritten. The first diagnostic is preserved at
  `outputs/execution_jobs/job_0c2720731435409d965634740a22de02/stdout.log`.
* **Analysis-program corrections**: an early channel partition applied a spurious factor 2 to the pair overlap
  populations (v1), and a later version mis-normalised the mass-weighted modes; both were diagnosed from the
  internal consistency checks (MO normalisation deviation, channel-sum residual, orthogonality deviation) and
  rerun. Every reported partition reproduces its total to better than 2e-14, and every mode projection sums to
  1.0000 +- 0.0002.
* **PBE0 frequency job** `job_469a6e6ef7d8487f976fccab3bb82c46` (harmonic frequencies at the PBE0 geometry):
  the SCF converged and ORCA set up 162 real perturbations (no imaginary, triplet or SOC perturbations), but
  the analytic-Hessian CP-SCF solver was still in its first displacement when the job was cancelled after
  9789 s. **No PBE0 frequency, ZPE or imaginary-mode count exists**; the partial log is registered as a
  diagnostic artifact (`outputs/execution_jobs/job_469a6e6ef7d8487f976fccab3bb82c46/stdout.log`) and no claim
  depends on one. The PBE0 structure is consequently a converged optimisation stationary point but not a
  frequency-verified minimum.

## 10. Where the evidence lives

| content | path |
|---|---|
| minimum structure | `outputs/orca_geoms/hap_min_r2scan3c.xyz` |
| minimum SCF output | `outputs/orca_geoms/hap_min_r2scan3c.out` |
| frequencies / thermochemistry / Hessian | `outputs/dft/hap_min_r2scan3c_freq.out`, `.hess`, `.property.txt` |
| constrained structures and outputs | `outputs/dft_geoms/hap_{t000,t030,t045,t060,d245,d255,d270,d280}.xyz`, `outputs/dft_outs/*.out` |
| PBE0 structure and output | `outputs/dft_geoms/hap_pbe0.xyz`, `.../job_eb5ceb95bb964ebb9c79c6683cb1a88b/stdout.log` |
| wavefunction exports | `outputs/orca_wavefunction/wf_{min90,t000,t060,d255}.json` |
| overlap-population analyses | `outputs/execution_jobs/job_60abb098.../outputs/analysis/mm_channel_partition_v3.json`, `job_5b929484.../mo_channel_top_v2.json`, `job_eadd5688.../orca_mo_angular.json` |
| Hessian and mode projections | `.../job_fd4b2dff.../hessian_projections_v2.json`, `.../job_69866f89.../collective_coordinates_v6.json`, `.../job_e20f2739.../collective_coordinates_t000.json` |
| geometry and energy series | `.../job_8b260a32.../dft_structure_summary_v2.json`, `.../job_fe878516.../energy_decomposition.json`, `.../job_db4341d9.../derived_numbers_v2.json` |
| ligand references | `outputs/execution_jobs/job_7ce1225e.../lig_dianion.xyz`, `job_fcf8d039.../lig_radical_anion.xyz`, `job_7909d37d.../lig_quinone.xyz` |
| analysis code | `code/*.py` (channel partition, MO ranking, mode/Hessian projections, geometry and energy summaries) |

All 86 files are registered with SHA-256 hashes in `report/results.json` under `artifacts`.

## 11. References

1. Supplied task data: `data/Hap_core_identity.json`, `data/Egan_identity.json`, `data/problem_context.json`
   (experimental r(Ir-Ir) = 2.5584(4) A, diamagnetic). These are the only experimental inputs used.
2. F. Neese, *The ORCA program system*, WIREs Comput. Mol. Sci. **12**, e1606 (2022); ORCA 6.1.1.
3. r2SCAN-3c composite method: S. Grimme, A. Hansen, S. Ehlert, J.-M. Mewes, *J. Chem. Phys.* **154**, 064103
   (2021).
4. C. Adamo, V. Barone, *J. Chem. Phys.* **110**, 6158 (1999) (PBE0); F. Weigend, R. Ahlrichs,
   *Phys. Chem. Chem. Phys.* **7**, 3297 (2005) (def2-TZVP).
5. E. Caldeweyher, S. Ehlert, A. Hansen et al., *J. Chem. Phys.* **150**, 154122 (2019) (D4 dispersion).
6. R. S. Mulliken, *J. Chem. Phys.* **23**, 1833 (1955) (overlap population); I. Mayer, *Chem. Phys. Lett.*
   **97**, 270 (1983) (bond order, used only as a negative control).
7. C. Bannwarth, S. Ehlert, S. Grimme, *J. Chem. Theory Comput.* **15**, 1652 (2019) (GFN2-xTB).

## 12. Limitations

Reproduced from `report/results.json` (all twelve entries are binding on both documents):

1. **Model identity** - the object is Hap, a truncated model, not Egan. The straps, the tert-butyl substituents
   and the different backbone are absent (C24H20Ir2N4O4 vs C44H52N2O6), and no Egan calculation was performed.
   Transfer is limited to the shared Ir(N,O)4 chelate motif, and the residual 0.06 A cannot be attributed to a
   specific missing effect.
2. **Electronic scope** - only the supplied neutral singlet; no other spin state, no re-optimisation of the
   broken-symmetry solution, no spin-orbit coupling. Diamagnetism is only qualitatively consistent; no
   spin-state ordering or singlet-triplet gap is claimed.
3. **Local, not global, minimum** - seven analytic candidates screened by GFN2-xTB and one DFT starting point.
4. **Constrained character** - every member of both series is a constrained stationary point of the full PES,
   not a conformer. The 0 deg member is additionally a saddle (one imaginary mode at -461.29 cm-1, unstable
   restricted solution), and its broken-symmetry solution is a single point, never re-optimised.
5. **Energetics** - relative energies are electronic energies with no thermal correction. Thermochemistry
   (298.15 K, 1 atm, RRHO) exists only for the minimum; the 13.8 and 28.4 cm-1 modes lie outside the reliable
   RRHO range, so the absolute entropy and Gibbs energy carry extra uncertainty that does not cancel between
   structures.
6. **Partition dependence** - Mulliken overlap and fragment populations are basis-dependent and not a unique
   energy decomposition. The s and s-p channels differ substantially between r2SCAN-3c and PBE0 and the net
   Ir-Ir value changes sign, so only the magnitude and channel structure of the metal-metal term are robust,
   not its sign.
7. **Virtual orbitals** - only the ten lowest virtuals are quoted; diffuse higher virtuals give meaningless
   overlap values and are excluded, so the statement about the unoccupied side refers to that window.
8. **Diagnostic artifact** - the projected d-only effective Hamiltonian returned 30 eigenvalues for a
   10-orbital d space in one exploratory run; that output is treated as a diagnostic and is used in no
   conclusion.
9. **Incomplete cross-check** - the PBE0-D4/def2-TZVP frequency analysis
   (`job_469a6e6ef7d8487f976fccab3bb82c46`) was cancelled while its analytic-Hessian solver was still in the
   first displacement, so no PBE0 frequencies exist, and the broken-symmetry eclipsed solution was not
   re-optimised. The PBE0 geometry is a converged optimisation stationary point but not a frequency-verified
   minimum; all vibrational evidence rests on the r2SCAN-3c frequencies and single-point stability analysis.
10. **Failed attempts** - eighteen submissions failed or were cancelled before contributing any number
    (12 failed executions, 4 invalid requests, 2 cancellations): two ligand decks with impossible electron
    counts, three ORCA decks with unsupported OUTPUT-block keywords, seven analysis programs with coding
    errors, four invalid predefined-action requests, a superseded 2-aminophenol reference run and the cancelled
    PBE0 frequency job. All are recorded in the job status files.
11. **Finite orientational search** - four dihedral values plus the minimum are not an orientational surface,
    and the 13.8 cm-1 torsional softness means the missing Egan straps could shift the preferred angle.
12. **No bond-order assignment** - no unique Ir-Ir bond order is determined for either the model or the
    experiment; the Mayer index is reported only as a negative control and the withdrawn exploratory claim is
    kept separate from the final answer.
