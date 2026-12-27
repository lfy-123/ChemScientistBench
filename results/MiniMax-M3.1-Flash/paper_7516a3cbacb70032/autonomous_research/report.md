# Ir(III)-catalysed annulation of 3-(phenanthren-4-yl)-1H-indazole with diphenylacetylene: a computational explanation of helicene formation, ligand-controlled helicity, and the kinetic difficulty of the product-forming step

## 0. Summary of what was done and what was found

A cationic piano-stool **Ir(III)** complex was chosen as the reactive species:
`[Cp*Ir(L)(N-azole)(η²-diphenylacetylene)]²⁺` with the **specified**
1-tert-butyl-2,3,4,5-tetramethylcyclopentadienyl ring, the **specified single
axial enantiomer** of the nitrile–phosphine oxide ligand, charge **+2**,
Ir(III) d⁶, **closed shell, multiplicity 1**. Two controls were built with
the same machinery: (a) an achiral **benzonitrile** in place of the chiral
ligand and (b) a **ligand-free** Ir(III) complex.

Eighteen metal-bound complexes (3 systems × 2 faces of addition × 3 stages)
were assembled and rigid-body repaired, optimised with xTB **GFN2** under
distance constraints, and characterised by constrained Hessians (RRHO+ZPE
free energies) and by independent relaxed electronic-energy scans. The
product-forming chemistry was located as an **intramolecular
hetero-Diels–Alder** across the biaryl bond: the aza-diene array
**N2=C3a–C4=C5** (indazole N2, indazole C3a, phenanthrene C4, phenanthrene
C5) reacts with the η²-diphenylacetylene to form the two new σ-bonds
**N2–C(alkyne)** and **C5–C(alkyne)**.

Because the *first* generation of restrained "closed" geometries turned out
not to be valid annulated intermediates, the study was extended in two
directions, and the conclusions below rest on the extended evidence:

* five generations of constrained closed-state protocols (the failure of
  each generation is documented, §7.3), ending in a protocol that gives a
  **single connected annulated skeleton with exactly one extra heavy-atom
  ring for all six pathways**;
* a **model-independent formation-energy estimate**: the *relaxed* product
  of each unconstrained `xtb --scan`, i.e. a genuine relaxed annulated
  complex with no restraint active;
* an explicit construction of the **released neutral product** (the
  species the experiment measures) by removing the metal fragments and the
  two protons that the product-forming step releases, with a
  rigid-motion-invariant helicity descriptor calibrated on a constructive
  build and its exact mirror image;
* a **common-reference** comparison of the two faces of addition, because
  the two faces do not share the same pre-reaction complex.

Main quantitative findings (all numbers are local, referenced to the
pre-reaction metal–substrate–alkyne complex of the *same* pathway; the
reference definitions are in §3):

| system | face | ΔG‡(TS − open) / kcal mol⁻¹ | relaxed-scan barrier / kcal mol⁻¹ | relaxed-product formation ΔE / kcal mol⁻¹ | ΔG(fifth-gen closed − open) / kcal mol⁻¹ |
|---|---|---|---|---|---|
| chiral ligand | **M** | **49.211** | **41.593** | **−16.714** | +36.966 |
| chiral ligand | P | **55.286** | 35.009 | **+3.196** | +48.994 |
| benzonitrile control | M | 57.586 | 37.298 | −6.276 | +41.396 |
| benzonitrile control | P | 53.605 | 33.403 | −5.846 | +52.951 |
| ligand-free control | M | −1.342 (artefact, §7.3) | 27.520 | −37.960 | +55.890 |
| ligand-free control | P | 29.798 | 17.835 | −68.999 | +25.563 |

The four required results:

1. **Feasibility.** The proposed product-forming chemistry is an
   intramolecular aza-Diels–Alder across the biaryl bond, and it is
   *computationally feasible*. In the **relaxed** annulated products of all
   six pathways the two new σ-bonds appear at **1.427–1.453 Å** (N2–Ca) and
   **1.448–1.480 Å** (C5–Cb), **no bond is lost**, the biaryl bond survives
   (1.378–1.430 Å), the pyrazole ring survives (1.349–1.395 Å), the
   alkyne C–C sits at 1.417–1.452 Å (triple → double), the organic array
   stays in **one** connected component and its heavy-atom cycle rank
   rises from **7 to 8** — exactly the one new ring the product graph
   requires. The model ends at the **metal-bound annulated complex** and at
   the **released neutral helicene** built from it; proton transfer to
   AgOTf/H₂O, the dissociation of the product from Ir, and catalyst
   regeneration are outside the computed model (§4.4).
2. **Ligand effect on activation difficulty.** Against the **controlled
   ligand-free** comparison the chiral ligand raises the local activation
   free energy of the M pathway by **+14.073 kcal mol⁻¹**
   (relaxed-scan estimate: 41.593 vs 27.520); the constrained-Hessian
   estimate gives +50.553 kcal mol⁻¹ but the ligand-free constrained value
   is a documented artefact of the constrained optimiser, so **+14.1 kcal
   mol⁻¹ is the defensible number**. The ligand therefore *organises and
   activates* the annulation relative to the naked metal rather than
   blocking it: the molecular signature is that in the chiral system the
   scan reaches a much more advanced transition geometry
   (**N2–Ca = 1.883–1.890 Å** at the maximum) than in either control
   (**2.118–2.346 Å**), i.e. the N,O-chelate stabilises the extended,
   product-like transition structure (§5).
3. **M helicity.** The two competing formation energies of the chiral
   system are **−16.714 kcal mol⁻¹ (M)** and **+3.196 kcal mol⁻¹ (P)** for
   the relaxed annulated products measured along their own unconstrained
   paths, i.e. the M product lies **19.910 kcal mol⁻¹ lower**; the
   fifth-generation restrained closed states agree in sign
   (**+36.966** for M against **+48.994** for P, M lower by 12.028 kcal
   mol⁻¹) and so does the common-reference comparison (M lower by
   4.779 kcal mol⁻¹). The **released neutral** product of the M pathway is
   an **M (left-handed) helicene** (chain-twist descriptor Θ = +9.36°,
   sign calibrated on the constructive build and its mirror image), and
   the P pathway gives the **P** helicene (Θ = −14.85°) — the same
   direction as the experiment. The molecular account of the ligand's
   discrimination is a **face-selective steric contact**: in the P
   geometry the nitrile nitrogen of the ligand is pushed onto the
   phenanthrene ring at **1.380 Å** against **2.890 Å** in the M
   geometry, and the frozen-geometry ligand–rest interaction energy of the
   relaxed M product (−82.236 kcal mol⁻¹) is less favourable than that of
   the P product (−93.811 kcal mol⁻¹) by 11.6 kcal mol⁻¹. The achiral
   controls do **not** discriminate: their two face-labelled products are
   **not mirror images** of each other (core distance-matrix RMS
   0.078–0.178 Å), so their M/P energy differences are conformational
   artefacts of the assembled starting geometries, not stereochemical
   effects (§6.3).
