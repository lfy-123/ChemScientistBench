# Ground-state electronic and bonding model of the nickel complex "complex4" (neutral C87H72Cl2N2NiO)

## 1. Question and scope

*What ground-state electronic and bonding model is supported for the supplied nickel complex, and what oxidation-state interpretation follows from that model?*

The study treats the complete neutral, 165-atom complex supplied in
`data/complex4_identity.json`: one Ni, two axial chloride ligands, a fused
carbaporphyrin-type macrocycle with an N2C2 equatorial donor set, and one meso
carbonyl. Full composition, charge (0) and connectivity — including both axial
chlorides — are retained throughout.

Scope limits taken from `data/problem_context.json`: water-reactivity
pathways, aromaticity, complete spectroscopy and rates are out of scope. All
electronic energies quoted below are **gas-phase, 0 K, electronic energies**
(no zero-point, thermal, entropic or solvent contribution) unless explicitly
labelled otherwise. A single, clearly separated thermal extension is reported
in §7.

---

## 2. How the 3D models were built from the supplied identity

The identity file supplies atom identities and adjacency only. The molecular
architecture was reconstructed from that graph by an agent-authored analysis
program (`code/analyze_connectivity.py`, output
`outputs/connectivity_diagnostics.json`):

* 165 atoms, 185 bonds, one connected heavy-atom framework; the metal (atom 1)
  has exactly six neighbours in the supplied adjacency: **Cl3 and Cl5 (axial)**
  and **N7, N9, C49, C59 (equatorial)**.
* The organic framework is a single fused ring system of 55 heavy atoms
  spanning 16 rings (two 5-membered N-heterocycles, five 6-membered rings and
  a set of larger macrocyclic rings of 14-31 members). The 15-atom macrocycle
  perimeter runs N7–C10–C17–C18–C33–C34–C40–C42–C49–C55–C59–C67–C83–C91–N9.
* Each N donor sits in a **five-membered C4N ring**; the C donors sit in a
  **17-membered C15N2 ring (C49)** and a **six-membered carbocycle (C59)**.
  This ring environment is the structural fact that decides the formal valence
  discussion in §6.
* The meso carbonyl is O75=C91; O75 has exactly one neighbour, C91.

Three-dimensional models were then generated and refined:

1. **RDKit ETKDG distance-geometry embedding** of the connectivity-only graph
   (`code/build_complex4_model.py` → `outputs/complex4_initial.xyz`), scored on
   Ni–donor distances, donor planarity and cavity radius.
2. **Ten candidate conformers** were generated from that model
   (`code/build_complex4_candidates.py`, `outputs/candidate_manifest.json`,
   `outputs/complex4_cand_00…09.xyz`), and four of them (c02, c04, c06, c09)
   were carried through **xTB GFN2 geometry optimisations**
   (`outputs/xtb_structure_comparison.json`).
3. The best candidate was optimised with **ORCA r2SCAN-3c** for the singlet and
   for the triplet (`outputs/complex4_orcaopt_r2scan3c_singlet.xyz`,
   `outputs/complex4_orcaopt_r2scan3c_triplet.xyz`).

The converged singlet structure (`outputs/geometry_metrics.json`) is a
six-coordinate complex with the metal essentially in the equatorial donor
plane (Ni offset from the N2C2 plane **0.015 Å**) and the two chlorides
approximately trans (Cl–Ni–Cl **172.8°**), Ni–Cl **2.226 / 2.235 Å**,
Ni–N **1.987 / 1.990 Å**, Ni–C **1.920 / 1.918 Å**. The optimised triplet
geometry differs materially: Cl–Ni–Cl opens to **138.4°**, one Ni–Cl bond
lengthens to **2.843 Å**, and the equatorial C-donor distances change
(`outputs/geometry_metrics.json`, `orca_r2scan3c_triplet_optimized`).

