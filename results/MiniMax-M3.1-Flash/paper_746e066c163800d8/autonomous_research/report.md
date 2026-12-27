# Static hyper-Rayleigh scattering response and tensor character of four helicenes

**Status: complete for the observable asked, with one structural limitation stated explicitly.**
All four static responses and their J=1/J=3 tensor character were computed on
topology-verified geometries with one validated analysis program, at five levels
of theory (three B3LYP basis sets and two hybrid functionals), and cross-checked
against conformer-relaxed alternatives of the two members whose minimum needed a
rebuild. Every number quoted below is read from a file in this workspace; no value
is estimated, extrapolated or recalled.

---

## 1. Direct answer

Static, gas-phase, neutral-singlet first hyperpolarizability, isotropically
averaged hyper-Rayleigh scattering observable

**beta_HRS(0;0,0) = sqrt(<beta_ZZZ^2> + <beta_XZZ^2>)**, in units of
**10^-30 esu**, at B3LYP/6-31G(d) on GFN2-xTB relaxed geometries:

| system | formula | beta_HRS (10^-30 esu) | DR | rho = \|\|b(J=3)\|\|/\|\|b(J=1)\|\| | phi(J=1) | phi(J=3) | f(J=3) of HRS intensity |
|---|---|---|---|---|---|---|---|
| compound_1 | C30H18 | **0.616** | 5.158 | 0.918 | 0.521 | 0.479 | 0.251 |
| compound_3 | C36H20 | **0.785** | 1.494 | 6.789 | 0.128 | 0.872 | 0.953 |
| compound_5 | C48H24 | **1.517** | 6.462 | 0.779 | 0.562 | 0.438 | 0.206 |
| compound_7 | C52H24 | **0.617** | 3.301 | 1.347 | 0.426 | 0.574 | 0.446 |

**The ordering is compound_5 > compound_3 > compound_7 > compound_1** (the last
two are separated by 0.14 %, i.e. they are indistinguishable at this level).
It is *not* monotonic in ring count, molecular size, polarizability or
conjugation length: alpha grows monotonically (306 < 480 < 554 < 648 a.u.)
while beta_HRS does not, and the HRS efficiency
eta = <beta_ZZZ^2>+<beta_XZZ^2> divided by ||beta||^2 varies between 0.100
(compound_3) and 0.169 (compound_5), so the observable is not proportional to
the tensor amplitude.

**Tensor character.** On the amplitude measure requested (rho), compound_3
(unambiguously **octupolar-dominated**, rho = 6.79 at the primary level and
3.99-193 over the level series) is the only member whose **octupolar-dominated**
classification survives every level tested. compound_1 (0.912-1.251),
compound_5 (0.458-1.177) and compound_7 (0.742-1.463) **cross rho = 1 within
the demonstrated sensitivity and are therefore reported as unresolved** on the
dipolar/octupolar classification. This is a different answer from the one this
study would have given on the defective geometries of an earlier run, and it is
the answer the evidence supports. The amplitude classification and the
intensity weighting are separate things and are reported separately: the
fractional J=3 contribution to the orientational-average HRS intensity is
0.251 (c1), 0.953 (c3), 0.206 (c5) and 0.446 (c7) at the primary level, and
over the whole five-level series 0.248-0.383 (c1), 0.869-1.000 (c3),
0.082-0.375 (c5) and 0.190-0.489 (c7). Only compound_3's octupolar dominance
of the scattered *intensity* is robust across the series.

**Conformational dependence (now measured for two members).** For compound_1
the response is essentially conformer-independent (beta_HRS 0.616 on the
reported structure vs 0.630 on an independently generated and relaxed helical
candidate; rho identical to five digits). For compound_3 the response is
strongly conformer-dependent: 0.785 on the reported (non-coiled) structure,
0.793 on a relaxed helical candidate that is energetically equivalent, and
2.189 on a second relaxed helical candidate 0.047 Hartree higher in GFN2-xTB
energy but genuinely coiled (terminal-ring closest contact 2.68 A). The
amplitude classification is unchanged (octupolar-dominated) in all three cases,
but the magnitude of beta_HRS varies by a factor of 2.8 across conformers.
**No conformer-averaged response is claimed.**

---

## 2. Physical definitions and conventions (stated explicitly)