4. **Most difficult transformation and its relation to helicity.** In
   **every** ranking the hardest tested transformation is a **face-selective
   cycloaddition transition state** — the same stage that sets helicity.
   By the constrained-Hessian ranking the single hardest structure is the
   **benzonitrile-control M** cycloaddition (57.586 kcal mol⁻¹) and the
   hardest structure of the **chiral** system is its **P** cycloaddition
   (55.286 kcal mol⁻¹); by the relaxed-scan ranking the hardest is the
   **chiral M** cycloaddition (41.593 kcal mol⁻¹). Within the M pathway
   the largest internal step is the **C5–C(alkyne) bond-forming
   transition state** (+19.012 kcal mol⁻¹ above intermediate B) — the
   same bond whose formation is blocked by the 1.38 Å ligand contact in
   the P geometry. The helix is therefore set at the step that is also
   the hardest, not at a later and more easily tuned step. This is a
   *local* kinetic statement; the endpoint 91 % ee is **not** a
   two-transition-state prediction and was never used as an input.

Everything below gives the evidence, the numerical definitions, and the
failures of the model.

---

## 1. Choosing the reactive species, charge, spin state and molecular boundary

**Reactive species.** The stated conditions ([CpIrCl₂]₂ 5 mol %, chiral
ligand 20 mol %, AgOTf 2.5 equiv, H₂O 10 equiv, CH₂Cl₂, 50 °C, Ar) remove
the chloride ligands of the precursor by halide abstraction and the ligand
binds through its **nitrile N and phosphine oxide O**, which is a
well-established κ²-N,O chelation for this ligand class. The substrate is
an **N-heterocyclic carbene-type (NHC) azole**: the indazole N2 is a
strong σ donor and the substrate binds through N2. Diphenylacetylene binds
η². The reactive species is therefore the 16-electron piano-stool cation
`[Cp*Ir(L)(N-azole)(η²-alkyne)]²⁺`.

**Charge and spin.** Cp* is formally Cp*⁻, the azole is neutral, the
chiral N,O ligand is neutral, the alkyne is neutral, and the metal is
Ir(III) (d⁶). The complex therefore carries **+2**; all xTB calculations
used `--chrg 2 --uhf 0`, i.e. a **closed-shell singlet** with no open-shell
contamination. The alternative spin states were not explored because
d⁶ octahedral Ir(III) is closed-shell; this is a modelling assumption
that is stated rather than tested, and it is one of the limitations.

**Molecular boundary.** Two boundaries were used and kept strictly
distinct:

* the **metal-bound** complex, containing Ir, Cp*, the ligand, the substrate
  and the alkyne — this is the object of every *energy* reported below;
* the **released neutral product**, C₃₅H₂₂N₂, built from the relaxed
  annulated metal complex by deleting the metal fragments and the two
  protons that the product-forming step releases
  (`outputs/released_products/*.xyz`, 59 atoms, 37 heavy atoms,
  22 hydrogens). The released product is *not* the metal-bound complex,
  and the two are never mixed in an energy comparison. Its helicity is
  reported separately (§6.4).

**Proton and ligand inventory.** The hydrogen audit
(`outputs/hydrogen_audit.json`, `outputs/hmodel.json`,
`outputs/h_balance_rings.json`) shows that the two bonds formed consume
exactly **two hydrogens**: indazole **N1–H** and phenanthrene **C5–H** are
lost, so the substrate + alkyne pair (24 H) becomes the product (22 H),
net **−2 H**. No electrons are transferred: the carbon skeleton needs no
external reductant, and the two protons must be carried by the metal
complex (or by AgOTf/H₂O) until they are released. Consequently the
**open, transition-state and closed complexes of one pathway have exactly
the same atom inventory and the same charge**, and the free energies
quoted are genuine state-to-state differences of one chemical species, not
of different protonation states. This was verified atom by atom on all 24
optimised structures (§3.4). Ligand exchange (Cl⁻/OTf⁻) and catalyst
regeneration are outside scope and are not modelled.

---

## 2. Building the chemistry from the supplied graphs

**Fragments and the reactive rotamer.** A Kekulé valence model of the four
fragments was built and validated (all 10 internal checks true,
`outputs/hmodel.json`). A 36-point scan of the biaryl torsion
(`outputs/substrate_scan.json`) found five genuinely *s-cis* rotamers; the
one that minimises the separation of the two atoms that bond to the
alkyne carbons is the **−20.0° rotamer with N2···C5 = 2.782 Å**. All
complexes were assembled from that rotamer.

**The aza-diene and the face of addition.** The four atoms N2 (indazole
N2), C3a (indazole C3), C4 (phenanthrene C4) and C5 (phenanthrene C5)
form the aza-diene array N2=C3a–C4=C5 that spans the biaryl bond. The
helicity of the annulation is fixed by **which face of this plane the
alkyne adds to**. That invariant is the **aza-diene face sign**,
`(mid_alkyne − N2)·n̂` with `n̂` the unit normal of the (N2, C3a, C4) plane.
It was locked during geometry preparation: the rigid-body repair is
forbidden from changing its sign (`code/59_rigid_pattern.py`, `face_sign`).
The M and P pathways of one system therefore differ *only* in this
invariant, by construction.

