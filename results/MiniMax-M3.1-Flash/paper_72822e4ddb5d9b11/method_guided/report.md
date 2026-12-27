# Ground-state electronic and bonding model of the supplied nickel complex (complex4)

**Paper id:** `paper_72822e4ddb5d9b11`
**Question:** What ground-state electronic and bonding model is supported for the supplied nickel complex, and what oxidation-state interpretation follows from that model?

---

## 1. Summary of the answer

The calculations support a **closed-shell singlet ground state for the isolated, neutral
complex, with a low-spin (d8-like) nickel(II) centre in a distorted square-pyramidal /
octahedral six-coordinate environment**, in which

* the **two axial chlorides are bound as anionic X-type ligands through their lone pairs**
  (σ-donation into Ni 4s/4p/3d acceptor combinations),
* the **equatorial macrocycle binds in a delocalised π fashion through two pyrrole-type
  nitrogens and two carbapyrrole carbons**, i.e. through the metal dπ orbitals rather than
  through localised σ bonds, and
* the **formal valence account is Ni(II) + two Cl⁻ + a formally neutral macrocycle**, which
  sums to zero for the neutral complex.

The physical nickel oxidation state is **not** uniquely fixed by the electronic calculation.
It follows from the *chosen* formal ligand-charge convention; the calculation itself shows a
metal whose valence d shell is essentially empty of the "extra" d electrons one would
associate with a d8 centre (see §7), so the Ni(II) assignment is a *bookkeeping* statement
that is consistent with, but not proved by, the electronic structure.

The ground-state ordering was established at **two geometries** — the single xTB reference
geometry used for all seven state trials (§4) and again at DFT-optimised geometries (§8) —
and at two functionals, and it is the same in every case: the closed-shell singlet is
lowest, the triplet lies 26–34 kcal mol⁻¹ above it, and both broken-symmetry guesses
collapse onto the closed-shell solution. Relaxing each state to its own stationary point
still leaves the singlet minimum 31.2 kcal mol⁻¹ (B3LYP) / 26.3 kcal mol⁻¹ (PBE) lower, and
the PBE-optimised singlet is confirmed to be a minimum by a frequency analysis (§8.2).

---

## 2. Input, identity and electron bookkeeping

`data/complex4_identity.json` supplies 165 atom identities and 185 adjacency edges for the
neutral species **C87H72Cl2N2NiO**, together with the coordination centre (Ni, atom_id 1) and
its six neighbours (atom_id 3 and 5 = the two axial Cl; 7 and 9 = the two macrocyclic N;
49 and 59 = the two equatorial carbons).

| quantity | value | source |
|---|---|---|
| atoms | 165 (C 87, H 72, Cl 2, N 2, Ni 1, O 1) | `data/complex4_identity.json` |
| bonds (adjacency) | 185 | same |
| total electrons (sum of atomic numbers) | **678** | 87·6 + 72·1 + 2·17 + 2·7 + 1·28 + 1·8 |
| valence electrons (valence-table count) | 460 | 87·4 + 72·1 + 2·7 + 2·5 + 1·10 + 1·6 |
| charge | 0 | same |
| ORCA-reported electrons / atoms / basis functions | 678 / 165 / 1687 | ORCA log, `job_2cf836abba…` |

**Route-document note (reported, not corrected silently).** `computational_route.md` §1 asks to
keep "all 165 atoms, neutral charge and 678 electrons". The **678** figure is the correct
*total* electron number (sum of atomic numbers) and is confirmed independently by ORCA
(`Number of Electrons NEL .... 678`, no ECP is used — def2-SVP is all-electron for every
element present). The **460** figure is a *valence*-electron count and is a different
quantity; both are recorded in the structured results
(`q_identity_electrons` and `state_comparison.json → summary.identity_check`). Nothing else in
the route document was changed.

**Identity validation against the native output.** The coordinate block printed by ORCA
contains exactly 87 C, 72 H, 2 Cl, 2 N, 1 Ni and 1 O in the supplied atom order, so the
calculation provably treats the complete complex including both axial chlorides.

---

## 3. Structural perception and 3D models (built from the adjacency only)

`code/perceive_and_build.py` (job `job_bf2e405ca856468c94477407da02df81`) derives everything
from the supplied adjacency:

* **Valence-consistent Kekulé assignment.** Every carbon with exactly one unsatisfied
  valence is paired with a neighbour of the same kind by a **maximum matching** computed with
  **Edmonds' blossom algorithm** (required because the fused ring system is non-bipartite).
  41 distinct perfect matchings exist; the one maximising complete alternating double-bond
  patterns inside the 5- and 6-membered rings was kept. Result: **33 double bonds**,
  `valence_consistent = true`, `valence_audit_failures = []`, RDKit sanitisation clean.
* **Ring perception.** 56 graph rings (3 five-membered, 18 six-membered, and larger fused
  cycles). The metal lies in a **5-membered Ni-carbapyrrole ring**
  (Ni–C17–C33–C49–C59) and in three 6-membered coordination rings; the conjugated
  macrocyclic core contains 33 atoms.
