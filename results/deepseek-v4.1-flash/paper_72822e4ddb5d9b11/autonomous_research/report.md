# Ground-state electronic and bonding model of the nickel carbaporphyrinoid complex C87H72Cl2N2NiO

**Object.** The neutral 165-atom complex supplied as `data/complex4_identity.json`
(composition C87H72Cl2N2NiO, 678 electrons, coordination centre Ni with six neighbours:
two axial chlorides and the four equatorial macrocycle donors N7, N9, C49, C59). Only atom
identities and adjacency were supplied — no coordinates, bond orders, spin state or
oxidation-state label. A meso carbonyl (C91=O75) and a heavily alkylated, fused
carbaporphyrinoid framework are present.

**Covalently bound, nearly neutral, d⁸ nickel in a closed-shell singlet.** The ground state
is a closed-shell singlet (0.00 kcal/mol) with the lowest triplet 34.45 kcal/mol and the
lowest quintet 75.10 kcal/mol above it at a common geometry; the solution is stable against
wavefunction breaking and a broken-symmetry singlet collapses back onto it. The two
**Ni–C(carba) bonds are the shortest and most covalent** metal–ligand interactions
(1.89–1.91 Å; BCP total energy density H = −0.051 hartree/bohr³, |V|/G = 1.58), the two
**Ni–N bonds are strong but predominantly dative** (2.00 Å; H = −0.005, |V|/G = 1.04; NBO
finds no Ni–N two-centre bond, only lone-pair donation worth 140 kcal/mol per N), and the
two **axial Ni–Cl bonds are the weakest and most ionic** (2.16–2.20 Å; H = −0.012,
|V|/G = 1.15). The frontier orbitals are macrocycle π orbitals (Ni 3d weight 0.1 % in the
HOMO); the Ni 3d manifold lies 4.4 eV below the HOMO and is spread over 17 occupied MOs.
Consequently the *ionic* nickel charge is not +2: every population partition gives −0.08 to
+0.22 e. The formal oxidation state is therefore a bookkeeping convention; the calculated
electronic structure is that of a **d⁸, nearly neutral, strongly covalent nickel(II)**
centre, and the Ni(III)-radical and Ni(IV)-dianion readings are excluded by the
closed-shell, radical-free, d⁸ electronic structure.

---

## 1. Building a 3D model from identity and adjacency alone

No geometry template was assumed. The adjacency graph was used directly:

1. Ni and its six bonds were removed and the two three-coordinate N atoms (N7, N9) were
   temporarily protonated, giving a purely organic, closed-shell free base C87H74N2O.
2. A Kekulé assignment was obtained by maximum-cardinality matching on the 32
   π-demanding atoms (complete matching; 32 C=C pairs plus the C91=O75 carbonyl).
3. That organic fragment was embedded with RDKit ETKDGv3 (random seed 20261201), MMFF
   pre-minimised, the two pseudo-hydrogens deleted, Ni placed at the centroid of the four
   equatorial donors' best plane, and the two chlorides placed at ±2.40 Å along the plane
   normal.
4. The resulting model was optimised with GFN2-xTB (converged: gradient norm
   1.39 × 10⁻³ Eh/a₀). All DFT comparisons below use **this single geometry**, so every
   energy difference is a pure electronic (vertical) difference.

Geometry-quality checks (all bonds within normal ranges; no clashes): the four donors sit
within ±0.012 Å of a common plane, Ni lies in that plane, and the final PBE0 geometry
reproduces the same topology with slightly longer axial bonds.

| bond | GFN2-xTB (Å) | PBE0/def2-SVP (Å) |
|---|---|---|
| Ni–C49 (carba) | 1.893 | 1.910 |
| Ni–C59 (carba) | 1.894 | 1.910 |
| Ni–N7 | 2.004 | 1.997 |
| Ni–N9 | 2.005 | 1.998 |
| Ni–Cl3 (axial) | 2.163 | 2.204 |
| Ni–Cl5 (axial) | 2.163 | 2.204 |