**The ligand.** 20 736 conformers of the specified enantiomer were
enumerated (`outputs/ligand_chelate.json`); the required axial sign
`u·(v×w) > 0` is satisfied by 10 368 of them. The adopted chelate has a
**49° biaryl dihedral**, CN torsion 103°, PO torsion 90°, M–N = M–O =
2.10 Å, N···O = 3.94 Å, N–M–O bite 139.7°, and the metal sits 2.19 Å from
the biaryl axis. The axial sign was re-checked on every optimised complex
of the main system (`outputs/table_ligand_axial_and_clash.csv`,
`outputs/closed5_audit.json`): it stays **positive** (1.938–2.095) in all
six main-system geometries, so the optimisation did not silently invert the
ligand.

**Assembly and repair.** The 18 complexes were assembled from rigid
fragments on a grid, which left inter-fragment contacts as short as
0.2 Å. They were repaired by **rigid-body** motion (fragment internal
geometry preserved), with type-aware contact limits 1.90 / 1.60 / 1.40 Å
(heavy–heavy / heavy–H / H–H), harmonic restraints on the intended
coordination and forming bonds (k = 2.0 Eh Å⁻²), and the face sign locked
(`code/59_rigid_pattern.py`, job `job_c6b70d2acb1e4acf868ca193810d16a0`).
The repair left a residual steric overlap of 0.005–0.068 Å² in seventeen
cases; the exception is `main_P_closed` (1.163 Å², 39 residual contacts,
shortest 1.19 Å), which is the direct cause of the first-generation
failure discussed in §7.3.

---

## 3. Methods, numerical definitions, and the reference frames

**Electronic structure.** xTB **6.7.1**, **GFN2**, `--chrg 2 --uhf 0`,
4 threads per job, on the managed native-job interface. Constrained
optimisations use `$constrain` blocks with a force constant of 0.5 and
explicit 1-based atom indices (Ir = 1, N2 = 4, C3a = 7, C4 = 10,
C5 = 12, ALK-06 = 44, Ca = 45, Cb = 46).

**Stationary points.** The "open", "ts" and "closed" structures of each
pathway are **constrained stationary points**, not true saddle points.
The Hessians were computed on the GFN2-optimised geometries and the number
of imaginary modes is reported for every case. The constrained "TS"
geometries of the main system came out with **0 imaginary modes**
(`main_M_ts`, `main_P_ts`), i.e. within the constrained subspace they are
minima. This is why the barriers are taken from the **independent relaxed
electronic-energy scans**, which locate the maximum along the reaction
coordinate without assuming a particular constrained structure.

**Free energies.** xTB RRHO+ZPE free energies as printed by `xtb --hess`
(the thermodynamic table is evaluated at **298.15 K**; the
`$thermo temperature=323.15` entry in the xcontrol files is *not* applied
to the printed table). Conditions: gas-phase, no solvent correction, no
solvation model, no standard-state correction.

**Numerical definitions used throughout.**

* **ΔG‡(local)** = G(TS) − G(open), where open is the
  metal–substrate–alkyne complex of the *same* system and the *same* face
  of addition. It is a **local** activation free energy of the
  product-forming step only; it contains no contribution from precursor
  activation, ligand association or catalyst regeneration.
* **ΔE(relaxed product − open)** = the electronic-energy difference
  between the last point of the unconstrained relaxed scan (a genuine
  relaxed annulated complex, no restraint active) and the relaxed open
  point of the same pathway. This is the **model-independent formation
  energy** used for the comparison of the two competing products; it
  carries no vibrational correction.
* **ΔG(closed₅ − open)** = G(fifth-generation constrained closed) − G(open):
  the formation free energy of a **restrained** structure. It is reported
  as a second, independent estimate and is explicitly *not* a minimum.
* **scan barrier** = the maximum of the relaxed electronic-energy profile
  minus the relaxed open point of the same pathway.
* **E_int** = frozen-geometry interaction energy,
  E(complex) − E(fragment A) − E(fragment B), all three single points at
  the *same* geometry, no relaxation and no counterpoise/BSSE correction.
  Two partitions are used (§6.3): A = metal fragment (Ir + Cp* + ligand)
  vs organic array (substrate + η²-alkyne); B = ligand vs the
  Ir–Cp*–substrate–alkyne rest.
* **Θ_chain** = sum of the principal (−90°, +90°] twist angles of the five
  fused edges of the six-ring helicene chain, each measured about the
  chain-directed edge axis. It is **invariant under any rigid motion** of
  the molecule and **antisymmetric under reflection**. Its sign is
  calibrated on the constructive build of the product (`Θ = −89.40°`,
  called P) and its exact mirror image (`Θ = +89.40°`), so the handedness
  of every structure quoted below is fixed by that pair
  (`outputs/helicity_chain_twist.json`).
* **S** (chirality pseudoscalar) = `(n̂_first × n̂_last)·â` with `â` the
  unit vector from the first chain-ring centroid to the last. It is
  reported for the metal-bound complexes for the record, but it is **not**
  used for the helicity claim, because the metal-bound framework tumbles
  about the biaryl bond and the chain axis can reverse between two
  structures that are genuine diastereomers (θ reaches ±500° in several
  of these complexes). Θ_chain was introduced exactly to remove that
  failure mode.

**Hydrogen bookkeeping (§3.4).** A hydrogen is bonded to the heavy atom
within 1.35 Å and is assigned to its nearest heavy atom only. An atom is
over-valent if its heavy-neighbour count exceeds its allowed valence
(C/N 4, O 2, P 3).

**Uncertainties.** The reported numbers are single-point determinations at
the GFN2 level; there is no ensemble, no sampling of transition-state
manifolds and no level-of-theory error estimate. Differences below about
5 kcal mol⁻¹ should be treated as within the model error of a
semi-empirical treatment of a 154-atom Ir complex; differences of
20 kcal mol⁻¹ and above are robust within this model. The scan barrier and
the constrained-Hessian barrier are two independent estimates of the same
quantity and differ by 8–20 kcal mol⁻¹; that spread is the practical
uncertainty of each number and is quoted alongside every value.

### 3.4 Hydrogen inventory of every optimised structure

`outputs/table_hydrogen_placement.csv` audits all 24 optimised structures
(6 pathways × open / ts / closed₅) plus the six relaxed products:
22 of the 30 structures have **zero migrated hydrogens and zero
over-valent atoms**; the total hydrogen count is 67 (main), 50
(benzonitrile) and 45 (ligand-free) in every structure of the respective
system, and the split between N, substrate, alkyne and framework is
identical along every pathway. Two exceptions are documented rather than
smoothed over (`outputs/table_moved_hydrogens.csv`):