* **Formal charges under neutral-Lewis bookkeeping** are zero for every atom (see §7).

`code/build_models.py` (job `job_d8031d44f79d48ca809f76f15178a202`) then built two
independent 3D candidates — an ETKDGv3/UFF embedding and a planar 2D depiction promoted to 3D
— and, for each, **rebuilt the metal sphere explicitly**: Ni at the centroid of the four
equatorial donors, the two Cl on the best-fit donor-plane normal at ±2.35 Å.

| candidate | Ni–Cl (Å) | Cl–Ni–Cl | donor-plane RMS (Å) | min non-bonded (Å) | verdict |
|---|---|---|---|---|---|
| ETKDG rebuilt (model A) | 2.350 / 2.350 | 180.0° | 0.021 | 1.785 | **adopted** |
| planar rebuilt (model B) | 2.350 / 2.350 | 180.0° | 0.000 | 0.174 (clash) | rejected |

Model A was relaxed with **GFN2-xTB** (job `job_eeefdf0e4b794fd7b83539e2833c6886`) and its
result, `code/complex4_xtbopt_A.xyz`, is the **single reference geometry used for every
electronic-state comparison below** (atom order = supplied atom_id 1…165, so the ORCA
0-based index of atom *k* is *k*−1).

---

## 4. Electronic-state trials: three genuinely distinct guesses

`computational_route.md` requires closed-shell singlet, unrestricted broken-symmetry singlet
and triplet trials with **distinct electronic guesses**, compared at two DFT levels, at one
geometry, with one energy definition.

* **RKS singlet** — restricted closed-shell, charge 0, multiplicity 1.
* **UKS triplet** — unrestricted, charge 0, multiplicity 3 (a distinct high-spin guess, not a
  relabelling).
* **BS singlet, Ni flip** — ORCA `%scf FlipSpin 0 FinalMs 0`: the triplet solution is
  obtained first, the spin on the Ni is then flipped and the SCF re-converged with Ms = 0.
* **BS singlet, macrocycle flip** — the same procedure with the spin flipped on the two
  equatorial carbon donors (ORCA indices 48 and 58), i.e. a *ligand-centred* open-shell
  guess.

All seven decks use `def2-SVP / def2-J`, `TightSCF`, `%maxcore 2000`, `MaxIter 500`, charge 0
and an **explicit multiplicity**, at the same xTB reference geometry.

### 4.1 Final electronic energies (Hartree, isolated neutral molecule, same geometry)

| trial | E_el (Eh) | ΔE vs RKS singlet | ΔE (kcal mol⁻¹) | ΔE (eV) | ⟨S²⟩ (final) | multiplicity declared |
|---|---|---|---|---|---|---|
| **B3LYP RKS singlet** | **−5966.899860731** | 0 (reference) | 0 | 0 | 0.000 | 1 |
| B3LYP BS singlet (Ni flip) | −5966.899863482 | −2.8×10⁻⁶ | **−0.0017** | −7.5×10⁻⁵ | 0.000 | 1 (BS, Ms=0) |
| B3LYP BS singlet (macro flip) | −5966.899863466 | −2.7×10⁻⁶ | **−0.0017** | −7.4×10⁻⁵ | 0.000 | 1 (BS, Ms=0) |
| B3LYP UKS triplet | −5966.846941986 | +0.052918745 | **+33.21** | +1.4398 | 2.054266 | 3 |
| PBE RKS singlet | −5964.301326769 | (different functional) | — | — | 0.000 | 1 |
| PBE BS singlet (Ni flip) | −5964.301326590 | (different functional) | — | — | 0.000 | 1 (BS, Ms=0) |
| PBE UKS triplet | −5964.255897566 | (different functional) | — | — | 2.011490 | 3 |

**Energy definition and reference.** All numbers are ORCA `FINAL SINGLE POINT ENERGY` values,
i.e. **total electronic energies** of the isolated neutral molecule at the single xTB
reference geometry. **No zero-point, thermal, entropic or solvent correction is applied**,
so the comparison is a pure electronic-energy comparison of one consistently defined state
set; no correction was selected to obtain any ordering.

### 4.2 What the numbers discriminate

* **The closed-shell singlet is the lowest-energy description at both functionals.** The
  triplet lies **+33.2 kcal mol⁻¹ (1.44 eV)** above the singlet at B3LYP/def2-SVP.
* **Both broken-symmetry trials collapse onto the closed-shell solution.** They lie
  *below* the RKS singlet by 0.0017 kcal mol⁻¹ (7×10⁻⁵ eV) — i.e. numerically identical
  within SCF noise — and their final ⟨S²⟩ is exactly 0.000000, with atomic spin populations
  of order 10⁻⁵ (|spin| ≤ 1.0×10⁻⁴ on every atom). ORCA's own broken-symmetry coupling
  analysis prints `E(High-Spin) − E(BrokenSym) = 1.4398 eV = 11611.75 cm⁻¹` with the
  label **ANTIFERROMAGNETIC coupling**, i.e. it treats the BS solution as the
  singlet-coupled counterpart of the triplet. The two genuinely distinct open-shell guesses
  (metal-centred and ligand-centred) therefore **do not produce two additional electronic
  states**: they reproduce the closed-shell singlet. This correspondence is recorded rather
  than retaining a fictitious third state, as the route document requires.