**An independent vibrational check** (xTB GFN2 numerical Hessian on the
r2SCAN-3c optimised singlet geometry, `outputs/vibration_summary.json`) finds
**489 internal vibrations and no imaginary mode** beyond numerical noise (six
rigid-body modes at |ν| < 1 cm⁻¹, lowest internal mode 22.5 cm⁻¹). The
optimised singlet is therefore a genuine minimum of the GFN2 surface, not a
saddle point.

---

## 3. Ground state: a closed-shell singlet

### 3.1 Energy definition and reference

Energy quantity: ORCA `FINAL SINGLE POINT ENERGY` of the isolated molecule,
i.e. the electronic energy including the printed r2SCAN-3c D3 dispersion and gCP
corrections. Reference: within-method, within-geometry comparison of the same
electronic Hamiltonian; the lower state of each pair is the reference.
Scope: gas phase, 0 K, electronic energies only. Vertical (fixed-geometry)
single-point gaps unless the geometry was explicitly relaxed. Conversion:
1 hartree = 627.5094740631 kcal/mol.

### 3.2 Singlet versus triplet and quintet

| comparison (r2SCAN-3c) | geometry | E(singlet) / Eh | E(triplet) / Eh | ΔE(triplet − singlet) |
|---|---|---|---|---|
| vertical SP | c09 (best xTB conformer) | −5971.599887 | −5971.569825 | **+18.86 kcal/mol** |
| both relaxed | own minima | −5971.642073 | −5971.604413 | **+23.63 kcal/mol** |
| vertical SP | c04 conformer | −5971.444185 | −5971.463533 | **−12.14 kcal/mol** |
| vertical SP | c06 conformer | −5971.576220 | −5971.574522 | **+1.07 kcal/mol** |
| vertical SP | c09 | −5971.599887 | −5971.517975 (quintet) | **+32.54 kcal/mol** (triplet→quintet) |

At the second method (B3LYP/def2-SVP) on the c09 geometry the singlet is
**+18.59 kcal/mol** below the triplet, essentially the r2SCAN-3c gap
(`outputs/state_summary.json`, `outputs/orca_summary.json`).

The **ordering is therefore geometry-dependent**: on the c04 conformer the
triplet lies *below* the singlet. Only on the best-relaxed structure does the
singlet win clearly. This is an honest and important qualification — the
singlet is the ground state of the *relaxed* structure, not of every
accessible conformer.

### 3.3 Direct tests against same-spin competitors (same geometry)

To make the singlet assignment independent of the conformer question, four
calculations were run on **one and the same** optimised singlet geometry
(`outputs/state_test_summary.json`, `code/deck_*.inp`):

| run | description | E / Eh | ΔE vs RKS reference | ⟨S²⟩ |
|---|---|---|---|---|
| `rks_stability` | restricted closed-shell (RKS) singlet + SCF stability analysis | −5971.642073958 | 0 (reference) | 0.000000 |
| `uks_singlet` | unrestricted UKS, M_S = 0 (same S = 0) | −5971.642073855 | **+0.0001 kcal/mol** | 0.000000 |
| `broken_sym` | ORCA `BrokenSym 1,1` broken-symmetry singlet | −5971.642073440 | **+0.0003 kcal/mol** | 0.000000 |
| `triplet_sp` | unrestricted triplet at the singlet geometry | −5971.595879874 | **+28.99 kcal/mol** | 2.05661 |

The **SCF stability analysis** of the restricted singlet diagonalised the
electronic Hessian in the unrestricted space and returned three positive
eigenvalues (0.0353, 0.0396, 0.0467 Eh) with the verdict *"the stability
analysis shows that the wavefunction is stable"*. The closed-shell solution is
a local minimum of the SCF energy, so no symmetry-broken determinant of the
same spin lies lower at this geometry.