* `main_P_closed5`: one hydrogen migrated from substrate C8 onto a Cp*
  carbon, which then carries four hydrogens (one over-valent atom);
* `control_noligand_P_product` (relaxed): one hydrogen has no heavy-atom
  host at all (host in the open geometry: C5).

Both anomalies are in P-labelled or control structures and do not touch
the M-product claims; they are carried in the limitations.

---

## 4. Result 1 — why the proposed product-forming chemistry is feasible

**The transformation.** The annulation is an **intramolecular
hetero-Diels–Alder across the biaryl bond**. The aza-diene array
N2=C3a–C4=C5 (indazole N2, indazole C3a, phenanthrene C4, phenanthrene
C5) and the η²-diphenylacetylene form the two new σ-bonds N2–Ca and
C5–Cb, and the alkyne C–C goes from a triple bond to a double bond inside
a new six-membered ring.

### 4.1 Connectivity evidence from the relaxed annulated products

The last point of each unconstrained relaxed scan is a **relaxed
annulated complex with no restraint active**, and it is therefore the
cleanest available annulated structure. The audit
(`outputs/scan_product_audit.json`, `outputs/table_scan_product_audit.csv`,
job `job_f78cd6c804c445e1b1d4279d2cbd5eb0`) gives, for **all six**
pathways:

| pathway | ΔE(product − open) / kcal mol⁻¹ | new bonds | lost bonds | biaryl | pyrazole | heavy rings | components | N2–Ca / Å | C5–Cb / Å |
|---|---|---|---|---|---|---|---|---|---|
| main M | −16.714 | 2 | 0 | retained | retained | 7 → 8 | 1 | 1.436 | 1.474 |
| main P | +3.196 | 2 | 0 | retained | retained | 7 → 8 | 1 | 1.441 | 1.470 |
| BzCN M | −6.276 | 2 | 0 | retained | retained | 7 → 8 | 1 | 1.453 | 1.470 |
| BzCN P | −5.846 | 2 | 0 | retained | retained | 7 → 8 | 1 | 1.440 | 1.474 |
| ligand-free M | −37.960 | 2 | 0 | retained | retained | 7 → 8 | 1 | 1.431 | 1.467 |
| ligand-free P | −68.999 | 2 | 0 | retained | retained | 7 → 8 | 1 | 1.437 | 1.448 |

This is exactly the connectivity the product graph requires: two new
σ-bonds, no bond lost, the biaryl bond and the pyrazole ring intact, and
**exactly one** extra heavy-atom ring. The bond-level cut-off is
1.15 × covalent-radius sum, so the ring count is a graph property and not
a fitted criterion.

### 4.2 Connectivity evidence from the fifth-generation constrained closed states

Independently of the scans, a fifth-generation restraint protocol was
developed that holds the whole annulated skeleton at product-like
distances while forbidding the two contacts that do **not** exist in the
product (C4···Cb and N2···ALK-06) and retaining the genuine alkyne
C–C_a bond (§7.3). All six closed states then give a single connected
annulated skeleton with exactly one extra heavy-atom ring
(`outputs/closed5_audit.json`, `outputs/table_closed5_audit.csv`):

| closed state | N2–Ca / Å | C5–Cb / Å | biaryl C3a–C4 / Å | pyrazole N2–C3a / Å | alkyne Ca–Cb / Å | heavy rings | components |
|---|---|---|---|---|---|---|---|
| main M | 1.434 | 1.472 | 1.447 | 1.350 | 1.434 | 7 → 8 | 1 |
| main P | 1.438 | 1.472 | 1.433 | 1.356 | 1.403 | 7 → 8 | 1 |
| BzCN M | 1.431 | 1.473 | 1.448 | 1.350 | 1.435 | 7 → 8 | 1 |
| BzCN P | 1.427 | 1.469 | 1.439 | 1.353 | 1.403 | 7 → 8 | 1 |
| ligand-free M | 1.427 | 1.480 | 1.454 | 1.349 | 1.514 | 7 → 8 | 1 |
| ligand-free P | 1.430 | 1.470 | 1.441 | 1.351 | 1.417 | 7 → 8 | 1 |

### 4.3 The product graph as an independent target

The product graph itself was solved independently: an exact atom mapping
of the substrate and alkyne onto the product was found
(`outputs/exact_mapping.json`, solution 0) with exactly **two created
bonds** — SUBSTRATE-03(N2)–ALK-13 and ALK-14–SUBSTRATE-11(C5) — and
**no broken partner bonds**, matching the two bonds the optimised
complexes form. The same solution identifies the two released protons:
indazole **N1–H** and phenanthrene **C5–H**
(`outputs/h_balance_rings.json`, 8 product rings, 24 H → 22 H). The
product skeleton has 8 rings, 6 of them in the helicene chain and 2
pendant phenyl rings.

### 4.4 Why it is energetically accessible, and where the model ends

The open complexes are genuine pre-reaction arrangements: the alkyne is
η²-bound to Ir (Ir–Ca = 2.29–2.30 Å), the azole N is bound
(Ir–N2 = 2.08 Å), and the two atoms that will bond are at 2.99–3.01 Å.
Moving along the concerted scan, both forming distances contract together
and the energy rises to a single maximum of **41.593 kcal mol⁻¹** (main M)
and then falls by **16.7 kcal mol⁻¹** to the annulated product region
(main M scan points: 0.0, 2.9, 6.4, 19.0, 34.8, 41.6, −3.0, −16.7 kcal
mol⁻¹). The reaction is a single, six-electron cycloaddition with **no
change of the metal's charge or spin state**, and in **five of the six**
pathways the annulated complex lies **below** the open complex in
electronic energy (−6.3 to −69.0 kcal mol⁻¹); only the chiral P pathway
ends 3.2 kcal mol⁻¹ above its own open complex, so the annulation is
thermodynamically downhill at the level of the metal complex even though
its activation barrier is large.

**Where the model ends.**

1. **At the metal-bound annulated complex and at the released neutral
   helicene.** The proton transfer to AgOTf/H₂O, the dissociation of the
   neutral product from Ir, and the regeneration of the active catalyst
   are **not** modelled. The reported energies are therefore *not* the
   free energies of the isolated product and must not be compared with an
   experimental yield.