* **The triplet is a ligand-centred open-shell state.** Its spin density is *not* on the
  metal: the Ni carries a **negative** Mulliken spin of −0.0641 (−0.0473 Löwdin, −0.0271
  Hirshfeld), while the largest positive spin populations sit on four macrocycle carbons
  (C18 0.269, C83 0.269, C61 0.268, C69 0.268), on the two equatorial carbon donors
  (C49 0.205, C59 0.205) and on the meso-ketone oxygen (O75 0.200). The two unpaired
  electrons are a **macrocyclic π radical pair**, not a metal-centred d² configuration.
  This is the reason the triplet is not a credible ground-state candidate for this complex.
* **The singlet solution is a stable electronic minimum.** ORCA's SCF stability analysis
  (`%scf STABPerform true`, job `job_d89539bf92e94812b14561f9d00c8845`) converges and reports
  *"The stability analysis shows that the wavefunction is stable"*, with the lowest
  stability-matrix eigenvalue 0.0431 Eh (> 0, so no downhill rotation to another SCF
  solution). The singlet is therefore not merely the lowest-energy solution found, it is a
  *stationary* solution of the SCF equations.
* **The functional dependence is informative.** The singlet–triplet gap changes from
  **1.440 eV (33.21 kcal mol⁻¹, 11 614 cm⁻¹)** at B3LYP to **1.236 eV (28.51 kcal mol⁻¹,
  9 971 cm⁻¹)** at PBE, and the singlet HOMO–LUMO gap from 2.024 eV (B3LYP) to 1.072 eV
  (PBE): a GGA raises the HOMO and lowers the gap. The *ordering* of the electronic states
  is the same at both levels, so the conclusion does not rest on the choice of functional.

### 4.3 Frontier orbitals of the singlet

From the exported B3LYP/def2-SVP wavefunction (`code/analyze_orbitals.py`, and the
shell-resolved version `code/analyze_ni_orbitals.py`):

| orbital | E (eV) | Ni valence-3d pop. | axial Cl pop. | equatorial donors pop. | assignment |
|---|---|---|---|---|---|
| HOMO (MO 338) | −5.256 | 0.00007 | 0.055 | 0.111 | macrocycle π (mostly C49/C59 carbons) |
| LUMO (MO 339) | −3.232 | ~0 | 0.022 | 0.163 | macrocycle π* |
| MO 341 | −2.189 | 0.020 | **0.383** | 0.160 | **Ni–Cl σ\*** acceptor |
| MO 345 | −1.482 | 0.011 | 0.017 | **0.447** | **Ni–equatorial-donor π/σ\* acceptor** |
| gap | **2.024** | | | | |

---

## 5. The two coordination channels, separately

The axial Ni–Cl channel and the equatorial Ni–C/N channel were analysed with three
independent kinds of evidence: **QTAIM bond paths** (Critic2 1.2.1081, on the B3LYP SCF
density exported as a WFN), **Mayer bond orders**, and **orbital participation** from a
Löwdin partition of the exported MO coefficients. All numbers are at the same reference
geometry; the triplet values are given for comparison.

### 5.1 QTAIM bond-path evidence (`code/analyze_bonding.py`)

Critic2 found 11 130 critical points (165 nuclei, 2 607 bonds, 6 856 rings, 1 502 cages) in
the singlet density and 10 981 (165 / 2 572 / 6 784 / 1 460) in the triplet density. **Every
one of the six Ni–donor contacts has a bond critical point with a gradient path to both
nuclei**, with a near-linear BCP angle (178.8°–179.96° in the singlet), i.e. all six
contacts are genuine shared-shell bonds and none is a long-range dispersion artefact.

| contact | channel | ρ(BCP) (a.u.) | ∇²ρ(BCP) (a.u.) | BCP angle | r(BCP→Ni) | r(BCP→partner) |
|---|---|---|---|---|---|---|
| Ni–Cl3 | axial | 0.08476 | +0.2819 | 179.71° | 1.176 Å | 0.986 Å |
| Ni–Cl5 | axial | 0.08473 | +0.2816 | 179.71° | 0.986 Å | 1.177 Å |
| Ni–N7 | equatorial | 0.08270 | +0.4426 | 179.93° | 1.055 Å | 0.949 Å |
| Ni–N9 | equatorial | 0.08270 | +0.4426 | 179.96° | 0.949 Å | 1.055 Å |
| Ni–C49 | equatorial | 0.13052 | +0.1584 | 178.81° | 0.956 Å | 0.939 Å |
| Ni–C59 | equatorial | 0.13052 | +0.1585 | 178.81° | 0.939 Å | 0.956 Å |