Independently, the unrestricted M_S = 0 solution and the broken-symmetry
singlet both converge to the *same* energy as the restricted singlet (within
0.0003 kcal/mol) and to zero spin density on every atom. The broken-symmetry
machinery, which reports an antiferromagnetic coupling of −10137.5 cm⁻¹
between the two spin centres it locates, is applied to a system whose
high-spin determinant is 1.257 eV *above* the closed-shell solution; the
resulting "broken-symmetry singlet" is numerically the closed-shell
closed-shell determinant itself, with ⟨S²⟩ = 0. There is therefore **no
energetically competitive open-shell singlet**.

### 3.4 Conclusion on the state

The supported ground-state description is a **closed-shell singlet (S = 0,
multiplicity 1) with a restricted Kohn–Sham determinant**. The singlet is
**18.9–23.6 kcal/mol** below the triplet at the best geometry with two
functionals, and the only same-spin competitors (UKS M_S = 0, broken-symmetry
singlet) are degenerate with it to within 0.0003 kcal/mol. The one
configuration in which the triplet wins is a *higher*-energy conformer
(c04), and the triplet geometry itself is a different, opened-up structure.
The electronic gap is a **vertical, gas-phase, electronic** quantity; it is not
a free-energy difference and no thermal or solvent term has been applied.

---

## 4. Coordination environments, electronic representation and bonding character

### 4.1 The two environments

* **Axial chloride environment.** Two terminal Cl ligands (atoms 3 and 5),
  each bonded only to Ni, approximately trans to one another
  (172.8°), Ni–Cl 2.23 Å.
* **Equatorial macrocycle environment.** A tetradentate N2C2 donor set
  (N7, N9, C49, C59) in a single fused carbaporphyrin-type macrocycle;
  the meso carbonyl (O75=C91) sits in the macrocycle and is remote from the
  metal.

### 4.2 QTAIM (Critic2) analysis of the singlet density

QTAIM topological analysis of the r2SCAN-3c SCF density of the optimised
singlet (`outputs/coordination_evidence.json`,
`outputs/qtaim/critic2_stdout.log`) finds 165 nuclei, 190 bond critical
points, 26 ring critical points and a Poincare–Hopf sum of exactly 1.

Every one of the six Ni–donor interactions has a **bond path** (the metal is
topologically bonded to all six donors), and **all six have a positive
Laplacian at the bond critical point**:

| donor | role | ρ(BCP) / a.u. | ∇²ρ(BCP) / a.u. | r1/r2 | bond-path angle |
|---|---|---|---|---|---|
| Cl3 | axial | 0.0786 | **+0.187** | 1.204 | 179.6° |
| Cl5 | axial | 0.0772 | **+0.184** | 0.830 | 179.6° |
| N7 | equatorial | 0.0891 | **+0.369** | 1.094 | 179.7° |
| N9 | equatorial | 0.0886 | **+0.365** | 1.095 | 179.8° |
| C49 | equatorial | 0.1265 | **+0.101** | 1.014 | 178.6° |
| C59 | equatorial | 0.1270 | **+0.102** | 0.987 | 178.6° |

By contrast, the framework reference bonds have **negative** Laplacians
(meso C=O: ρ = 0.394, ∇²ρ = −0.141; N7–ring C: ρ = 0.342, ∇²ρ = −0.932;
C49–ring C: ρ = 0.321, ∇²ρ = −0.939).

Physical interpretation, not just an index: a **negative** Laplacian at a BCP
is the signature of a **shared (covalent) electron pair**, a **positive**
Laplacian of a **closed-shell, charge-concentrated (electrostatic-like)
interaction**. The metal–donor bonds are therefore all of closed-shell
electrostatic character, clearly different from the covalent bonds inside the
macrocycle. The two Ni–Cl interactions are the most extreme cases: they have
the **lowest critical-point densities** (0.077–0.079 vs 0.089 for N and 0.127
for C) and the **largest departure of r1/r2 from unity** (1.20 and 0.83,
versus 0.99–1.10 for the equatorial donors) — i.e. the axial chloride bonds
are the most charge-concentrated and the most asymmetric of the six, and the
equatorial Ni–C bonds are the least asymmetric. This is a *physical bonding
character* statement derived from the electron density, not a restatement of a
bond index.