Angles: N7–Ni–C49 = 177.4°, N9–Ni–C59 = 177.3° (two mutually *trans* N–Ni–C axes),
N7–Ni–N9 = 92.3°, C49–Ni–C59 = 87.1°, Cl3–Ni–Cl5 = 168.6° (PBE0: 172.4°) — a distorted
N₂C₂ square plane with a slightly bent Cl–Ni–Cl axis. Ni is displaced by 0.000 Å from the
N₂C₂ plane, i.e. no pyramidality.

## 2. Ground-state spin and electronic description

Single-point calculations on the common geometry, PBE0/def2-SVP with RIJCOSX and TightSCF
(UKS), all at charge 0:

| state | multiplicity | E (Eh) | ΔE vs S=0 (kcal/mol) | ΔE (eV) | ⟨S²⟩ |
|---|---|---|---|---|---|
| closed-shell singlet | 1 | −5964.751483 | 0.00 | 0.000 | 0.000 |
| triplet | 3 | −5964.696582 | +34.45 | +1.494 | 2.085 |
| quintet | 5 | −5964.631808 | +75.10 | +3.257 | 6.052 |
| broken-symmetry singlet (BrokenSym 1,1) | 1 | −5964.751486 | −0.002 | −0.0001 | 0.000 |

*Energy definition.* ΔE = E(state) − E(closed-shell singlet), same geometry, same method,
gas phase, no ZPE and no solvation. 1 Eh = 627.5094740631 kcal/mol = 27.211386245988 eV.
The scope is a vertical comparison at one geometry; the singlet–triplet separation at each
state's own PBE0-optimised geometry is 32.14 kcal/mol (section 7).

*Discrimination.* The closed-shell singlet is separated from the triplet by 34.45 kcal/mol
(1.49 eV) — far outside the accuracy of the method for a spin gap, so the ordering is not
marginal. Three independent checks support it:

- the S=0 wavefunction passes ORCA's stability analysis (lowest stability-matrix
  eigenvalue +0.0346 Eh, all eigenvalues positive, "the wavefunction is stable");
- the deliberately broken-symmetry singlet (BrokenSym 1,1, initial AFM guess) relaxes to
  ⟨S²⟩ = 0.000000 and an energy identical to the closed shell within 2.7 × 10⁻⁶ Eh
  (0.002 kcal/mol), i.e. no symmetry-broken diradical solution exists at this geometry;
- a different functional (r2SCAN-3c) reproduces the ordering and gives a slightly smaller
  gap of 28.90 kcal/mol, so the result is not a PBE0 artefact.

The S=0 state has a 2.30 eV HOMO–LUMO gap, and both frontier orbitals are macrocycle
π/π* orbitals (HOMO: 90.3 % C, 4.9 % Cl, **0.1 % Ni 3d**; LUMO: 72.6 % C, 11.3 % N,
10.8 % O, 0.0 % Ni 3d). There is no low-lying metal-localised acceptor.

*Parity argument.* With 678 electrons only odd total multiplicities are possible. A
single Ni(III) d⁷ centre cannot exist on its own: it would require a second unpaired
electron elsewhere (a ligand radical) to give an even electron count. This is exactly the
"Ni(III) + ligand radical" alternative, and it is what the broken-symmetry test searched
for and did not find.

## 3. The two coordination environments: physical bonding character

Three independent bond-order/energy-density schemes, computed on the same S=0 density, agree
on the ordering **Ni–C > Ni–Cl > Ni–N**:

| bond | d(Ni–L) (Å) | Mayer BO (ORCA) | Wiberg index (NBO) | ρ(BCP) (e/bohr³) | ∇²ρ | H(BCP) (hartree/bohr³) | \|V\|/G | ε |
|---|---|---|---|---|---|---|---|---|
| Ni–C49 | 1.893 | 0.958 | 0.756 | 0.1313 | +0.148 | **−0.0509** | **1.58** | 0.003 |
| Ni–C59 | 1.894 | 0.958 | 0.756 | 0.1311 | +0.148 | −0.0507 | 1.58 | 0.003 |
| Ni–Cl3 | 2.163 | 0.870 | 0.746 | 0.0853 | +0.278 | −0.0119 | 1.15 | 0.004 |
| Ni–Cl5 | 2.163 | 0.870 | 0.746 | 0.0854 | +0.278 | −0.0119 | 1.15 | 0.004 |
| Ni–N7 | 2.004 | 0.517 | 0.437 | 0.0830 | +0.440 | −0.0051 | 1.04 | 0.064 |
| Ni–N9 | 2.005 | 0.517 | 0.437 | 0.0828 | +0.440 | −0.0051 | 1.04 | 0.064 |