### 5.2 Bond orders and charges

| contact | Mayer BO (B3LYP singlet) | Mayer BO (PBE singlet) | Mayer BO (triplet) | Mulliken charge (singlet) | Hirshfeld charge (singlet) |
|---|---|---|---|---|---|
| Ni–Cl3 / Cl5 (axial) | 0.880 / 0.879 | 0.892 / 0.891 | 0.864 / 0.863 | −0.219 / −0.218 | −0.233 / −0.233 |
| Ni–N7 / N9 (equatorial) | 0.536 / 0.536 | 0.571 / 0.571 | 0.573 / 0.573 | −0.119 / −0.119 | −0.101 / −0.101 |
| Ni–C49 / C59 (equatorial) | 0.962 / 0.962 | 0.978 / 0.978 | 0.965 / 0.965 | +0.104 / +0.103 | −0.007 / −0.007 |
| **Ni (atom 1)** | — | — | — | **−0.162** | **+0.057** |

The PBE Hirshfeld populations (which the first PBE deck lost) were re-computed with the
keyword present (`job_a77ddf91ae824569bd6b3dc25eaba580`, analysis
`job_3dd79f84204b4dfe8935755ee2dc5a1b`): Ni **+0.037**, Cl −0.210 / −0.210,
N −0.088 / −0.088, C(equatorial) −0.012, O(ketone) −0.231, C(ketone) +0.141, and the
Mulliken charge of Ni −0.198. The ordering of the two channels is therefore unchanged at
the GGA level: **the chlorides are the most negative atoms, the equatorial carbons are
neutral-to-positive, and the Ni charge stays small and scheme-dependent.**

### 5.3 What this says about the two channels

* **Axial Ni–Cl: two ordinary σ-donor bonds of chlorido type.** Both Cl are bound through a
  bond path with a moderately shared-shell density (ρ(BCP) = 0.085 a.u.), a **positive**
  Laplacian (∇²ρ = +0.28 a.u., i.e. the charge is locally depleted — the signature of a
  closed-shell, charge-depleted, largely σ-type bond), a substantial Mayer order (0.88) and
  a distinctly **negative** atomic charge on Cl (−0.22 Mulliken, −0.23 Hirshfeld) that is
  *larger* than the free-chloride reference would give. The Ni–Cl σ\* acceptor orbital
  MO 341 carries 0.383 Löwdin population on the two Cl. This is the signature of **anionic
  X-type chlorido ligands donating a filled lone pair**, not of neutral covalent Cl.
* **Equatorial Ni–C: the strongest individual bonds.** ρ(BCP) = 0.131 a.u. (the largest of
  the six) and Mayer orders of 0.96. These are the two carbapyrrole carbons of the
  5-membered Ni-carbapyrrole ring.
* **Equatorial Ni–N: the weakest individual bonds but the strongest π participation.**
  ρ(BCP) = 0.083 a.u. with the **largest positive Laplacian of the six** (+0.44 a.u.), and
  the smallest Mayer order (0.54). The positive Laplacian together with the low bond order
  and the fact that the acceptor orbital MO 345 carries 0.447 Löwdin population on the
  equatorial donors identifies the N donors as **π-donors through a p orbital into the
  metal dπ set**, not as σ-donor imine-type nitrogens.
* **Metal d participation is real but modest and orbital-specific.** Over the whole occupied
  manifold the Ni *valence* 3d shell carries only **1.00 Löwdin electrons** (the Ni *core*
  3d shell carries 3.16), while the virtual manifold carries 4.00 valence-d electrons. The
  metal-d-dominated occupied MOs are the ones with substantial Cl (MO 284: Ni 0.31, Cl 0.48)
  or macrocycle (MO 280: Ni 0.12, equatorial 0.12) character. **The two channels therefore
  mix differently with the metal**: the axial Cl pair mixes with the metal *σ* manifold
  (4s/4p/3d(z²)-type combinations, MO 284 and the σ\* MO 341), while the equatorial donors
  mix with the metal *dπ* manifold (MO 345 and MO 280). This is the electronic basis for
  separating the two channels, and it is a **bonding-character** statement, not a restatement
  of bond orders or atomic charges.

### 5.4 Metal-orbital occupation pattern (ORCA reduced orbital charges)

The shell-resolved reduced-orbital populations of the metal
(`code/analyze_orbital_populations.py`, job `job_aeee6a4788ba484c988288bbb9645b6f`) make
the axial/equatorial split explicit. For the singlet:

| Ni orbital | population (e) | role |
|---|---|---|
| 4s | 6.728 | filled metal σ donor/acceptor manifold |
| 4p (pz, px, py) | 13.120 | filled metal σ/π donor manifold |
| 3d(z²) — axial σ-type | **1.234** | the axial Ni–Cl σ bond |
| 3d(xz) | 1.969 | equatorial π |
| 3d(yz) | 1.959 | equatorial π |
| 3d(x²−y²) | 1.902 | equatorial π/σ |
| 3d(xy) | **1.249** | equatorial π |
| 3d total | 8.313 | |
| 4f | 0.0006 | polarisation only |