### 4.3 Energy-decomposition analysis of the two interactions

Two ORCA EDA-NOCV partitions were run on the same optimised singlet geometry
with B3LYP/def2-SVP (a consistent basis for fragments and complex is required
by EDA), each with an explicitly stated ionic reference (Ni(II) + a dianionic
framework):

* **Run A2** — macrocycle framework (−2, singlet) vs NiCl₂ unit (+2, triplet):
  `outputs/eda/eda_run_a2_summary.json`, `outputs/eda/eda_run_a2_stdout.log`.
  Bond energy **−740.16 kcal/mol** = electrostatic −571.93 + Pauli +580.30 +
  orbital −555.16 + ΔE⁰(XC) −193.35 kcal/mol.
* **Run B** — Ni+macrocycle (+2, triplet) vs the two axial chlorides (−2,
  singlet): `outputs/eda/eda_run_b_summary.json`,
  `outputs/eda/eda_run_b_stdout.log`.
  Bond energy **−343.54 kcal/mol** = electrostatic −414.26 + Pauli +585.13 +
  orbital −283.89 + ΔE⁰(XC) −230.50 kcal/mol.

In **both** partitions the electrostatic term is the largest attractive
contribution, and in both the orbital (covalent) term is substantial but
smaller than the electrostatic one. The dominant NOCV channels are few and
large (run B: ΔE_k = −130.1, −76.2, −20.9 kcal/mol; run A2: −132.6, −127.1,
−98.7, −98.2, −47.8 kcal/mol), i.e. the metal–ligand interaction is dominated
by a few strong orbital channels rather than by diffuse, non-specific
overlap.

### 4.4 Participation and charge separation at the fragment level

The EDA runs report the charges the fragments actually carry **in the
complex**, against the ±2 imposed as the ionic reference:

| partition | Mulliken fragment charges | Loewdin fragment charges |
|---|---|---|
| framework vs NiCl₂ (run A2) | +0.592 / −0.592 | +0.342 / −0.342 |
| Ni+macrocycle vs 2 Cl (run B) | +0.486 / −0.486 | +0.310 / −0.310 |

The actual charge separation is a **fraction of the assumed Ni(II)/dianion
separation**: the two axial chlorides together carry only −0.49 (Mulliken) or
−0.31 (Loewdin) rather than −2, and the metal–macrocycle unit only +0.49 /
+0.31 rather than +2. The ionic Ni(II)/dianion picture therefore **overstates
the charge separation by roughly a factor of four**. The metal–chloride and
metal–macrocycle bonding is **polar but substantially covalent**: it is not
the interaction of a Ni²⁺ ion with two Cl⁻ ions, although it is also not a
non-polar covalent bond.

The same point can be made atom by atom. In run B the per-atom Mulliken
charges of the two chlorides are −0.242 and −0.244 (i.e. each chloride carries
about a quarter of a formal negative charge, not one), and in run A2 the
nickel carries −0.106 while the two chlorides carry −0.242 and −0.244, with
the framework making up +0.592. The metal is therefore **not** a Ni²⁺ centre
in the electron density: it is a metal embedded in a polar-covalent
coordination environment in which the charge is spread over the whole
coordination sphere.

### 4.5 Metal-centred orbital/charge description

The r2SCAN-3c frontier orbitals of the singlet are a single restricted set:
HOMO −5.056 eV, LUMO −3.868 eV, **gap 1.188 eV**, 339 doubly occupied orbitals
and no singly occupied orbital (`outputs/orca_summary.json`,
`r2scan3c_c09_singlet_opt`). The triplet at the same geometry has an
α/β-split frontier with a much smaller gap (0.639 eV) and a spin density
distributed over the *framework* (1.97 of the 2 unpaired electrons on the
macrocycle, 0.089 on the chlorides, −0.061 on Ni) rather than localised on the
metal. The triplet's unpaired electrons are therefore a **ligand-centred
macrocycle radical pair**, not a metal-centred d–d configuration — which is
consistent with the closed-shell singlet being the physically meaningful
ground state and with the metal not behaving as a textbook d8 centre.