* **Derivative convention.** beta_ijk = d^3E/dF_i dF_j dF_k, static limit
  beta(0;0,0). Kleinman symmetry holds in the static limit, so 10 independent
  components. Gaussian 16 prints the components without the 1/2 combinatorial
  prefactor; the values are used exactly as printed.
* **Sign.** Gaussian's hyperpolarizability components carry the known wrong
  overall sign (Multiwfn manual Sec. 3.27.1, printed p.341); it is
  multiplied by -1 in the analysis program. No squared quantity, norm, ratio or
  intensity is affected by that sign.
* **Units.** 1 a.u. of beta = 8.63922e-33 esu; all beta quantities are
  reported in **10^-30 esu**.
* **HRS geometry (laboratory axes).** The incident light propagates along
  lab X and is polarised along lab Z; the scattered 2w light is detected at
  90 deg along lab Y and analysed along lab Z (vertical channel, beta_ZZZ) or
  along lab X (horizontal channel, beta_XZZ). Brackets denote an isotropic
  average over molecular orientations, evaluated by an explicit Haar-uniform
  random rotation of the molecular frame with **60000 orientations**
  (uniform direction for the lab Z axis, uniform azimuth of the lab X axis
  around it). No Kleinman reduction of the orientation moments is applied.
* **DR** = <beta_ZZZ^2>/<beta_XZZ^2>.
* **Irreducible J=1 / J=3 decomposition** of the Kleinman-symmetric rank-3
  tensor (exact projector):
  A_i = sum_j beta_ijj;
  beta(J=1)_ijk = (1/5)(delta_ij A_k + delta_ik A_j + delta_jk A_i);
  beta(J=3) = beta - beta(J=1).
  Norms are Frobenius norms over the 27 symmetric entries of each sector:
  **rho = ||beta(J=3)||/||beta(J=1)||**, phi(J=1) = 1/(1+rho),
  phi(J=3) = rho/(1+rho).
* **Validation of the analysis program** (reported in
  `outputs/hrs_analysis_v4.json`, and identical in
  `outputs/hrs_analysis_v3.json`): a single beta_zzz component reproduces
  <beta_ZZZ^2> = 1/7 to 2e-9 relative error and <beta_XZZ^2> = 3/105 to
  7e-5; a Td-invariant (tetrahedral) Kleinman tensor gives DR = 1.50007
  against the manual value 1.5 (5e-5 relative error); a purely dipolar tensor
  gives ||beta(J=3)|| = 0 exactly and DR = 9.00; the orientation quadrature
  repeated at 180000 orientations changes <beta_ZZZ^2> by 3e-7 relative.

---

## 3. Action sequence, software backends and parameters

| stage | tool / backend | software and version | chemistry model and key parameters |
|---|---|---|---|
| identities | `write_workspace_text`, native jobs | Open Babel 3.x (`--gen3d`), RDKit 2025.09.5 | mapped SMILES from `data/systems.json` written verbatim; 3D seeds by `--gen3d` |
| geometry diagnosis | `submit_analysis_program` (runtime `core`) | RDKit 2025.09.5, numpy 2.4.6 | ETKDGv3 distance geometry with `useRandomCoords=True`, MMFF94s; connectivity perceived at 1.60 A and 1.97 A |
| repaired geometries | `submit_action_batch_async`, action `optimize_geometry`, backend `xtb` | xTB 6.7.1 (`edcfbbe`) | GFN2-xTB, `--chrg 0 --uhf 0`, optimisation level `normal`; topology-locked V2000 molfiles (supplied bond block) as input |
| response | `submit_native_job`, software `gaussian` | Gaussian 16 (ES64L-G16RevC.01) | `#p <functional>/<basis> polar`, `0 1`, `%mem=3GB`, `%nprocshared=1` (M06-2X axis) or `%mem=6GB`, `%nprocshared=2` (B3LYP/wB97XD axes); five levels: B3LYP/6-31G(d), B3LYP/6-31G(d,p), B3LYP/6-311+G(d,p), B3LYP/6-31+G(d,p), wB97XD/6-31G(d), M06-2X/6-31G(d) |
| response analysis | `submit_analysis_program` (runtime `core`) | `code/hrs_analysis_v4.py` (identical physics to `code/hrs_analysis_v3.py`) | 60000-orientation Haar average, exact J=1/J=3 projector, esu conversion |
| structure analysis | `submit_analysis_program` (runtime `core`) | `code/structure_analysis_v3.py` (RDKit + numpy) | ring/fusion perception from the supplied mapped SMILES; terminal-ring geometry and skeleton planarity |
| conformer search | `submit_analysis_program` (runtime `core`) + `submit_action_batch_async` | `code/conformer_search.py`, xTB 6.7.1 | ETKDGv3 random-coordinate pool (40 seeds, RMSD-deduplicated), GFN2-xTB relaxation of the selected candidates |
| conformer response | `submit_native_job` (Gaussian 16) | as above | B3LYP/6-31G(d) `polar` on the conformer-relaxed geometries |
| method probe | `submit_native_job` (Gaussian 16) on H2O | `outputs/functional_probe.json` | which functionals deliver a complete analytic beta tensor in this installation |