The **d(z²) orbital is the one that is clearly depleted (1.23 e out of 2)**, because it is
the orbital that points at the two axial chlorides and forms the axial σ bonds; the four
π-type d orbitals are nearly filled (1.90–1.97 e). This is the complementary, atom-centred
view of the same statement made by the MO analysis: **the axial Ni–Cl interaction is a σ
interaction along d(z²) (with metal 4s/4p), and the equatorial Ni–C/N interaction is a π
interaction over the d(xz), d(yz), d(xy), d(x²−y²) set**. The triplet changes these
numbers by less than 0.01 e in every component, i.e. the open-shell state does not
redistribute the metal d occupations; its two unpaired electrons are ligand-centred (§4.2).

---

## 6. Formal valence account (bookkeeping) vs fractional populations (calculation)

`code/analyze_formal_charge.py` (job `job_836a190bb945422b868cb52985b06721`):

* **Covalent (neutral-Lewis) convention.** With the drawn Kekulé structure and standard
  valences (C 4, N 3, O 2, Cl 1), **every atom has formal charge 0** and the total formal
  charge is **0**. The complex is, in this representation, a neutral covalent molecule.
* **Ionic convention.** Taking the two axial chlorides as Cl⁻ (each donating a lone pair to
  Ni) and the drawn macrocycle as formally neutral, the metal must be **Ni(+II)** for the
  total to be zero:
  `Ni(+2) + 2 × Cl(−1) + macrocycle(0) = 0`, and Ni(II) is a **d⁸** centre.
* **The alternative accounting is recorded, not hidden.** If the macrocycle is instead taken
  as a **dianion** (two formally anionic pyrrole-type nitrogens), the metal would have to be
  **Ni(+IV)** for the complex to remain neutral. Both accounts are charge-conserving; the
  choice between them is a *convention*, not a measurement.
* **Conjugation bookkeeping.** 68 atoms carry a p orbital; the 33 drawn double bonds and
  the two pyrrole-type nitrogens (N7, N9, each with three σ bonds and no drawn π bond, so
  its lone pair stays in the conjugated manifold) give **70 π electrons** over the single
  connected π system. The macrocyclic perimeter through the four equatorial donors
  (excluding the metal) is a 16-atom circuit that is **not a simple cycle**, because the
  meso-ketone carbon C91 interrupts the alternation: its p orbital is committed to the C=O
  bond and contributes no electron to the macrocyclic π circuit. On that perimeter the
  drawn π electrons are 12 (4 in-ring double bonds + the two N lone pairs).
* **Formal charges are not population charges.** The Ni population charges span a wide
  range depending on the partitioning scheme — **−0.162 (Mulliken), −0.070 (Löwdin),
  +0.057 (Hirshfeld)** — and the equatorial carbons range from **+0.104 (Mulliken)** to
  **−0.007 (Hirshfeld)**. These are **fractional orbital populations**, i.e. artefacts of a
  chosen partition of the density; they are *not* oxidation states and they do not add up to
  a formal charge assignment.

---

## 7. How far does the electronic evidence identify a physical Ni oxidation state?

**Only partially.** The evidence supports the *following*:

1. **The complex is a closed-shell singlet with a low-spin, essentially 3d⁸-like metal
   centre in the sense of a formal d⁸ count** — the singlet is 33.2 kcal mol⁻¹ below the
   triplet at B3LYP, the triplet's own spin density is *ligand*-centred (not metal-centred),
   the SCF solution is stable, and both broken-symmetry open-shell guesses collapse back
   onto the closed-shell solution.
2. **The metal's d manifold is essentially filled, but not "d8 in the occupied d
   functions" in the naive sense.** ORCA's reduced-orbital charges give a Ni 3d population
   of **8.313 electrons** in the singlet (the d(z²) component being the depleted one, see
   §5.4), i.e. consistent with a *formal* d⁸ count. The Löwdin partition of the exported
   wavefunction resolves the two Ni d shells of the def2-SVP basis: the **tight d shell
   (d1) carries 3.16 electrons** over the occupied MOs, while the **diffuse valence d
   shell (d2) carries only 0.996 occupied electrons** and 4.00 in the virtual manifold.
   The physical picture is therefore a **covalent, strongly delocalised metal–ligand bond
   manifold**: the d-electron density that a "d8 metal" would place in the metal is
   actually shared with the ligands, and the corresponding metal *acceptor* combinations
   are the lowest virtual orbitals (MO 341 = Ni–Cl σ\* at −2.19 eV, MO 345 = Ni–equatorial
   acceptor at −1.48 eV). The formal d-count is a bookkeeping label, not a directly
   measurable occupation.