QTAIM descriptors use V = ¼∇²ρ − 2G and H = G + V at the (3,−1) critical point; H < 0 with
|V|/G > 1 indicates shared-shell (covalent) character, H ≈ 0 with |V|/G ≈ 1 indicates a
closed-shell interaction. All six Ni–ligand BCPs are bond paths in the QTAIM topology
(165 nuclei, 194 bond critical points, 30 ring critical points, Poincaré–Hopf sum 1), so
the six-coordinate description is topologically complete.

**Equatorial carbaporphyrin environment — two different bond types.**

*The Ni–C(carba) bonds are genuinely covalent.* They are the shortest Ni–ligand bonds,
have the highest bond orders in all three schemes, the highest BCP density, the most
negative total energy density and the largest |V|/G (1.58), and near-zero ellipticity
(0.003, i.e. locally cylindrically symmetric shared density). NBO describes them as
two-centre two-electron σ bonds with 45 % Ni / 55 % C character, the Ni hybrid being
s(22.9 %)p(17.5 %)d(59.6 %) — predominantly 3d — while the carbon hybrid is
s(24.6 %)p(75.4 %) with no d contribution. The carbon remains a normal four-valent sp²
centre (it also carries σ bonds to C33/C55 and a π bond to C55/C67, NBO occupancies 1.53),
so the metal–carbon bond is an ordinary organometallic σ bond, not a dative contact.
Consistently, each Ni–C σ orbital donates strongly into the *other* Ni–C σ* orbital
(E(2) = 35.9 kcal/mol in each direction), the signature of two mutually *trans* strong-field
σ donors.

*The Ni–N bonds are strong but dative.* Their bond orders are roughly half those of the
Ni–C bonds, their BCP density is the lowest, their |V|/G is 1.04 (essentially the
closed-shell limit) and their ellipticity is twenty times larger (0.064), so the shared
density is weak and anisotropic. The decisive evidence is the NBO Lewis structure: it
contains **no Ni–N bond orbital**. The two N atoms are three-coordinate (2 C + Ni) with no
hydrogen and carry a lone pair of occupancy 1.653 that is delocalised into two empty Ni
hybrids, LP*(4) (92 % p) and LP*(5) (s 27.6 %, p 70.0 %). Second-order perturbation
energies are 52.4 + 86.1 = 138.5 kcal/mol for N7 and 50.3 + 88.3 = 138.6 kcal/mol for N9
into those two hybrids, plus about 1.5 kcal/mol each into a Ni–C σ* orbital (140.0 and
140.1 kcal/mol in total per nitrogen), and the two acceptor hybrids end up with 0.301 and
0.295 e — i.e. about 0.6 e has been transferred from the two nitrogens into the metal. The Ni–N interaction is therefore a
strong lone-pair (σ-donor) dative bond with substantial charge transfer, but it is not a
shared electron-pair bond in the Lewis sense. This is the same qualitative pattern as a
porphyrin's "pyrrolenine" N donors, and it explains why the Ni–N distance (2.00 Å) is
longer than the Ni–C distance despite the nitrogens being better σ donors: the N lone pair
is donated into a *metal* acceptor orbital rather than being shared.