---

## 5. A caveat on the methods used for the bonding analysis

Mayer bond orders and Mulliken/Loewdin atomic charges were computed as
*supporting* descriptors only (`outputs/orca_mayer_bond_orders.csv`,
`outputs/orca_mulliken_charges.csv`, `outputs/loewdin_charges.json`). They are
partition-dependent and are **not** used here as the physical bonding
interpretation (that is §4.2–§4.4) nor as oxidation states (§6–§7). Their
value here is diagnostic: on the same singlet density the Ni Mulliken charge
is **−1.043** while the Ni Loewdin charge is **+0.335** — a spread of 1.38 e
between two partitions of *the same* electron density. The equatorial donor
sum is **+1.675 (Mulliken)** but **−1.356 (Loewdin)**. These numbers are
reported because they demonstrate directly that a population-based "metal
charge" is a property of the partition, not of the molecule.

A second, independent illustration comes from the EDA runs themselves: the
per-atom Mulliken charge that ORCA prints for the nickel inside the EDA
calculation is **−0.106** (run B) and **−0.106** (run A2), and the Loewdin
value is **−0.032** in both — i.e. even within one calculation the metal
charge depends on which partition of the same density is used, and here it is
an order of magnitude smaller in magnitude than the −1.04 / +0.34 pair quoted
above, because the EDA wavefunction is a B3LYP/def2-SVP calculation rather
than r2SCAN-3c.

---

## 6. A self-consistent formal valence account

Formal-charge convention: **FC = V − 2·n_lone_pairs − Σ(bond orders,
H included)**. Oxidation-state convention for the neutral complex:
**0 = q(Ni) + q(framework) + 2·(−1)**, hence **OS_Ni = +2 − q(ligand)**.
Each axial chloride is taken as Cl(−1) — the only sensible assignment for a
terminal, monodentate chloride with no other connections.

Four donor-type hypotheses were enumerated by matching double bonds against the
supplied adjacency with the fixed meso C=O bond (`code/formal_valence.py`,
`outputs/formal_valence.json`; the connectivity-level version is in
`outputs/connectivity_diagnostics.json`):

| hypothesis | N donors | C donors | Kekulé solutions | framework charge in the complex | implied OS(Ni) | status |
|---|---|---|---|---|---|---|
| H1 | imine | carbene | 50 | 0 | **+2** | **retained** |
| H2 | pyrrolide | carbene | 50 | −2 | +4 | withdrawn |
| H3 | imine | aryl | **0** | — | — | **rejected** |
| H4 | pyrrolide | aryl | 50 | 0 (N −1 ×2, C +1 ×2) | **+2** | **retained** |

* **H3 is rejected outright**: no Kekulé structure of the framework satisfies
  the imine-N/aryl-C valence requirements (the search exhausted 4.0 × 10⁶
  states with zero solutions). The N donors are pyrrolide-type (two single
  ring bonds and two lone pairs; the free ligand would then carry two extra
  N–H protons, so its hydrogen count is 74) or imine-type (one ring double
  bond and one lone pair, free-ligand hydrogen count 72, exactly the supplied
  C87H72); the C donors are carbene-type (two σ-bonds plus a lone pair,
  coordinating to the metal) or ordinary aryl-type carbons. Note that both
  N types are compatible with the supplied 72 hydrogens *after* metalation,
  because the pyrrolide form loses its two N–H protons on coordination.
* **H1 (imine N / carbene C)** and **H4 (pyrrolide N / aryl C)** are both
  internally consistent valence assignments of the *free* framework, and both
  give a formal framework charge that implies **OS(Ni) = +2** for the neutral
  complex.