**Temperature.** No temperature enters: every calculation is a single-point
static calculation on an isolated gas-phase molecule. There is no thermal
population, no solvent, no external field and no ensemble average; the
"temperature" of the observable is effectively zero and the conformer question
is addressed separately by explicit conformer-relaxed structures rather than
by a Boltzmann-weighted average.

**Functional-path caveat.** The functional probe showed that PBE0/6-31G(d) and
MP2/6-31G(d) terminate normally but produce **no** hyperpolarizability block at
all in this Gaussian installation (the DoSCS=T path), while B3LYP, CAM-B3LYP,
wB97XD, M06-2X, TPSSh and MN15 all deliver the complete 10-component tensor.
The functional sensitivity series therefore uses **wB97XD and M06-2X** as the
two non-B3LYP functionals; PBE0 and MP2 are unusable for this observable here
and no PBE0 or MP2 helicene value is reported.

**Linear-response warning flag (applies to the whole series, not only to
M06-2X).** 13 of the 19 static-response calculations print at least one
Gaussian CPHF diagnostic of the form "the largest alpha MO coefficient is
about 10" or "the smallest alpha delta epsilon is about 0.05-0.10". This
warning is emitted by the CPHF solver in the *same* way for B3LYP, wB97XD and
M06-2X runs and for the repaired and unrepaired geometries alike, i.e. it
tracks the size and the near-degeneracy of the conjugated system rather than
any one functional; it is therefore treated as a property of this class of
extended, near-degenerate pi systems and not as a functional-specific defect.
It is nevertheless a caveat on the reliability of individual tensors, and it is
the reason the level series is presented as a set of point comparisons with no
calibrated error bound: 6 of the 19 runs carry no such warning at all, and the
warning-bearing and warning-free runs are interleaved across members and
levels rather than aligned with the amplitude classification.

---

## 4. The geometry defect and its repair (central methodological finding)

The GFN2-xTB relaxations that an earlier run of this study used for
**compound_1** and **compound_3** carried a bonding pattern that was **not the
supplied molecular graph**. The evidence:

* The supplied graph is unambiguous. The RDKit parse of the mapped SMILES
  (A) and the Open Babel molfile bond block (B) are **identical** for all four
  molecules (36, 44, 60 and 66 heavy-heavy bonds; `A_vs_B.identical = true`
  in `outputs/topology_sets.json`).
  So the defect lies in the geometry generation, not in the input.
* The Open Babel `--gen3d` seeds are geometrically defective. At a 1.60 A
  aromatic cutoff the compound_1 seed shows only **26 of 36** heavy-heavy
  bonds (ten are stretched to 2.5-2.7 A) and the compound_3 seed only **36 of
  44**. At 1.97 A the compound_3 seed even *over*-connects (49 bonds).
* xTB derives its connectivity from Wiberg bond orders, so those stretched
  bonds are not bonds for xTB. xTB printed **"Topologies differ in total
  number of bonds"** and wrote a different topology
  (`outputs/xtb_topology_verification.json`):
  for compound_1 the xTB topology has 39 heavy bonds against the reference 36
  with 5 extra and 2 missing, and no graph isomorphism to the supplied graph
  exists; for compound_3, 47 against 44.
* The consequence was measured: the compound_1 xTB relaxation has cycle rank
  10 against the reference 7 with 4 over-coordinated carbons, and the
  compound_3 relaxation has cycle rank 12 against 9.