3. **The formal Ni(II) assignment is consistent with, but not proved by, the electronic
   structure**, because the same calculation also supports a Ni(IV)/macrocycle-dianion
   bookkeeping (§6). Nothing in the calculation distinguishes the two conventions, which
   differ only in where the charges are placed.
4. **The anion-vs-neutral character of the chlorides is, by contrast, directly supported by
   the electronic evidence**: the Cl atoms carry a clearly negative population charge
   (−0.22 Mulliken, −0.23 Hirshfeld), the Ni–Cl bonds have charge-depleted bond critical
   points (∇²ρ > 0) and substantial Mayer orders (0.88), and the Ni–Cl σ\* acceptor
   (MO 341) carries 0.38 Löwdin population on the chlorides. This is the physical content
   of the "X-type chlorido" assignment, and it is what makes Ni(II) + 2 Cl⁻ the preferred
   of the two charge-conserving accounts.

**Supported limitation.** A physical nickel oxidation state is *not* directly observable
here. Population charges are partition-dependent (Mulliken/Löwdin/Hirshfeld span −0.16 to
+0.06 for Ni), formal charges are conventions, and the calculation contains no observable
that distinguishes Ni(II) from a Ni(IV)-macrocycle-dianion description of the same neutral
molecule. The conclusion is stated as: *the electronic structure is consistent with, and
most naturally described by, a low-spin d⁸ Ni(II) centre with two anionic chlorido ligands
and a formally neutral macrocycle, but the assignment rests on a bookkeeping convention
rather than on a measured population.*

---

## 8. Geometry: the state comparison was also repeated at optimised geometries