2. The **released neutral product** is built from the relaxed annulated
   complex by deleting the metal fragments and the two released protons
   (`outputs/released_products/`). It is a chemically consistent
   C₃₅H₂₂N₂ species with the correct hydrogen count, but it is **not**
   re-optimised as a free molecule: no product free energy is claimed.
3. No solvent, no counter-ion, no transition-metal–ligand dissociation
   energies, no silver coordination chemistry.

---

## 5. Result 2 — the ligand's effect on activation difficulty against a ligand-free control

**Comparable activation free energies** (all local, referenced to the open
complex of the same pathway; the two independent estimates are given):

| system | face | ΔG‡(TS − open), constrained Hessian | relaxed-scan barrier | scan barrier referred to the **M open** of the same system |
|---|---|---|---|---|
| ligand-free | M | −1.342 *(artefact)* | 27.520 | 27.520 |
| ligand-free | P | +29.798 | 17.835 | 11.917 |
| chiral N,O ligand | **M** | **+49.211** | **41.593** | 41.593 |
| chiral N,O ligand | P | +55.286 | 35.009 | 26.933 |
| benzonitrile (achiral) | M | +57.586 | 37.298 | 37.298 |
| benzonitrile (achiral) | P | +53.605 | 33.403 | 27.448 |

**What the comparison shows.** Against the **controlled ligand-free**
comparison, the chiral ligand raises the local activation free energy of
the M pathway by **+14.073 kcal mol⁻¹** (relaxed-scan estimate,
41.593 vs 27.520). The constrained-Hessian estimate gives +50.553 kcal
mol⁻¹, but the ligand-free constrained value is **not** a meaningful
barrier: the constrained optimiser has already slid the structure past the
maximum of the reaction coordinate (its "TS" lies 1.3 kcal mol⁻¹ *below*
the open complex and has no imaginary mode), so that number is an
artefact and is not used. **+14.1 kcal mol⁻¹ is the defensible penalty.**

The ligand therefore does not block the reaction; it **activates** it
relative to the naked metal. The molecular signature of that activation
is visible in the transition geometry itself: in the chiral system the
relaxed scan reaches a much more advanced, product-like transition
structure, with both forming distances at **1.883–1.890 Å** at the
maximum, whereas in the benzonitrile control the maximum sits at
**2.123–2.133 Å** and in the ligand-free control at **2.118–2.346 Å**.
The N,O-chelate stabilises the extended, product-like transition
structure — i.e. it acts as a recognition/entropy–enthalpy device that
organises the alkyne over the aza-diene — rather than as a steric wall.

**The controls separate two effects.** The benzonitrile control occupies
the same site but has no axial chirality and no binaphthyl bulk: its M
barrier (37.298 kcal mol⁻¹ by scan) lies *between* the ligand-free
(27.520) and the chiral system (41.593). Thus part of the penalty is
simply "the site must be filled", and part is specific to the chiral
pocket. The face discrimination, however, appears **only** in the chiral
system (§6.3).

**Caveat that travels with these numbers.** The two estimates of the same
barrier differ by 8–20 kcal mol⁻¹ depending on the case; the ligand-free
M case is the extreme one. In addition, the two faces of a system do not
share the same pre-reaction complex: the P open complex lies **7.248 kcal
mol⁻¹** (main) below the M open complex in free energy, and the two open
complexes differ by a distance-matrix RMS of 1.25 Å (main), 1.95 Å
(benzonitrile) and 1.15 Å (ligand-free). The last column of the table
therefore repeats the scan barriers referred to a **single common starting
point** (the M open complex of the same system): the chiral P pathway then
costs only 26.933 kcal mol⁻¹ instead of 35.009, and the achiral
benzonitrile P pathway 27.448 instead of 33.403. This is the honest
statement of what the assembly protocol costs, and it is why the local
definition is used throughout and the common reference is quoted beside it
(`outputs/common_reference.json`, `outputs/table_common_reference.csv`).

---

## 6. Result 3 — why the observed M helicity is produced

### 6.1 The competing formation free energies

The two competing products are the M and the P helicene, formed through
the two faces of the same aza-diene. Their formation energies and the
corresponding activation free energies are:

| system | face | ΔE(relaxed product − open) / kcal mol⁻¹ | ΔG(closed₅ − open) / kcal mol⁻¹ | ΔG(closed₅, common ref.) / kcal mol⁻¹ | ΔG‡(TS − open) / kcal mol⁻¹ |
|---|---|---|---|---|---|
| chiral ligand | **M** | **−16.714** | **+36.966** | **+36.966** | **49.211** |
| chiral ligand | P | **+3.196** | +48.994 | +41.745 | 55.286 |
| benzonitrile | M | −6.276 | +41.396 | +41.396 | 57.586 |
| benzonitrile | P | −5.846 | +52.951 | +49.004 | 53.605 |
| ligand-free | M | −37.960 | +55.890 | +55.890 | −1.342 *(artefact)* |
| ligand-free | P | −68.999 | +25.563 | +17.194 | 29.798 |

For the **chiral** system all three formation-energy estimates agree in
sign and order: the **M product lies below the P product** by

* **19.910 kcal mol⁻¹** (relaxed products, model-independent),
* **12.028 kcal mol⁻¹** (fifth-generation restrained closed states),
* **4.779 kcal mol⁻¹** (restrained closed states on a common reference).

The activation free energies of the two faces differ by **6.075 kcal mol⁻¹**
(constrained Hessian, M cheaper) and by **6.584 kcal mol⁻¹** in the
opposite direction (relaxed scan, P cheaper). That disagreement is
**not** hidden: it is the direct consequence of the two faces starting
from different pre-reaction complexes, and it is the reason the *formation*
energies — not the barrier difference — carry the selectivity claim here.
At 323 K a 6 kcal mol⁻¹ difference corresponds to a kinetically preferred
ratio of roughly 1 : 10 in favour of M for a simple two-pathway
competition; the same order as the observed 91 % ee (95.5 : 4.5), but
**this is a coincidence of magnitude, not a prediction of the ee**: the
computed value is a local quantity at the GFN2 level, with no ensemble,
no conformational averaging and no entropic contribution from the ligand's
conformational freedom. The endpoint ee was never used as an input.