* **Every response number computed on those two structures describes a
  bonding pattern that is not the supplied molecule.** Those numbers are
  superseded and are not used anywhere in this report.

**Repair.** Plain RDKit ETKDG cannot embed these graphs (zero conformers,
about ten minutes per attempt; the job that ran for many hours without a
usable result was doing exactly this). The diagnostic
`code/diag_geom.py` showed that the **random-coordinate** ETKDGv3 variant
(`useRandomCoords=True`) embeds all four graphs in about one second, whereas
both two-dimensional depiction routes (RDKit `Compute2DCoords` and CoordGen)
produce degenerate layouts with heavy atoms at identical coordinates
(0.0 A separation) for compound_1 and compound_3 and cannot be used.

The repair pipeline is therefore:

1. `code/embed_valid.py` - ETKDGv3 random-coordinate embedding of the
   heavy-atom graph, AddHs, MMFF94s relaxation, connectivity verified against
   the supplied graph at 1.60 A and 1.97 A (0 extra, 0 missing for all four
   molecules), output in the atom-token order of the supplied mapped SMILES.
2. `code/mol_locked.py` - the Open Babel molfile of the supplied graph is
   reused as the template and **only the coordinate columns of the atom block
   are replaced**, so the header, counts line, charge/valence fields, bond
   block and `M  END` are preserved byte for byte and the bond block is
   guaranteed to be the supplied graph.
3. GFN2-xTB relaxation of those topology-locked files (xTB 6.7.1).
4. `code/xtb_verification.py` - the relaxed geometries are verified bond for
   bond against the supplied graph.

**Verification result** (`outputs/xtb_verification.json`): the repaired
compound_1 and compound_3 relaxations reproduce the supplied heavy-atom
connectivity **exactly** at both cutoffs (36/36 and 44/44, 0 extra,
0 missing), and the topology file xTB itself writes (`xtbtopo.mol`) contains
exactly the 36 and 44 reference heavy bonds. The original structures fail the
same test (37 perceived against 36 with 3 extra and 2 missing at 1.60 A for
compound_1; 47 against 44 with 7 extra and 4 missing for compound_3). For
compound_5 and compound_7 the original relaxations were already correct
(60/60 and 66/66 at both cutoffs) and were kept unchanged.

---

## 5. Level-of-theory sensitivity matrix

Nineteen static-response calculations: four molecules at B3LYP/6-31G(d),
four at B3LYP/6-31G(d,p), two at B3LYP/6-311+G(d,p) (compound_1, compound_3),
one at B3LYP/6-31+G(d,p) (compound_5), four at wB97XD/6-31G(d) and four at
M06-2X/6-31G(d). The M06-2X axis was added after the four-level series left
compound_7 with a one-sided but narrow rho range; it is a *second* functional on
the same geometry protocol, and it is what changes compound_7's answer.

| level | c1 beta_HRS | c1 rho | c3 beta_HRS | c3 rho | c5 beta_HRS | c5 rho | c7 beta_HRS | c7 rho |
|---|---|---|---|---|---|---|---|---|
| B3LYP/6-31G(d) | 0.616 | 0.918 | 0.785 | 6.789 | 1.517 | 0.779 | 0.617 | 1.347 |
| B3LYP/6-31G(d,p) | 0.606 | 0.948 | 0.732 | 7.830 | 1.487 | 0.810 | 0.618 | 1.463 |
| B3LYP/6-311+G(d,p) | 0.909 | 1.251 | 0.961 | 192.9 | - | - | - | - |
| B3LYP/6-31+G(d,p) | - | - | - | - | 2.381 | 1.177 | - | - |
| wB97XD/6-31G(d) | 0.441 | 1.039 | 0.672 | 3.987 | 1.350 | 0.481 | 1.053 | 1.110 |
| M06-2X/6-31G(d) | 0.479 | 0.912 | 0.842 | 73.9 | 1.424 | 0.458 | 0.975 | 0.742 |