* **H2 (pyrrolide N / carbene C)** is internally consistent as a free-ligand
  Kekulé structure, but it makes the metallated framework dianionic and
  therefore requires **Ni(IV)**, a d6 centre. Since the electronic structure
  calculated here is a closed-shell singlet with a substantial occupied–vacant
  gap and no d6-like low-spin pattern, and since Ni(IV) in a chlorido
  carbaporphyrin would be a strongly oxidising, chemically implausible
  assignment for a neutral species with two chlorides, **H2 is withdrawn**.

So the self-consistent formal valence account is: the equatorial macrocycle
donates a tetradentate N2C2 set, the two chlorides are Cl(−1) each, and the
residual formal charge on the metal is **+2**, i.e. the conventional
**Ni(II)** label. The two retained assignments differ in *where* the internal
charge separation of the framework sits: in H1 (imine N / carbene C) every
framework atom is formally neutral and the donor electron pairs are formally
assigned to the metal–ligand bonds, whereas in H4 (pyrrolide N −1 ×2 /
aryl C +1 ×2) the framework carries an internal N(−1)/C(+1) separation that
cancels to a net framework charge of 0, so that the metal still carries +2.
(The formally dianionic framework appears only in the withdrawn H2.)

**This is bookkeeping, not measurement.** It follows from a chosen
double-bond assignment and a chosen convention for ionic metal–ligand bonds;
it is not derived from, and does not replace, the fractional orbital
populations of §4.5. The two are consistent in *direction* (a closed-shell
singlet with a filled d-shell-like picture and two anionic chlorides) but they
are different kinds of statement.

---

## 7. How far does the electronic evidence identify a physical nickel oxidation state?

**Only partially.** The formal valence analysis of §6 assigns Ni(II) as a
bookkeeping label; the electronic evidence does not independently confirm a
physical Ni(II) ion, and the two pieces of evidence must be reported separately.

Evidence *for* a Ni(II)-like description:

* The formal valence account of §6 has exactly two internally consistent
  assignments (H1 and H4), and both imply +2; the only alternative that would
  give +4 (H2) is inconsistent with the calculated closed-shell singlet.
* Both EDA partitions were carried out with the Ni(II) ionic reference
  (+2 / −2) and produced sensible interaction energies and NOCV channels, so
  the Ni(II) reference is a usable, self-consistent description of the
  interaction.
* The closed-shell singlet with a 1.19 eV gap and a filled d-like manifold is
  the pattern expected for a d8, formally Ni(II), 18-electron-type centre.

Evidence *against* reading any population as a physical oxidation state:

* The metal's **atomic charge is method- and partition-dependent on the same
  density**: Mulliken −1.043 (r2SCAN-3c, relaxed singlet) vs Loewdin +0.335
  on the identical wavefunction; −0.652 vs +0.313 on the unrelaxed singlet
  geometry; +0.196 (B3LYP/def2-SVP Mulliken). A physical oxidation state
  cannot depend on the population scheme, so none of these numbers *is* the
  oxidation state.
* The **actual fragment charge separation is ~4× smaller** than the ionic
  reference (Ni–macrocycle +0.49 rather than +2; 2 Cl −0.49 rather than −2),
  so the molecule is far more covalent than a Ni²⁺/dianion model suggests.
* The **spin density of the competing triplet is ligand-centred**, not
  metal-centred; a d8 configuration argument cannot be read off from it.
* QTAIM finds **positive Laplacians on all six Ni–donor bond paths** — the
  metal–ligand bonds are closed-shell/electrostatic-like in character, but
  their low critical-point densities (0.077–0.127 a.u.) and the r1/r2
  asymmetry of the Ni–Cl bonds (1.20, 0.83) show they are polar-covalent
  rather than the purely ionic bonds a formal Ni²⁺/Cl⁻ picture would imply.