**Axial chloride environment — weak, largely ionic, but not purely electrostatic.**
The two Ni–Cl bonds are 0.27–0.30 Å longer than Ni–C, have intermediate bond orders
(Mayer 0.87, Wiberg 0.746) and BCP density (0.085 e/bohr³), and a small negative total
energy density (H = −0.012, |V|/G = 1.15) that places them between the covalent Ni–C and
the closed-shell Ni–N extremes. NBO gives them 29.8 % Ni / 70.2 % Cl character with a
Ni hybrid of s(13.3 %)p(51.4 %)d(35.3 %), and each Cl retains three lone pairs
(occupancies 1.975, 1.950, 1.941). Their Mulliken/Loewdin/Hirshfeld/NPA charges
(−0.44/−0.23/−0.46/−0.46 per Cl) are far from −1: the axial chlorides are only about
0.2–0.5 e anionic, so "two Cl⁻ ligands" is itself an idealisation. The Cl–Ni–Cl angle
(168.6° at the xTB geometry, 172.4° at the PBE0 geometry) shows the axial pair is not
strictly linear, consistent with weak, non-directional bonding.

## 4. Where the nickel 3d electrons actually are

Ni 3d is **not** a set of five discrete metal orbitals. The Mulliken reduced population per
MO of the S=0 state gives a Ni 3d weighted mean energy of **−9.99 eV** with a spread of
1.56 eV, i.e. 4.37 eV *below* the HOMO (−5.61 eV). Seventeen occupied MOs carry more than
5 % Ni 3d and 62 carry more than 1 %; the largest single Ni 3d weights are 34.3 %
(MO 278, dyz), 29.4 % (MO 285, dxy), 24.2 % (MO 284, dx2−y2), 22.3 % (MO 292, dz2) and
20.1 % (MO 305, dz2), each of which is 40–65 % carbon. The metal is therefore strongly
delocalised into the macrocycle π system: the "d manifold" is a set of metal–ligand
hybrid orbitals, and the only Ni-dominated *virtual* orbitals are LUMO+2 (39.5 % Ni 3d,
38 % Cl) and LUMO+6 (39.6 % Ni 3d), i.e. Ni–Cl σ*.

The Loewdin 3d populations of the S=0 state,

| dz² | dxz | dyz | dx²−y² | dxy | total 3d |
|---|---|---|---|---|---|
| 1.669 | 1.487 | 1.906 | 1.469 | 1.938 | **8.469** |

are all partially occupied — a direct signature of strong covalency rather than of a
crystal-field configuration. The least occupied is dx²−y² (1.469), the orbital that points
at the four equatorial donors, and dz² (1.669), the orbital that points at the two weak
axial chlorides, is also low; the in-plane non-bonding dxy (1.938) is the most occupied.
This is the ordering expected for a d⁸ ion in a tetragonally elongated six-coordinate field
with strong equatorial and weak axial donors.

The NBO Lewis structure makes the same point in integer language: Ni carries nine core
orbitals (17.99 e) plus **three essentially pure 3d lone pairs** (occupancies 1.98381,
1.98033, 1.97886; each 100 % d) plus its share of the four σ bonds (2.80 e), giving
26.73 e on Ni and a Lewis-structure charge of +1.27; its 3d content is 7.34 e. Three
non-bonding d pairs plus four σ bonds is the textbook d⁸ pattern; a d⁶ (Ni(IV)) centre
would have only two non-bonding d pairs.

## 5. Formal valence bookkeeping versus fractional populations

**Bookkeeping.** The composition fixes the electron count (678) but not the oxidation-state
partition: for a neutral molecule, charge balance q(Ni) + q(Cl₂) + q(macrocycle) = 0 and
electron balance are the *same* equation. With the conventional two chloride anions the
admissible pairings are

| q(Ni) | q(Cl₂) | q(macrocycle) | formal d count | ligand electron parity |
|---|---|---|---|---|
| 0 | −2 | +2 | d¹⁰ | even |
| +2 | −2 | 0 | d⁸ | even |
| +3 | −2 | −1 | d⁷ | **odd (radical)** |
| +4 | −2 | −2 | d⁶ | even |