beta_HRS spread across levels: compound_1 -28 %/+47 %, compound_3 -14 %/+22 %,
compound_5 -11 %/+57 %, compound_7 +71 %. rho spread: compound_1
0.912-1.251, compound_3 3.99-192.9 (the 6-311+G(d,p) value is a
near-degenerate double-trace, ||beta(J=1)|| = 0.016, so its rho is
numerically ill-conditioned), compound_5 0.458-1.177, compound_7
0.742-1.463.

**What the sensitivity resolves.** compound_3 keeps a single amplitude
classification (octupolar-dominated, rho 3.99-192.9) at every level. For
compound_1 (0.912-1.251), compound_5 (0.458-1.177) and compound_7
(0.742-1.463) the classification flips within the demonstrated sensitivity
and is therefore reported as **unresolved**, as the task instruction requires.
compound_7 is the member whose answer the second functional changed: on the
four-level series its rho range was one-sided (1.110-1.463, always > 1), but
M06-2X/6-31G(d) gives rho = 0.742 with ||beta(J=1)|| = 1.87 against
||beta(J=3)|| = 1.39 (10^-30 esu), so the balance now genuinely straddles 1 and
the classification is unresolved. The intensity weighting is separately more
robust: the fractional J=3 contribution is 0.248-0.383 (c1), 0.869-1.000 (c3),
0.082-0.375 (c5) and 0.190-0.489 (c7), so only compound_3's octupolar
dominance of the scattered intensity is robust across the whole series.

---

## 6. Structure and response physics

### 6.1 Structural descriptors of the four reported structures

| system | rings | ortho-fused pairs | R_g (A) | planar RMS (A) | max out-of-plane (A) | C beyond 1.0 A | xTB gap (eV) |
|---|---|---|---|---|---|---|---|
| compound_1 | 7 | 6 | 3.153 | 1.112 | 2.417 | 8 | 2.596 |
| compound_3 | 9 | 10 | 3.584 | 1.107 | 2.419 | 12 | 0.551 |
| compound_5 | 13 | 18 | 4.002 | 0.996 | 2.494 | 14 | 1.024 |
| compound_7 | 15 | 24 | 4.242 | 0.919 | 2.409 | 14 | 0.717 |

All four carbon skeletons are strongly non-planar (planar RMS 0.92-1.11 A,
maximum out-of-plane displacement 2.4-2.5 A). Ring count, ortho-fusion count
and radius of gyration grow monotonically along the series; planarity does
not (the smallest member is the least planar), and the HOMO-LUMO gap does
not.

### 6.2 Which candidate descriptors track the response?

With four members a rank comparison has at most six member pairs, so the
concordant-pair count out of six is the entire discriminating content of such
a comparison (`outputs/summary_metrics.json`). At B3LYP/6-31G(d), against the
beta_HRS order (c1 < c7 < c3 < c5):

| candidate descriptor | concordant pairs / 6 |
|---|---|
| maximum out-of-plane displacement | 5 |
| alpha (isotropic polarizability) | 4 |
| dipole moment | 4 |
| number of carbon atoms beyond 1.0 A from the plane | 4 |
| radius of gyration | 4 |
| number of rings | 4 |
| number of ortho-fused ring pairs | 4 |
| rho | 3 |
| DR | 3 |
| HRS efficiency eta | 3 |
| planar RMS deviation | 2 |
| xTB HOMO-LUMO gap | 2 |

No single descriptor reproduces the response ordering: the best candidate
(maximum out-of-plane displacement) agrees on 5 of 6 pairs, and the
"obvious" size and polarizability descriptors agree on only 4 of 6. With four
members this is weak evidence in either direction, and no correlation
coefficient or significance is claimed.

### 6.3 The supported physical reading

Three statements are supported by the evidence and are the substance of the
structure-response relation for these four members.

1. **The HRS observable is not the tensor amplitude.** The efficiency
   eta = (<beta_ZZZ^2>+<beta_XZZ^2>)/||beta||^2 varies from 0.100
   (compound_3) to 0.169 (compound_5) at the primary level, i.e. by a factor
   of 1.7. A molecule whose tensor is dominated by the octupolar (J=3)
   sector scatters far less efficiently than one whose tensor is
   dipolar-dominated, because the isotropic average of the octupolar
   sector contributes less to the two detected channels. This is why the
   strongest scatterer (compound_5) is *not* the largest-amplitude molecule,
   and it is why alpha and beta_HRS can order the four members differently.