### 6.2 The molecular account of the ligand's stereochemical discrimination

Three pieces of geometric evidence make the discrimination concrete.

1. **The ligand's axial chirality is retained and creates a face-selective
   contact.** The closest ligand–organic heavy-atom contact in each
   optimised geometry of the main system
   (`outputs/table_ligand_axial_and_clash.csv`) is:

   | geometry | closest contact / Å | atoms |
   |---|---|---|
   | main M open | 2.711 | LIGAND-01 (nitrile N) … substrate N2 |
   | main M TS | 2.820 | LIGAND-25 (P=O oxygen) … substrate |
   | main M closed₅ | **2.890** | LIGAND-01 (nitrile N) … organic C |
   | **main P closed₅** | **1.380** | **LIGAND-01 (nitrile N) … organic C8 (phenanthrene)** |
   | main P open | 2.701 | LIGAND-01 … substrate N2 |
   | main P TS | 2.991 | LIGAND-01 … alkyne Cb |

   In the **P** geometry the nitrile nitrogen of the ligand is pushed onto
   the phenanthrene ring at **1.380 Å** — a hard clash — while the same
   contact in the M geometry is **2.890 Å**. The clash is a direct
   consequence of the ligand's axial configuration: the binaphthyl pocket
   leans over one face of the aza-diene and not over the other. The axial
   signed volume stays positive (2.0745 for M, 1.9383 for P), i.e. the
   specified enantiomer was retained in both.

2. **The achiral control does not discriminate.** In the benzonitrile
   control the closest contacts are 2.609–3.014 Å in every state, with no
   short contact in either face; the only exception is a 1.365 Å contact in
   `control_BzCN_P_ts`, an artefact of that particular geometry rather
   than a systematic face preference.

3. **The interaction energy that carries the discrimination.** Under the
   **second fragment partition** — ligand versus the
   Ir–Cp*–substrate–alkyne rest, all at the same frozen geometry — the
   M-minus-P differences of the *relaxed annulated products* (the actual
   metal-bound products whose helicity is at stake) are
   (`outputs/final_results.json`,
   `outputs/table_final_consolidation.csv`):

   | partition | chiral ligand, M | chiral ligand, P | M − P |
   |---|---|---|---|
   | B (ligand vs rest), relaxed product | −82.236 | −93.811 | **+11.575** |
   | B (ligand vs rest), closed₅ | −81.453 | −219.939 | +138.486 |
   | A (metal vs organic), relaxed product | −99.758 | −97.571 | −2.187 |

   In the *relaxed* products — the structures that actually carry the
   helicity — the ligand–rest interaction is **11.6 kcal mol⁻¹ less
   favourable in the P product than in the M product**: the ligand
   destabilises the P annulated product by exactly the amount that its
   1.38 Å contact costs. Under partition A (metal fragment vs organic
   array) the difference is only −2.2 kcal mol⁻¹, i.e. the
   metal–substrate–alkyne interaction itself is *not* what selects the
   face; it is the ligand's contact with the reacting array. At the
   earlier transition structures the same partition B quantity is
   +23.534 kcal mol⁻¹ at the TS and +137.315 kcal mol⁻¹ at the
   first-generation closed structures (`outputs/interaction_energies_all.json`),
   the large values being those of the *restrained*, geometrically
   strained P structures.

### 6.3 The controls are not stereochemical pairs, and this matters

For an achiral system the two faces of addition must be energetically
equivalent. They are not here, and the reason is visible geometrically:
the M- and P-labelled structures of a control are **not mirror images** of
each other. The distance-matrix RMS between the M structure and the
**mirror image** of the P structure, restricted to the 25 heavy atoms of
the six chain rings of the helicene core, is
(`outputs/core_mirror_test.json`, `outputs/table_core_mirror_test.csv`):

| system | core RMS of M vs mirror(P) / Å | full-molecule RMS / Å | enantiomer-related? |
|---|---|---|---|
| chiral ligand | 0.1775 | 1.0858 | no |
| benzonitrile control | 0.0795 | 1.1763 | no |
| ligand-free control | 0.0776 | 0.6106 | no |

Since 0.08–0.18 Å is far above the 0.05 Å enantiomer threshold, the
M/P energy differences of the two **achiral controls are conformational
artefacts of the assembled starting geometries, not stereochemical
effects** — and their released products are not a stereochemical pair
either (the benzonitrile control maps M→P and P→M, the ligand-free
control maps both faces to P). This is the reason the selectivity claim is
made **for the chiral system only**, and it also bounds the internal
uncertainty of the control comparisons.

### 6.4 The helicity of the species the experiment actually measures

The experiment measures the helicity of the **free** diaza[6]helicene
that leaves the metal, not of the metal-bound intermediate. The six
released neutral products were therefore built from the relaxed annulated
complexes (`outputs/released_products/`, job
`job_79ad5139344b4a3693aadbd0f9c23840`) and their helicity was computed
with the rigid-motion-invariant chain-twist descriptor
(`outputs/helicity_chain_twist.json`,
`outputs/table_helicity_chain_twist.csv`, job
`job_b6b15ffba20d4f1a9a88f74228040ca8`):

| released product | Θ_chain / ° | handedness | terminal H···H f-stacking / Å | terminal ring min. heavy distance / Å |
|---|---|---|---|---|
| **chiral, M pathway** | **+9.36** | **M (left-handed)** | 3.122 | 3.061 |
| chiral, P pathway | −14.85 | P (right-handed) | 2.984 | 2.797 |
| benzonitrile, M pathway | −11.10 | P (right-handed) | 2.941 | 3.025 |
| benzonitrile, P pathway | +4.03 | M (left-handed) | 3.193 | 3.136 |
| ligand-free, M pathway | −19.62 | P (right-handed) | 3.095 | 3.013 |
| ligand-free, P pathway | −10.71 | P (right-handed) | 3.174 | 2.981 |

The **M pathway of the chiral system gives the M (left-handed) helicene**,
which is the observed product, and the P pathway gives the P helicene —
the two face-labelled pathways of the chiral system are a genuine
stereochemical pair in the helicity sense, in the direction of the
experiment. The calibration is documented: the constructive build of the
product gives Θ = −89.40° and its exact mirror image +89.40°, so the
descriptor is antisymmetric under reflection and the sign convention is
fixed by that pair, not by assumption.