Any of the even-electron rows conserves charge and electrons; only the electronic structure
can choose between them. The choice is *not* free, because the atom count constrains the
ligand: the complex retains 72 hydrogens, exactly **two fewer than the free-base formula
C87H74N2O** (the two N–H hydrogens that the build step had to add to make a closed-shell
organic fragment), and the ligand fragment C87H72N2O has nuclear charge 616, i.e. 616
electrons in the neutral-atom count. Two limiting readings of the missing two hydrogens
follow: they left as **protons**, leaving the ligand a **dianion** (618 e) and forcing
**Ni(IV)**; or they left as **hydrogen atoms with their electrons retained** by the ligand,
leaving it **neutral** (616 e) and requiring only **Ni(II)**. The familiar
"carbaporphyrin dianion + Ni(II)" pairing is *not* available for this stoichiometry — a
dianionic ligand necessarily carries Ni(IV) here. The deprotonation reading therefore lands
on Ni(IV), which is exactly why the electronic structure has to be tested rather than assumed.

**Calculated populations** (S=0, PBE0/def2-SVP, same geometry):

| fragment | formal (Ni(II) row) | Mulliken | Loewdin | Hirshfeld | NPA (PBE1PBE) |
|---|---|---|---|---|---|
| Ni | +2 | −0.030 | −0.078 | +0.044 | +0.217 |
| 2 × Cl (axial) | −2 | −0.439 | −0.229 | −0.461 | −0.457 |
| macrocycle C87H72N2O | 0 | +0.469 | +0.307 | +0.416 | +0.240 |

None of the partitions reproduces the ionic ideal. Nickel is **neutral to within ±0.22 e**,
the two chlorides retain only 0.23–0.46 e each, and the macrocycle is mildly *positive*, not
dianionic. The Gaussian natural electron configuration for Ni is
`[core] 4S(0.36) 3d(8.46) 4p(0.97) 4d(0.01)` — a 3d population of 8.46 with a strikingly
large 4p population, i.e. the metal's valence density is hybridised, not ionic.

**The distinction that matters.** The fractional 3d population (8.47 by Loewdin, 7.34 by
the NBO Lewis partition) and the fractional charge (≈0) are *measurements of the calculated
density*. The formal oxidation state is an *integer bookkeeping convention* that depends on
how the four polar metal–ligand bonds are partitioned. The two levels of description agree
only in the limit of ionic bonding, which this molecule is far from:
about 1.8–2 e of ligand/chloride density has been donated into the metal relative to the
Ni²⁺/2Cl⁻/L⁰ ionic limit.

## 6. How far the evidence identifies a physical nickel oxidation state

The evidence identifies the oxidation state in the following, limited sense:

1. **Spin/configuration:** d⁸-like closed shell (three non-bonding 3d pairs, 3d population
   7.3–8.5, singlet 34.45 kcal/mol below the triplet, stable against symmetry breaking).
   This is inconsistent with d⁷ (Ni(III)) and with d⁶ (Ni(IV)).
2. **Radical character:** none. The broken-symmetry singlet collapses to the closed shell,
   and every spin population in the S=0 state is zero to machine precision. The only
   open-shell description of a Ni(III) centre (metal radical plus ligand radical) is
   therefore excluded, as is the doublet Ni(III) description on parity grounds.
3. **Charge:** the metal is not +2 in the density; it is ≈0 to +0.2. The formal +2 is
   realised only as a *covalent* bookkeeping convention in which the macrocycle is neutral.
4. **Convention dependence:** shifting to another admissible convention changes the formal
   label without changing any computed observable. Hence no population or orbital analysis
   can return an integer oxidation state for this centre; the honest statement is that the
   *physical* state is a d⁸, nearly neutral, strongly covalent nickel centre, whose
   conventional formal label is Ni(II).

**Supported limitations.** (i) Formal oxidation states are not observables; only the electron
and spin densities are. (ii) Population partitions differ by up to 0.3 e on Ni and by more on
the chlorides, so a numerical charge cannot be used as an oxidation-state measurement.
(iii) A d⁸ count alone cannot distinguish "Ni(II) + neutral ligand" from "Ni(0) + dicationic
ligand" in principle; the latter is chemically implausible (the macrocycle would have to
carry +2), and nothing in the calculation supports it, but it is formally admissible.
(iv) The result is for one geometry, one conformer, gas phase, without relativity or
zero-point/thermal corrections; the singlet–triplet gap at the relaxed geometries
(32.14 kcal/mol) confirms the ordering but the absolute value is method-dependent
(r2SCAN-3c gives 28.90 kcal/mol).