2. **Response amplitude tracks polarizability, but only weakly.** The
   polarizability rises monotonically (306, 480, 554, 648 a.u.) and the
   tensor amplitude ||beta|| rises with it (178, 287, 428, 191 a.u. - note
   that compound_7's amplitude falls back while its polarizability does not),
   but the observable combines amplitude with efficiency, and the two factors
   vary independently, so the resulting order is non-monotonic. The
   physically supported statement is therefore a **two-factor** relation:
   beta_HRS ~ ||beta|| * sqrt(eta), with ||beta|| tracking polarizability
   and eta tracking the dipolar/octupolar character of the tensor. Neither
   factor alone orders the four members.

3. **The dipolar/octupolar character is the quantity that carries the
   physics, and it is the quantity the sensitivity study does not resolve for
   three of the four members.** compound_3 is octupolar-dominated by an
   amplitude ratio of 6.8 at the primary level (and its scattered intensity
   is 95 % octupolar), and it stays octupolar-dominated at every level tested
   (rho 3.99-192.9); the other three members have rho values that bracket 1
   within the demonstrated level spread (compound_1 0.912-1.251,
   compound_5 0.458-1.177, compound_7 0.742-1.463). The consequence for the
   structure-response relation is explicit: **within these four members the
   relation that can be stated is a relation in the tensor character and its
   efficiency weighting, not a relation in size, planarity or gap**, because
   those descriptors order the members less well than the character
   descriptors do, and because the character classification itself is
   unresolved for three of the four members. It is worth being explicit about
   what the second functional changed: on the four-level series compound_7
   looked octupolar-dominated at every level (rho 1.110-1.463, one-sided);
   adding M06-2X/6-31G(d) moved it to rho = 0.742 and made its balance
   genuinely unresolved. A classification that was stable on four levels was
   not stable on five, which is the honest reason the three-member
   "unresolved" answer is given rather than a three-member "dipolar" or
   "octupolar" answer.

### 6.4 Conformation, and what the reported geometries are

The reported structures are GFN2-xTB minima of the supplied graphs, but the
two members that needed a rebuild are **not** coiled in the reported
geometries. Using the terminal-ring definition (rings fused to exactly one
other ring through two shared atoms), compound_1's reported structure is
coiled (terminal-ring centroid separation 3.44 A, closest contact 2.85 A, 3
contacts below 3 A) while compound_3's is not (separation 3.64 A, contact
2.94 A, but the two terminal rings are on opposite ends: the farthest-apart
ring pair is 8.40 A apart with a 5.66 A contact). A conformer pool of 40
ETKDGv3 random-coordinate embeddings per molecule (deduplicated by heavy-atom
RMSD), relaxed with GFN2-xTB, gives for compound_3 a genuinely coiled
candidate with terminal-ring contact 2.68 A whose response is 2.8 times the
reported one. The GFN2-xTB energies of the reported compound_3 structure and
of that coiled candidate differ by 0.047 Hartree, so the coiled minimum is
close in energy but not identical.

Because the observable depends on the conformer for compound_3, **the reported
beta_HRS values are properties of the specific relaxed geometries named in
this report**, and no molecule-level or ensemble-averaged value is claimed
for that member. For compound_1 the conformer dependence is negligible (2 %).

---

## 7. Important intermediate results and file paths