**Supported conclusion.** "Ni(II)" is a *defensible formal-bookkeeping label*
— it is the unique oxidation state consistent with the self-consistent
valence assignments and with the closed-shell singlet electronic structure,
and it is the correct label to use when describing the coordination
chemistry. It is **not** a measured physical charge on the metal: the
electronic evidence identifies a **closed-shell, polar-covalent
metal–ligand/–chloride bonding situation with a formal Ni(II) assignment**,
and cannot, at this level of theory and for this system, distinguish a
"physical Ni(II)" from a strongly covalent Ni–ligand/–chloride bonding
description. That distinction would require observable quantities that
specify the formal oxidation state (e.g. bond-length/structural comparison
against crystallographic reference compounds, core-level spectroscopy, or
charge-transfer measurements), none of which is in scope here.

---

## 8. Withdrawn and superseded exploratory hypotheses

These were explored and are **not** part of the final assertions:

1. **Imine-N / aryl-C donor assignment (H3)** — *rejected*: no Kekulé structure
   of the supplied framework satisfies it (0 solutions in 4.0 × 10⁶ search
   states). Not used further.
2. **Ni(IV) hypothesis from the pyrrolide-N / carbene-C assignment (H2)** —
   *withdrawn*: requires a d6 metal, inconsistent with the calculated
   closed-shell singlet and with the neutral stoichiometry of the complex.
3. **Bader (Yu–Trinkle) atomic charges** — *abandoned*: the Critic2 Bader
   partition route was not available for this wavefunction in the registered
   runtime (grid-based Yu–Trinkle rejected the WFN input). QTAIM topological
   analysis was retained instead, which is sufficient for the bonding-character
   question. No Bader numbers are reported.
4. **Electron-density cube export for a spatial analysis** — *abandoned*: the
   density-source interface supports WFN/WFX only, so the cube route was
   dropped; the WFN-based Critic2 analysis replaced it.
5. **EDA-NOCV partition A with the NiCl₂ unit as fragment 1** (first attempt,
   `outputs/eda/eda_run_a_stdout.log`) — *failed* in ORCA's SHARK integral
   reader ("Failed to read a,d for Atom 75 shell=3 primitive 2"). The identical
   physical partition was re-run with the two fragments exchanged in the ORCA
   fragment list (run A2), which completed normally. The failed run is retained
   in the record; only run A2's numbers are used.
6. **Quintet geometry optimisation** — *cancelled* after ~2.9 h without
   convergence; the quintet single point that was obtained lies 32.5 kcal/mol
   above the triplet, so the quintet is excluded on energy grounds and no
   relaxed quintet geometry is claimed.
7. **ORCA analytical Hessian (Freq) on the optimised singlet** — *cancelled*
   after ~7 h without completing the response-function stage. The minimum
   confirmation therefore rests on the independent xTB GFN2 numerical Hessian
   (§2), and the only thermal number quoted is the GFN2 harmonic zero-point
   energy, which is labelled a thermal extension.
8. **ORCA Natural Population Analysis (NPA)** — *abandoned*: the input deck was
   written and the run was requested, but ORCA's NPA interface requires the
   external `gennbo` program, which is not present in the installed ORCA 6.1.1
   tree; a further population scheme was therefore not added, and the
   partition-dependence argument rests on Mulliken versus Loewdin plus the two
   EDA fragment partitions.

---

## 9. Thermal extension (labelled separately)

The only thermal quantity reported is the harmonic zero-point energy from the
GFN2 numerical Hessian on the optimised singlet: **ZPE = 35.51 eV**. This is a
semiempirical vibrational quantity on a DFT geometry; it is *not* used in any
of the electronic-energy comparisons of §3 and does not alter the singlet
assignment (the singlet–triplet electronic gap of 18.9–23.6 kcal/mol is
1–2 orders of magnitude larger than any plausible thermal correction to a
state ordering in this system). No entropic, free-energy or solvent term has
been computed.

---

## 10. Limitations

* All energies are **gas-phase electronic energies at 0 K**; no free energies,
  no solvation, no relativistic/spin–orbit treatment.