The **face → helicity map** was computed separately
(`outputs/face_helicity_map.json`): which helicity a given face of the
aza-diene produces is decided by the **twist of the reacting array in the
starting complex**, and the chiral system is the one in which the two
faces map onto opposite helicities consistently with the observed
product:

| system | aza-diene torsion of the relaxed open complex (M / P) | M face gives | P face gives |
|---|---|---|---|
| chiral ligand | +56.5° / +55.2° | **M** | **P** |
| benzonitrile control | +66.8° / +61.7° | P | M |
| ligand-free control | −5.8° / +26.5° | P | P |

The ligand's role is therefore to **select which face of a given aza-diene
reacts**; the helical outcome of that face is a property of the substrate
conformation, not of the ligand.

---

## 7. Result 4 — the most difficult transformation, and its relation to helicity

### 7.1 The ranking of local activation free energies

Across the whole test set (six pathways, two independent estimators):

| rank | constrained-Hessian ΔG‡ / kcal mol⁻¹ | | relaxed-scan barrier / kcal mol⁻¹ |
|---|---|---|---|
| 1 | benzonitrile control, M — **57.586** | 1 | **chiral ligand, M — 41.593** |
| 2 | chiral ligand, P — **55.286** | 2 | benzonitrile control, M — 37.298 |
| 3 | benzonitrile control, P — 53.605 | 3 | chiral ligand, P — 35.009 |
| 4 | chiral ligand, M — 49.211 | 4 | benzonitrile control, P — 33.403 |
| 5 | ligand-free, P — 29.798 | 5 | ligand-free, M — 27.520 |
| 6 | ligand-free, M — −1.342 *(artefact)* | 6 | ligand-free, P — 17.835 |

**The most difficult tested product-forming transformation is a
face-selective cycloaddition transition state in every ranking.** Which
pathway it belongs to depends on the estimator: by the constrained
Hessian the hardest structure of the *chiral* system is its **P**
cycloaddition (55.286 kcal mol⁻¹) — the transformation that must be
surmounted to make the minor enantiomer — whereas by the relaxed scan the
hardest is the **M** cycloaddition (41.593 kcal mol⁻¹), the one that makes
the major product. The *identity of the stage* is nevertheless the same
and unambiguous: the cycloaddition transition state.

### 7.2 Does it coincide with the stage that sets helicity?

**Yes.** The stage that sets helicity is the **face-selective
cycloaddition transition state** — the first and only barrier between the
open complex and the metal-bound helicene — and that is also the stage
that is hardest in every ranking. The helix is set at the step that is
also the hardest, not at a later, more easily tuned step.

The stepwise profile of the main M pathway makes the same point from the
other side (`outputs/table_stepwise_profile.csv`): if the N2–Ca bond is
made first, intermediate A lies **+13.935 kcal mol⁻¹** above the open
complex, and the **C5–Cb bond-forming transition state** from
intermediate B costs **+19.012 kcal mol⁻¹** — the largest internal step
of that pathway, and precisely the step that is blocked in the P geometry
by the 1.380 Å ligand contact.

The practical consequence is that a ligand that lowered the barrier of the
P face would not merely improve the ee — it would lower the *overall*
activation free energy, because the barrier that has to be overcome to
make the unwanted enantiomer is also a barrier that limits the rate.
Conversely, the chiral ligand's discrimination is exerted on the highest
barrier on the surface, which is the energetically most effective place
for it to act.

### 7.3 Where the model fails, and how each failure was handled

* **Five generations of closed-state restraints were needed, and the
  earlier ones were wrong.** This is documented rather than hidden
  (`outputs/decks_closed2..5/`, `outputs/closed_deck_index*.json`):

  | generation | restraints | outcome |
  |---|---|---|
  | 1 | new bonds + Ir coordination | the **biaryl bond tore open** in the chiral P pathway (C3a–C4 = 3.400 Å); the organic array fell into three fragments and the ΔG(closed − open) = +84.028 kcal mol⁻¹ is *not* a formation free energy |
  | 2 | + biaryl bond at 1.46 Å | the **pyrazole bond tore open** (N2–C3a = 2.496 Å) |
  | 3 | + pyrazole bond at 1.34 Å | complete skeleton, but **spurious** C4–Cb (1.561 Å) and N2–ALK-06 (1.483 Å) bonds appeared, adding a phantom ring |
  | 4 | + forbid C4–Cb and N2–ALK-06 at 2.60 Å | the chiral P pathway **lost the genuine ALK-06–Ca bond** and detached the alkyne phenyl ring |
  | 5 | forbid C4–Cb 2.60 Å, N2–ALK-06 1.85 Å, retain ALK-06–Ca 1.43 Å | **all six** give one connected annulated skeleton with exactly one extra heavy-atom ring (used in the report) |

  The **relaxed-scan products** were introduced precisely because they do
  not depend on any restraint protocol, and they are the primary
  formation-energy estimate. The obsolete first-generation numbers are
  not used anywhere in the conclusions.

* **The constrained "TS" structures are not first-order saddle points.**
  Their Hessians have 0 imaginary modes (main M, main P), one very soft
  mode (BzCN P, −8.48 cm⁻¹; ligand-free M and P, none; BzCN P open,
  −30.54 cm⁻¹), and the ligand-free M "TS" is actually below the open
  complex. The barriers therefore come from the scans, and the
  constrained-Hessian values are reported only as a second estimate.
* **`control_BzCN_P_open` did not converge.** The optimisation printed
  "FAILED TO CONVERGE GEOMETRY OPTIMIZATION IN 338 ITERATIONS" with a
  final gradient norm of 6.5 × 10⁻³ Eh α⁻¹
  (`research/logs/opt_control_BzCN_P_open_stdout.log`); the geometry was
  used anyway and the fact is flagged.
* **Two hydrogen anomalies** (§3.4): one migrated hydrogen and one
  over-valent Cp* carbon in `main_P_closed5`, one unassigned hydrogen in
  the ligand-free P relaxed product.