| content | path |
|---|---|
| supplied inputs | `data/systems.json`, `data/problem_facts.json` |
| mapped SMILES actually used | `outputs/smiles/compound_{1,3,5,7}.smi` |
| primary response analysis (19 calculations) | `outputs/hrs_analysis_v4.json` |
| earlier response analysis (15 calculations, superseded) | `outputs/hrs_analysis_v3.json` |
| M06-2X/6-31G(d) Gaussian outputs | `outputs/gauss_sens/compound_{1,3,5,7}_m062x.out` |
| structural descriptors | `outputs/structure_analysis_v3.json` |
| topology verification of the repaired relaxations | `outputs/xtb_verification.json` |
| bond-set comparison (RDKit vs Open Babel vs seeds) | `outputs/topology_sets.json` |
| xTB-written topologies vs the supplied graph | `outputs/xtb_topology_verification.json` |
| geometry-quality and over-coordination audit | `outputs/geometry_quality.json` |
| connectivity-repair record | `outputs/connectivity_repair.json` |
| embedding-route diagnostic | `outputs/geometry_diag.json`, `outputs/depict2.json` |
| embedding verification and topology-locked molfiles | `outputs/embed_verification.json`, `outputs/mol_locked.json` |
| conformer-pool record | `outputs/conformers_record.json` |
| conformer-relaxed structure descriptors | `outputs/conformer_report.json` |
| conformer sensitivity of the response | `outputs/conformer_sensitivity.json` |
| unified descriptors (two ring-pair definitions) | `outputs/unified_descriptors.json` |
| derived comparators and rank analysis | `outputs/summary_metrics.json` |
| functional-path probe | `outputs/functional_probe.json` |
| repaired GFN2-xTB geometries and xTB's own topology files | `outputs/xtb_fixed/compound_{1,3}_xtb.xyz`, `outputs/xtb_fixed/compound_{1,3}_xtbtopo.mol` |
| GFN2-xTB optimisation logs | `outputs/xtb_logs/compound_c{1,3}_xtb.log`, `outputs/xtb_logs/compound_c{5,7}.log` |
| embedded and topology-locked starts | `outputs/embed/`, `outputs/mol_locked/` |
| Gaussian outputs (repaired geometries) | `outputs/gauss_fixed/compound_{1,3}_*.out` |
| Gaussian outputs (compound_5 and compound_7 level series) | `outputs/gauss_sens/compound_{5,7}_*.out` |
| analysis programs for the M06-2X axis and for the result merge | `outputs/analysis_code/hrs_analysis_v4.py`, `outputs/analysis_code/update_results_v4.py` |
| Gaussian outputs (conformer-relaxed geometries) | `outputs/gauss_fixed/compound_{1,3}_cand*.out` |
| conformer-relaxed geometries and decks | `outputs/xtb_conformers/`, `outputs/conformers/`, `outputs/g16_conformers/` |
| earlier (superseded) structures, kept for provenance | `outputs/structures/compound_{1,3}_xtb.xyz`, `outputs/hrs_analysis_v2.json` |
| analysis programs (copies of `code/*.py`) | `outputs/analysis_code/` |

---

## 8. Limitations

* One geometry per member is reported; the conformer dependence is measured
  for compound_1 and compound_3 only and is large for compound_3 (factor 2.8
  in beta_HRS). No ensemble-averaged response is claimed.
* The conformer pool was generated by ETKDGv3 with random coordinates plus
  MMFF94s and refined with GFN2-xTB; it is a search, not an exhaustive
  enumeration of the torsional manifold, and it does not include compound_5
  or compound_7.
* The sensitivity study is a point comparison at five levels of theory; it
  establishes **no calibrated error bound and no confidence interval**.
  Two functionals (PBE0, MP2) cannot deliver this observable in this
  installation at all, so the functional axis is covered by two functionals
  (wB97XD and M06-2X) rather than by a systematic functional family.
* 13 of the 19 static-response calculations print a Gaussian CPHF diagnostic
  about the largest alpha MO coefficient or the smallest alpha delta epsilon.
  The warning is functional-independent here (it appears in B3LYP, wB97XD and
  M06-2X runs alike) and therefore most likely reflects the size and
  near-degeneracy of these extended conjugated systems rather than a
  functional-specific failure, but it is an untested caveat on the individual
  tensors, and it cannot be separated from the genuine level dependence within
  the series as presented.
* rho for compound_3 at B3LYP/6-311+G(d,p) (192.9) and at M06-2X/6-31G(d)
  (73.9) is numerically ill-conditioned: ||beta(J=1)|| is 0.016 and 0.037
  against ||beta(J=3)|| of 3.06 and 2.72, so these values should not be read as
  physical ratios, only as the statement that the double trace is nearly
  zero.
* The geometry protocol is GFN2-xTB, not a DFT-optimised geometry; the
  orientation average is a self-implemented 60000-orientation quadrature
  rather than Multiwfn's own routine.
* Four members cannot establish a structural law; the rank comparisons in
  section 6.2 are reported as concordant-pair counts out of six and nothing
  stronger is claimed.
* The compound_1 and compound_3 GFN2-xTB minima found here are not
  independent of the embedding protocol that produced them; an independent
  search could land in a different basin.