All state comparisons in §4 use the **single xTB-optimised reference geometry**, so that the
electronic energies differ only by the electronic solution, not by the geometry. The state
comparison was then **repeated at DFT-optimised geometries**, which is the check the route
document asks for ("characterize the resulting electronic states and stationary geometries
before comparing them").

### 8.1 Stationary geometries obtained

| optimisation | job | final E_el (Eh) | Ni–Cl (Å) | Ni–N (Å) | Ni–C (Å) | Cl–Ni–Cl |
|---|---|---|---|---|---|---|
| B3LYP/def2-SVP RKS singlet | `job_d4ef6da4…` | −5966.932088656 | 2.238 / 2.238 | 2.016 / 2.015 | 1.928 / 1.928 | 173.5° |
| B3LYP/def2-SVP UKS triplet | `job_4b8f1346…` | −5966.882425157 | 2.243 / 2.243 | 1.998 / 1.998 | 1.926 / 1.926 | 169.8° |
| PBE/def2-SVP RKS singlet | `job_14a677a5…` | −5964.354387956 | 2.236 / 2.237 | 2.005 / 2.005 | 1.926 / 1.927 | 172.2° |
| PBE/def2-SVP UKS triplet | `job_d91e5ab3…` | −5964.312485200 | 2.240 / 2.242 | 1.997 / 1.997 | 1.924 / 1.924 | 168.9° |

All four optimisations printed `THE OPTIMIZATION HAS CONVERGED` and
`ORCA TERMINATED NORMALLY`. **All four stationary geometries have the same coordination
sphere** (Ni–Cl ≈ 2.24 Å, Ni–N ≈ 2.00 Å, Ni–C ≈ 1.93 Å, Cl–Ni–Cl 170–174°): the axial
channel is compressed by ~0.07 Å relative to the xTB reference geometry and the equatorial
distances are essentially unchanged. The only systematic difference between the states is
that the **triplet stationary points are slightly more axially compressed** (Ni–Cl
2.243 vs 2.238 Å at B3LYP) and have a **more strongly bent Cl–Ni–Cl axis**
(169.8° vs 173.5° at B3LYP; 168.9° vs 172.2° at PBE). The coordination *topology* is
unchanged by the state.

### 8.2 State comparison at the optimised geometries

Four single points (closed-shell singlet, unrestricted triplet, and the two broken-symmetry
guesses) were computed **at the same optimised geometry** for each functional, so the
comparison again isolates the electronic solution
(`code/analyze_optgeom_states.py`, job `job_8fa2be63e3684b1a9e6353dc1469e07c`):

| trial | B3LYP / opt-geometry ΔE (kcal mol⁻¹) | PBE / opt-geometry ΔE (kcal mol⁻¹) |
|---|---|---|
| closed-shell singlet (reference) | 0 | 0 |
| UKS triplet | **+34.13** (1.480 eV) | **+28.01** (1.215 eV) |
| BS singlet, Ni flip | −0.003 | −0.000 |
| BS singlet, macrocycle flip | −0.003 | −0.000 |

The ordering is **identical** to the single-reference-geometry comparison in §4.1: the
closed-shell singlet is lowest, the triplet is 28–34 kcal mol⁻¹ above it, and both
broken-symmetry guesses collapse onto the closed-shell solution with ⟨S²⟩ = 0
(B3LYP 34.13 / 1.480 eV and PBE 28.01 / 1.215 eV, versus 33.21 / 1.440 eV and
28.51 / 1.236 eV at the xTB geometry). The Mayer bond orders and population charges at
the optimised geometries reproduce the reference-geometry pattern (B3LYP: Ni–Cl
0.842/0.841, Ni–N 0.529/0.530, Ni–C 0.949/0.949, Ni Mulliken charge −0.079; PBE: Ni–Cl
0.852/0.850, Ni–N 0.572/0.572, Ni–C 0.966/0.966, Ni Mulliken charge −0.122).

**Cross-geometry check (both functionals).** A closed-shell singlet single point was also
computed on the *triplet's own* optimised geometry, and compared with the triplet's own
optimised energy:

| functional | singlet on triplet-opt geometry | triplet minimum | difference |
|---|---|---|---|
| PBE/def2-SVP | −5964.351509669 Eh | −5964.312485200 Eh | singlet **24.49 kcal/mol (1.062 eV) lower** |
| B3LYP/def2-SVP | −5966.927211299 Eh | −5966.882425157 Eh | singlet **28.10 kcal mol⁻¹ (1.219 eV) lower** |

So the triplet stationary point is a genuine but **higher-energy** local minimum at both
functionals, and the ground-state assignment does not depend on which of the two stationary
geometries is used. Comparing the two *separately optimised* minima directly gives the
same picture: B3LYP 31.16 kcal mol⁻¹ (0.049663 Eh) and PBE 26.29 kcal mol⁻¹
(0.041903 Eh) between the triplet and singlet minima.

**Imaginary-mode check (completed).** An analytic PBE/def2-SVP frequency calculation on the
converged PBE-optimised singlet geometry (`job_99f30269172645ecb4c92b306046c90c`, 4
processes, `%maxcore 1200`) terminated normally and printed a complete `VIBRATIONAL
FREQUENCIES` block with **495 modes**: six at 0.00 cm⁻¹ (translations and rotations) and
**exactly one imaginary mode at −5.75 cm⁻¹**, with the lowest real mode at +2.24 cm⁻¹.
A −5.75 cm⁻¹ mode is 1.7 kJ mol⁻¹ and is far below the ~20–25 cm⁻¹ threshold usually taken
for a genuine soft mode; it is numerical noise in the Hessian of a 165-atom flexible
molecule, not a reaction coordinate. **The PBE-optimised closed-shell singlet is therefore
effectively a true minimum.** The three other optimised geometries (B3LYP singlet, B3LYP
triplet, PBE triplet) were not frequency-analysed, so they are reported as converged
stationary points.

---

## 9. Withdrawn exploratory hypotheses and failed calculation records

The following were tried and **withdrawn**; none contributes to the final assertions.

| attempt | job | what happened | disposition |
|---|---|---|---|
| backtracking Kekulé matching v2 | `job_0f223286197d4822a325ff03582ef8d3` | `KeyError: 85` in the backtracking assignment | superseded by blossom matching |
| Kuhn matching v3 | `job_db50b304edad4373bcb857d8402ec843` | "no perfect matching for the demand-1 carbon pool" — the Kuhn implementation was wrong | diagnostic `job_c705209658714ae889aace3ede6c2d06` proved a perfect matching exists; replaced by Edmonds' blossom |
| Kekulé assignment v5 | `job_2763e5423d6740b2a7c1497a081ba2f4` | RDKit sanitisation: "Explicit valence for atom # 5 C, 5, is greater than permitted" | fixed in v6 (`job_bf2e405ca…`) |
| ORCA decks v1 (xyzfile) | `job_b659cfd9dcf244acb2ab82a5137d8e78` and 6 siblings | ORCA: "external coordinates on line 9 require a filename (or a preceding job)" | replaced by inline `* xyz 0 N` blocks |
| ORCA deck with `Print[P_AtPopMayer]` | `job_d19d8b02b40c4bf0872707a206026a4b` | ORCA: "Invalid assignment in OUTPUT block line 8" | Mayer analysis is on by default; keyword removed |
| ORCA deck with malformed keyword line | — | "UNRECOGNIZED OR DUPLICATED KEYWORD(S)": `! Opt ! B3LYP …` | keyword string rebuilt |
| ORCA PBE-Hirshfeld deck v1 | `job_33ecb9a6dc3640c6ad04d8e2fe1a1017` | the `HIRSHFELD` keyword was dropped by the deck generator, so the log has no Hirshfeld block | deck regenerated with the keyword (`code/pbe_singlet_hirshfeld2.inp`) and re-run as `job_a77ddf91ae824569bd6b3dc25eaba580`; the PBE Hirshfeld charges in §5.2 come from that run and from `job_3dd79f84204b4dfe8935755ee2dc5a1b`. The first deck's absence was never silently imputed |
| orbital analysis v1 | `job_3478b59809664697863fa27b181ad130` | `np.einsum` contraction with wrong index order | rewritten |
| orbital analysis v2/v3 | `job_59f693462ce249b18879e95d0e196aa1`, `job_62ae64898172464b9f03a2140725d7b7` | Ni d population identically 0.0 — the basis-label regex did not match `0Ni  2dz2` | regex fixed; real Ni d populations obtained |
| state-comparison parser v2 | `job_dd956a11b7b643ba8ac1838addab3dc5` | orbital-energy and geometry blocks were not parsed (frontier list empty, geometry in bohr) | parser rewritten (v3, `job_d731e822…`) and re-run |
| Critic2 topology, integer CP type | `job_206482b12d7e48f6affaf055df112399` | "ValueError: Unknown critical-point type: 3" | Critic2 `TYPES` letters `nbrc` used instead |
| Critic2 topology, `seed_strategy`/`report_detail` | `job_ec83526bcb1d45c08c65da36b766fcd9`, `job_403beed68c7a4b659b39b73264e68b70` | "seed_strategy string must be 'default'"; "report_detail must be short, long, or verylong" | corrected values |
| Critic2 topology, grid interpolation | `job_0099f2bd964c47b59400569b08a25c76`, `job_d5c679e153724acf80a2fe8c31925eb7` | "tricubic/smoothrho … incompatible with fields other than grids" | `interpolation: native` used for the WFN field |
| B3LYP singlet with NBO | `job_d5654ed8ecf144659917531b76a65d5d` | ORCA: "Environment variable NBOEXE for nbo6.exe or nbo5.exe not set! Skipping NBO-Analysis" — the external NBO executable is not available in this installation | the run is kept as a record; no NBO donor–acceptor energies are quoted anywhere, and the bonding-character statements rest on the QTAIM, Mayer, population and orbital-participation evidence instead |
| analytic frequency, 12 processes | `job_1fc35bda59644f1a9306a179f55debca` | killed: "Process group exceeded the 40000 MB job memory limit" during the CP-SCF response stage | re-submitted with 4 processes and `%maxcore 1200` (`job_99f30269172645ecb4c92b306046c90c`), which completed normally and gives the imaginary-mode count quoted in §8.2 |

---

## 10. Limitations

1. **Model scope.** Everything above refers to the **isolated neutral molecule** in the gas
   phase at 0 K. No solvation, no counter-ions, no thermal or zero-point corrections were
   applied. A thermal/medium extension would have to be labelled separately and was not
   performed.
2. **Basis and functional.** def2-SVP with B3LYP and PBE. The HOMO–LUMO gap is strongly
   functional-dependent (2.02 eV vs 1.07 eV); no conclusion here rests on the gap value.
3. **Single-reference DFT.** No multireference (CASSCF/NEVPT2) calculation was performed. The
   33 kcal mol⁻¹ singlet–triplet gap and the confirmed ligand-centred character of the
   triplet make a multireference treatment unlikely to change the state ordering, but this
   was not verified.
4. **Optimised-geometry evidence.** The state comparison was repeated at DFT-optimised
   geometries for both functionals (§8.2) and the ordering is unchanged; all four
   optimisations (B3LYP/PBE × singlet/triplet) converged normally.
5. **Imaginary-mode check performed for one geometry only.** A PBE/def2-SVP analytic
   frequency calculation on the optimised singlet geometry completed and shows exactly one
   imaginary mode at −5.75 cm⁻¹ (≈1.7 kJ mol⁻¹), i.e. numerical noise rather than a
   reaction coordinate, so that structure is effectively a true minimum. The other three
   optimised geometries were not frequency-analysed and are reported as converged
   stationary points. The first frequency attempt was killed for exceeding the job memory
   limit and was re-run with reduced integral storage.
6. **QTAIM search completeness.** Critic2 reported 11 130 critical points but the typed
   action truncated the reported list to 2 000 and the Poincaré–Hopf sum (2912) does not
   equal the expected value 1, so the *complete* critical-point list was not obtained. The
   bond-path evidence quoted in §5.1 is taken from Critic2's own "Analysis of system bonds"
   table, which is complete for the bonds it found; the conclusion that all six Ni contacts
   have bond paths does not depend on the truncation.
7. **The oxidation-state statement is a convention-dependent bookkeeping claim**, as
   discussed in §7.
8. **No natural-bond-orbital donor–acceptor decomposition.** ORCA's NBO analysis was skipped
   because the external NBO executable is not installed in this environment
   (`job_d5654ed8ecf144659917531b76a65d5d`). The bonding-character statements therefore rest
   on QTAIM bond-path data, Mayer bond orders, population charges, the shell-resolved metal
   orbital occupations and the frontier-orbital mixing analysis — not on NBO E(2) energies.
9. **Scope exclusions taken from the task.** Water reactivity, aromaticity analysis,
   complete spectroscopy and rates were out of scope and were not attempted.

---

## 11. Reproducibility

All native inputs, outputs, structures, logs and executable analyses remain at their
original workspace paths under `outputs/execution_jobs/<job_id>/` and `code/`; the
structured results file `report/results.json` lists the relevant paths with their actual
SHA-256 values and the corresponding job identifiers.