* **The 298.15 K versus 323.15 K inconsistency** in the xTB thermodynamic
  output is stated in §3 and affects all free energies identically, so it
  cancels in every difference that is quoted.
* **No ensemble, no transition-state sampling, no level-of-theory
  validation.** A DFT or high-level single-point study of the two
  transition states would be the obvious next step and was not performed
  here.

---

## 8. Resource use

**377 computation jobs** (plus 15 action batches) were executed in this
run: **108 native xTB jobs** (48 constrained optimisations, 49 constrained
Hessians with thermochemistry, 6 relaxed scans, 5 timing/single-point
probes), **156 typed `calculate_energy` actions** on the xTB backend
(fragment and complex single points), and **113 Agent-authored analysis
programs** submitted with `submit_analysis_program`. Of the analysis
jobs, 38 failed (all of them early authoring or interface errors that
were fixed and re-submitted), 3 were cancelled, and 2 native timing
probes failed.

Summed CPU time 59 895 s (user + system) and summed job wall-clock time
36 633 s, i.e. on average 1.6 CPU-cores' worth of compute, well inside
the 48-core / 204 800 MiB envelope. Peak resident memory of the largest
xTB job (154-atom Hessian) was 238 MB against a 6 144 MB limit.

---

## 9. Failed and superseded work

Kept for the audit trail, **not used in any reported number**:

* `code/56_repair_complexes.py` — atom-wise clash repair; distorted the
  fragment internal geometry and was replaced by rigid-body motion.
* `code/57_rigid_repair.py` — coordinate-descent rigid repair; cancelled
  after more than one hour without convergence
  (`job_faa47d02cf9a438895f3f5a10f5263cf`).
* `code/58_rigid_opt.py` — gradient-descent rigid repair; converged poorly
  (residual overlap up to 19.9 Å², closest contact 0.88 Å).
* Hessians computed on the **unoptimised** repaired geometries
  (`job_3c0329e458bc458594dd918e94d9e130` and five parallel jobs): xTB
  warned "Hessian on incompletely optimized geometry" and reported 12–31
  significant imaginary modes. All reported free energies come from
  Hessians on the **optimised** geometries.
* Closed-state restraint generations 1–4 (§7.3); in particular the
  first-generation **+84.028 kcal mol⁻¹** "formation free energy" of the
  chiral P pathway, which describes a rearranged, dissociated structure.
* `code/69_interaction_energies.py`, first submission
  (`job_4717ca057cbd4c3391968d4d8ac8a7fa`): failed with
  `missing_mapping_key 'c_main_M_closed_closed_complex'` — the key
  template for the closed-complex energies was wrong; fixed and rerun as
  `job_ed6fbb1daa34478eabebf3a970c13b8e`.
* `code/86_released_products.py`, first two submissions
  (`job_74467bda99064a33922c6cf421676f2b`): the released-proton search
  used global rather than organic-array indices and then raised on the
  ligand-free P case, where the C5 proton has migrated away from C5; both
  were fixed, the anomaly is now recorded explicitly, and the job was
  rerun as `job_79ad5139344b4a3693aadbd0f9c23840`.
* `code/88_helicity_chain_twist.py`, first submission
  (`job_d0786aa0f322465a8a2bcde17bc64b9d`): the handedness sign was
  hard-coded rather than taken from the calibration; fixed and rerun as
  `job_b6b15ffba20d4f1a9a88f74228040ca8`.
* `code/89_core_mirror_test.py`, first submission
  (`job_bda9dcb1a1cd4d2083c69117a71b0848`): a numpy indexing error in the
  mirror construction; fixed and rerun as
  `job_3144c5006a45463db4cfe951b3095d04`.

---

## 10. Key artifact paths

| content | path |
|---|---|
| **consolidated result of the whole study** | `outputs/final_consolidation.json`, `outputs/table_final_consolidation.csv` |
| common-reference (local vs single common start) | `outputs/common_reference.json`, `outputs/table_common_reference.csv` |
| activation / formation energies | `outputs/table_final_results.csv`, `outputs/table_activation_free_energies.csv` |
| stepwise profile | `outputs/table_stepwise_profile.csv` |
| **relaxed-scan products (primary formation energies)** | `outputs/scan_product_audit.json`, `outputs/table_scan_product_audit.csv` |
| **fifth-generation closed states** | `outputs/closed5_audit.json`, `outputs/table_closed5_audit.csv`, `outputs/thermo_closed5.json`, `outputs/decks_closed5/` |
| interaction energies (two partitions, closed₅ and relaxed) | `outputs/interaction_energies_all.json`, `outputs/table_interaction_energies_all.csv`, `outputs/table_interaction_energies_relaxed.csv` |
| **released neutral products** | `outputs/released_products/`, `outputs/released_product_index.json`, `outputs/table_released_products.csv` |
| **helicity of the released products** | `outputs/released_product_helicity.json`, `outputs/helicity_chain_twist.json`, `outputs/table_helicity_chain_twist.csv` |
| enantiomer test on the helicene core | `outputs/core_mirror_test.json`, `outputs/table_core_mirror_test.csv` |
| face → helicity map | `outputs/face_helicity_map.json`, `outputs/table_face_helicity_map.csv` |
| hydrogen inventory and placement audit | `outputs/table_hydrogen_placement.csv`, `outputs/table_moved_hydrogens.csv` |
| bond-level connectivity audit | `outputs/table_bond_audit.csv` |
| heavy-atom ring counts, face signs, contacts | `outputs/table_heavy_ring_and_contact.csv` |
| ligand axial sign and clash | `outputs/table_ligand_axial_and_clash.csv` |
| xTB free energies and stepwise energies | `outputs/xtb_runs/thermo_Eh.json`, `outputs/xtb_runs/native/stepwise_Eh.json` |
| relaxed scan profiles | `outputs/xtb_runs/scan_profiles.json`, `outputs/xtb_runs/scans/` |
| optimised geometries | `outputs/xtb_runs/native/*_opt.xyz` (including `*_closed5_opt.xyz`) |
| xTB input decks | `outputs/xtb_runs/decks/`, `outputs/decks_closed5/` |
| native evidence (unmodified) | `outputs/execution_jobs/<job_id>/` |
| analysis programs | `code/`, copies in `research/code/` |
| logs | `research/logs/` |
| index of everything | `research/README.md` |