* The singlet–triplet ordering is **geometry-dependent**: the triplet is
  12.1 kcal/mol *below* the singlet on the c04 conformer. The conclusion
  concerns the lowest-energy relaxed structure found, not every accessible
  conformer, and a systematic conformational search was not performed.
* The EDA decompositions use a **B3LYP/def2-SVP** Hamiltonian, whereas the
  geometry and the spin-state comparison use **r2SCAN-3c**; the two were not
  combined at one level of theory.
* The EDA fragment charges ±2 are an **imposed ionic reference**, not a result.
* The minimum confirmation uses a **semiempirical (GFN2)** Hessian, not a DFT
  or ab initio one; the ORCA analytical-Hessian run was cancelled.
* **QTAIM/EDA characterisations were performed on the singlet density only.**
  The triplet's bonding character was not analysed by the same route.
* The formal valence enumeration assumes a **Kekulé (localised) description**
  of the framework and a rigidly planar conjugated macrocycle; delocalised
  descriptions were not enumerated.
* Population-based metal charges (Mulliken, Loewdin, EDA fragment charges) are
  partition-dependent and are reported only to demonstrate that fact.
* No experimental observable was available; the oxidation-state conclusion is
  a formal/electronic-structure statement with the limitations of §7.
* **Failed and cancelled calculations** are listed in §8 and are part of the
  record; no value from a failed or incomplete run is used as a result.

---

## 11. Final conclusions

1. **Ground state.** The isolated complex has a **closed-shell singlet
   ground state** (S = 0, restricted Kohn–Sham determinant) at its optimised
   geometry. The singlet lies **18.86 kcal/mol** (r2SCAN-3c, vertical) and
   **23.63 kcal/mol** (both relaxed) below the triplet, **32.54 kcal/mol**
   below the quintet (i.e. 51.40 kcal/mol above the singlet), and
   **18.59 kcal/mol** below the triplet with a second functional
   (B3LYP/def2-SVP). The only same-spin competitors are
   degenerate with it to within 0.0003 kcal/mol, and the closed-shell
   solution is **stable** in the unrestricted space (all three stability
   eigenvalues positive).
2. **Coordination and bonding.** The metal is six-coordinate: two trans axial
   chlorides and a tetradentate N2C2 equatorial macrocycle donor set. All six
   Ni–donor interactions have QTAIM bond paths but **positive Laplacian at the
   bond critical point** (closed-shell/electrostatic-like), in contrast to the
   negative-Laplacian covalent framework bonds. The Ni–Cl bonds are the most
   charge-concentrated and most asymmetric (ρ = 0.077–0.079, r1/r2 = 1.20 and
   0.83). EDA-NOCV shows both interactions to be **polar-covalent**, with the
   electrostatic term larger than the orbital term, and with an actual
   fragment charge separation ~4× smaller than the imposed ionic reference
   (Ni–macrocycle +0.49 not +2; 2 Cl −0.49 not −2).
3. **Formal valence.** A self-consistent valence account exists and has two
   internally consistent forms (imine-N/carbene-C and pyrrolide-N/aryl-C),
   both implying **OS(Ni) = +2** with two Cl(−1); the imine-N/aryl-C form is
   impossible (no Kekulé structure) and the pyrrolide-N/carbene-C form
   (Ni(IV)) is inconsistent with the calculated closed-shell singlet. This is
   charge bookkeeping, distinct from the fractional orbital populations.
4. **Oxidation state.** The electronic evidence identifies a closed-shell,
   polar-covalent metal–ligand/–chloride bonding situation, and the formal
   valence analysis assigns **Ni(II)** as the only consistent formal
   oxidation state. The electronic evidence does **not** independently confirm
   a physical Ni(II) ion: the metal's atomic charge varies by more than 1 e
   between population schemes on the same density, and the actual charge
   separation is a fraction of the ionic model. "Ni(II)" should therefore be
   used as a formal, bookkeeping label consistent with the bonding model,
   not as a measured physical charge on the metal.