## 7. Geometry relaxation (secondary check)

Both states were relaxed with PBE0/def2-SVP (tight criteria). At their own optimised
geometries the singlet is at −5964.770286 Eh and the triplet at −5964.719075 Eh, i.e.
ΔE(adiabatic, no ZPE) = 32.14 kcal/mol, slightly smaller than the vertical value
(34.45 kcal/mol). Both relaxations reached RMS gradients below 3 × 10⁻⁵ Eh/a₀ and maximum
gradients below 1.3 × 10⁻⁴ Eh/a₀; the step-based criteria of ORCA's *tight* setting were
still marginally unmet when the jobs were stopped, so these geometries are best described
as converged in energy and gradient but not certified as fully tight stationary points.
They are used only for this consistency check; every quantitative comparison in sections
2–6 uses the common GFN2-xTB geometry.

## 8. What was tried and did not work (kept distinct from the conclusions)

- **Ni(0)/ligand-dication and Ni(IV)/ligand-dianion as *serious* alternatives** — considered
  as bookkeeping rows only; neither is supported by the d count or the charge distribution.
- **Doublet Ni(III) calculation** (`code/complex4_sp_d0_doublet.inp`) — ORCA rejected
  charge 0, multiplicity 2 for 678 electrons ("multiplicity (2) is even and number of
  electrons (678) is even -> impossible"). The parity argument is therefore not merely
  pedagogical; a single-component Ni(III) description is not even representable.
- **Aromaticity-based electron counting (32π vs 30π)** — deliberately **withdrawn**. The
  task places aromaticity out of scope, and the ring system contains four quaternary sp³
  carbons (C28, C68, C74, C116) that interrupt cyclic π conjugation, so a single global π
  count is not a well-defined quantity here. No conclusion in this report depends on it.
- **PySCF independent LOBA/mLOBA oxidation-state analysis** — submitted but cancelled after
  ~6 h without producing output (the process consumed ~157 GB RSS); no result is claimed
  from it (`code/05_pyscf_crosscheck.py` retained as the attempt record).
- **Multiwfn on the ORCA `.wfx`** — Multiwfn refused the ORCA wavefunction ("does not
  contain basis function information"); `orca_2mkl` is not on the allowlist, so no Multiwfn
  bond orders exist. The ORCA-native Mayer analysis and the NBO Wiberg analysis cover the
  same ground.
- **critic2 atomic integration** — the QTAIM critical-point search, bond paths, topology and
  CPREPORT blocks completed, but the Lebedev atomic-integration stage was cancelled after
  several hours of no progress. No Bader charges are reported; the BCP data used here were
  fully printed before cancellation.
- **Gaussian route `PBE0`** — silently resolved to the PBE0DH double hybrid and produced no
  NBO analysis; the run was cancelled and repeated with `PBE1PBE` (the successful job).

## 9. Files

Native inputs and outputs are kept at their original paths, in particular
`outputs/execution_jobs/<job_id>/`. The main evidence files are the three ORCA logs
(`outputs/orca_s*_pbe0_def2svp.log`), the broken-symmetry and r2SCAN-3c job logs, the
Gaussian NBO log (`outputs/execution_jobs/job_ae36184575874bb1beff4f6ec3501c5c/stdout.log`),
the critic2 log (`outputs/execution_jobs/job_cc53dbc2144643ceb20b90f5a4907707/stdout.log`),
the two PBE0 optimisation logs, and the derived tables
`outputs/complex4_state_summary.json`, `complex4_population_table.csv`,
`complex4_ni_d_orbitals.csv`, `complex4_d_manifold_summary.json`,
`complex4_ni_bond_orders.csv`, `complex4_fragment_charges.json`,
`complex4_valence_bookkeeping.json`, `complex4_nbo_partition.json`,
`complex4_qtaim_summary.json` and `complex4_final_quantities.json`.
`report/results.json` gives the same conclusions with stable identifiers, definitions and
SHA-256 hashes.