# Molecular pathway to the trans adamantyl lactone from the E-alkenyl acid, and comparison with the E-alkenyl sulfonamide

## 1. Direct answer

The acid route is computed to be **barrierless in the ring-capturing step** and the sulfonamide route is computed to require a **small but real barrier**:

| quantity | acid (E-hex-3-enoic acid) | sulfonamide (N-[(3E)-hex-3-en-1-yl]-4-methylbenzenesulfonamide) |
|---|---|---|
| local activation energy of the ring capture, dG_local | **0 kcal/mol** (bound; the computed profile has no maximum in either scan direction) | **+2.63 kcal/mol** (highest point of the computed capture profile, N16-C2 = 3.787 A) |
| difference, dDeltaG = dG_local(acid) - dG_local(sulfonamide) | **-2.63 kcal/mol** | (same quantity) |
| same local quantity against separated Ad+ + substrate | no saddle exists, so no comparable computed value (reported as a bound, not as a barrier) | +7.17 kcal/mol |
| net reaction free energy, dG_rxn | **-14.57 kcal/mol** | **-12.20 kcal/mol** |
| height of the "ionized" inventory stage | +5.39 kcal/mol | +5.39 kcal/mol |
| height of the "local cyclization" inventory stage | +7.34 kcal/mol | -18.79 kcal/mol |

The two net reaction free energies differ by only 2.37 kcal/mol, so the product
energies carry essentially no discriminating information.  What differs is the
local bond-forming step: the carboxylic oxygen traps the tertiary adamantyl
cation essentially without activation once Ad+ has added, whereas the
sulfonamide nitrogen has to overcome ~2.6 kcal/mol to reach the same kind of
five-membered ring.  The supported kinetic contrast is therefore **acid faster
than sulfonamide in the capture step, for thermodynamic reasons that are nearly
the same**.

## 2. Reaction model that was actually tested

Ad+ was allowed to add to the alkene carbon nearer the heteroatom (the
internal C3 of both substrates), which leaves the cation on the ethyl-bearing
alkene carbon (acid C14, sulfonamide C2).  The carboxylic oxygen (acid) or the
sulfonamide nitrogen (amide) then closes a five-membered ring onto that cation
(5-exo-trig): **O17-C14** for the acid, **N16-C2** for the sulfonamide.  The
substrate O-H / N-H proton is retained in every cationic state, so all local
states carry charge +1, and triflate/HFIP are treated as defined inventory
components rather than as explicit atoms.  This is a regime of *intramolecular
capture of an open carbocation*, not a concerted electrophilic
addition/cyclisation; concertedness was not assumed and was not found.

## 3. Methods, software and conventions

* Electronic structure: **ORCA 6.1.1**, `r2SCAN-3c` (def2-mTZVPP composite),
  `TightSCF`, redundant-internal-coordinate `TightOpt`, analytic `AnFreq`.
* Solvent: **C-PCM** with `epsilon 26.7` and `refrac 1.3770` (a continuum
  model of HFIP; HFIP is not a named solvent in the ORCA C-PCM table, so its
  dielectric constant and refractive index were given explicitly).
* Thermochemistry: **GoodVibes 4.3.0** (`goodvibes.api.compute_thermo`) applied
  to each ORCA output, with `QS=rrho`, `QH=False`, frequency and ZPE scale
  factors 1.0, symmetry correction off, ideal-gas standard state at 1 atm
  (101.325 kPa, i.e. 0.041571 mol/L).
* Temperature **293.15 K**: a model convention used so that the two substrate
  classes are compared on one common scale.  It is *not* an exact numerical
  statement about the experimental room temperature of the preparative
  experiment.
* Energy convention: `G_i = E_C-PCM(solution, geometry i) + Gcorr_geometry`,
  with the thermal correction computed for the same molecular state and the
  same geometry, and each thermal and standard-state contribution counted
  once.  The electronic term of every G is the ORCA C-PCM electronic energy of
  that species, so every G already carries the solution reference.
* Low frequencies: retained as computed, no quasi-harmonic treatment, no
  frequency scaling, no inversion of imaginary modes; imaginary modes of
  stationary-point candidates are reported individually.
* Analysis layer: all Python was authored under `code/` and executed through
  the managed programmable-job layer (`submit_analysis_program`), i.e.
  `code/agent_build_structures.py` (structure building, RDKit),
  `code/agent_thermo.py` (GoodVibes assembly), `code/agent_scan_profiles.py`
  (profile extraction), `code/agent_validate_geoms.py` (connectivity and
  ring-face validation), `code/agent_stereo_profiles.py` (ring face along the
  profiles), `code/agent_atom_mapping.py` (atom-numbering map).

### Atom numbering

Every geometry, deck and analysis of this run uses one self-defined numbering:
the 0-based index of the heavy atom in the ORCA coordinate block (heavy atoms
first, then the hydrogens).  The map to the supplied `data/molecules.json`
atom_id tables was verified by translating both the supplied bond table and
the supplied SMILES graph into that index space; all five checked molecules
agree (`outputs/atom_mapping.json`):

* acid substrate: json 1->16, 2->15, 3->14, 4->3, 5->2, 6->1, 7->0, 8->17
* sulfonamide substrate: json 1->0, 2->1, 3->2, 4->3, 5->14, 6->15, 7->16,
  8->17, 9->18, 10->19, 11->20 ... 17->26
* lactone product: json 1->0, 2->1, 3->2, 4->3, 5->4 ... 18->17
* pyrrolidine product: json 1->0, 2->1, 3->2, 4->3, 5->4 ... 27->26
* 1-adamantanol: json 1->0, 2->1, 3->2, 4->3 ... 11->10

## 4. Connected acid route

**Stage 1 - ether formation.**  AdOH + TfOH + HFIP -> adamantyl
hexafluoroisopropyl ether + H2O + TfOH.  The ether is an independently
optimized minimum (`outputs/orca_logs/Ad_ether_HFIP.out`, 0 imaginary modes);
the stage height is -0.10 kcal/mol relative to the initial inventory.

**Stage 2 - ionization.**  The ether -> Ad+ + OTf- + HFIP.  Ad+ and OTf- were
built from the supplied AdOH and TfOH by deleting the O-H and S-OH hydrogen and
placing the formal charge; both are optimized minima.  The stage height is
5.39 kcal/mol relative to the initial inventory, i.e. the ionization itself
costs +5.49 kcal/mol relative to the ether stage.  This is a *reaction free
energy of the inventory*, not a barrier: no transition state was computed for
the ionization.

**Stage 3 - electrophilic incorporation and intramolecular capture.**  This is
the local bond-forming event.  It was characterized by relaxed surface scans
rather than by a located saddle point:

* scan of the capture coordinate O17-C14 from the open arrangement
  (3.60 A) inwards to the closed ring (1.55 A): **monotonically downhill**,
  6/6 steps converged, total -9.08 kcal/mol;
* the same coordinate scanned **outwards** from the optimized closed oxonium:
  **monotonically uphill**, 5/5 steps converged, +9.09 kcal/mol.

  The two directions agree, so the downhill character is a property of the
  surface and not an artefact of the starting guess: **no first-order saddle
  exists along the O-C closure coordinate**, and the local activation
  requirement is reported as the bound 0 kcal/mol.

* scan of the electrophilic C-C distance Ad-C3 from 1.55 A to 3.20 A with the
  O-C distance constrained at the open value 3.60 A: the C-C bond is nearly
  isoenergetic with the separated arrangement (+1.42 kcal/mol over 5
  converged steps, with a +0.62 kcal/mol maximum at the first dissociation
  step).

  This is the one place where the two substrates differ in the *bond-strength*
  sense: the analogous sulfonamide scan costs **+9.39 kcal/mol** to dissociate
  the Ad-C bond at fixed open N-C separation.  The sulfonamide adduct keeps the
  adamantyl group bound much more strongly than the acid adduct does in the
  same open arrangement.

All six computed relaxed surface scans (electronic energies, ORCA C-PCM):

| scan | steps | relative energies per step (kcal/mol) | all steps converged | span (kcal/mol) |
|---|---|---|---|---|
| acid capture (O17-C14, 3.60 -> 1.55 A) | 6 | 0.00; -0.54; -1.48; -1.98; -3.48; -9.08 | yes | -9.08 |
| acid capture, reverse (1.54 -> 3.60 A) | 5 | 0.00; 6.32; 7.30; 8.39; 9.09 | yes | +9.09 |
| sulfonamide capture (N16-C2, 4.33 -> 1.60 A) | 6 | 0.00; 3.04; 1.11; -5.25; -16.11; -35.14 | yes | -35.14 |
| sulfonamide capture, reverse (1.54 -> 4.33 A) | 5 | 0.00; 21.15; 31.32; 34.42; 40.20 | yes | +40.20 |
| acid Ad-C3 dissociation (1.55 -> 3.20 A, O-C fixed 3.60 A) | 5 | 0.00; 0.62; -0.01; -0.05; 1.42 | yes | +1.42 |
| sulfonamide Ad-C3 dissociation (1.53 -> 3.20 A, N-C fixed 4.33 A) | 5 | 0.00; 5.66; 6.52; 7.54; 9.39 | yes | +9.39 |

**Stage 4 - the neutral trans product.**  The optimized neutral lactone
reproduces the supplied connectivity exactly (heavy-atom graph rebuilt from the
optimized coordinates gives the canonical SMILES
`CCC1OC(O)CC1C12CC3CC(CC(C3)C1)C2`, identical to the supplied `P_acid` graph) and the adamantyl and
ethyl substituents lie on opposite faces of the ring (signed distances
+1.572 A and -1.549 A from the best-fit ring plane), i.e. the
**trans** product of the supplied observation.  Ring-closure bond
O17-C14 = 1.472 A, C3-Cad = 1.546 A.

## 5. Connected sulfonamide route

The same stage 1 and stage 2 inventories apply (they do not involve the
substrate).  After Ad+ addition to C3 the cation sits on C2 and the sulfonamide
nitrogen closes the ring (N16-C2).  The computed capture profile has **one
maximum**:

| step | N16-C2 (A) | dE vs open cation (kcal/mol) |
|---|---|---|
| 1 | 4.334 | +0.00 |
| 2 | 3.787 | +3.04 |
| 3 | 3.24 | +1.11 |
| 4 | 2.694 | -5.25 |
| 5 | 2.147 | -16.11 |
| 6 | 1.6 | -35.14 |

so the local activation energy is the Gibbs energy of that highest point
minus the Gibbs energy of the open cation minimum:
G = (-1499.3315516571) - (-1499.3357447205) = +0.0041930633 Eh = **+2.63 kcal/mol**.  Against separated
Ad+ + sulfonamide the same quantity is **+7.17 kcal/mol**.  The optimized
neutral pyrrolidine reproduces the supplied `P_amide` connectivity and the
trans ring-face relation (N16-C2 = 1.481 A).

**The sulfonamide capture maximum is the maximum of a converged one-dimensional
relaxed scan, not a validated transition state.**  The two OptTS searches for
this step failed and are retained as failed candidates:
`ts_close_amide` converged to the closed ring with 17 imaginary modes
(`-2428.83 ... -51.85 cm-1`) and `ts_coupled_amide` carries 40; their Gibbs
energies are therefore *not* used as barriers anywhere in this report.

## 6. Comparison of the local activation energies

Both values are referenced to the open adduct of the **same** substrate class
(Ad+ already on C3, cation on the ethyl-bearing carbon, heteroatom not yet
bonded to it, substrate proton retained):

* acid precursor: the open arrangement at O17-C14 = 3.60 A (the first point of
  the computed capture profile; not a stationary point - one soft imaginary
  mode of -20.26 cm-1, the collapse onto the closed ring);
* sulfonamide precursor: the optimized open cation minimum (N16-C2 = 4.334 A,
  0 imaginary modes).

dG_local(acid) = 0.00 kcal/mol (bound), dG_local(sulfonamide) = +2.63 kcal/mol,
so

    dDeltaG = dG_local(acid) - dG_local(sulfonamide) = 0.00 - 2.63 = -2.63 kcal/mol

The association offsets of the two precursors are also reported so that the
comparison can be transferred to a common separated-fragment reference:
acid +9.87 kcal/mol, sulfonamide +4.54 kcal/mol, i.e.

    dG_local(amide, separated fragments) = 2.63 + 4.54 = +7.17 kcal/mol

The supported kinetic statement is a **direction**, not a rate ratio: at
293.15 K under this continuum model the acid capture of the tertiary adamantyl
cation requires no activation free energy that the computations can detect,
whereas the sulfonamide capture requires ~2.6 kcal/mol.  A 2.6 kcal/mol
difference is small compared with the uncertainty of a composite-method DFT
treatment of an ion-pair chemistry.

## 7. Net reaction free energies (balanced inventories)

Both stages of the inventories of `computational_route.md` were assembled.
Stage sums relative to the initial inventory (AdOH + X + TfOH + HFIP):

| stage (height relative to the initial inventory) | acid (kcal/mol) | sulfonamide (kcal/mol) |
|---|---|---|
| initial | 0.00 | 0.00 |
| ether | -0.10 | -0.10 |
| ionized | 5.39 | 5.39 |
| local | 7.34 | -18.79 |
| final | -14.57 | -12.20 |

Successive stage-to-stage differences of the same inventories:

| step (stage-to-stage difference) | acid (kcal/mol) | sulfonamide (kcal/mol) |
|---|---|---|
| ether formation (ether - initial) | -0.10 | -0.10 |
| ionization (ionized - ether) | 5.49 | 5.49 |
| local cyclization (local - ionized) | 1.95 | -24.19 |
| deprotonation (final - local) | -21.91 | 6.59 |
| **net reaction (final - initial)** | **-14.57** | **-12.20** |

Only the "local cyclization" line differs markedly between the two systems
(1.95 kcal/mol for the acid against -24.19 kcal/mol for the sulfonamide);
the ether formation and the ionization are identical, because they do not
involve the substrate, and the deprotonation differs only because it is
compensated by the product energies.

The net transformation is computed separately for the two substrates, with the
regenerated TfOH and HFIP cancelled:

**Acid**

    dG_rxn = G(P_acid_trans) + G(H2O) - G(AdOH) - G(S_acid)
           = (-774.1561199233) + (-76.4244591341) - (-465.6324781752) - (-384.9248880276)
           = -0.0232128545 Eh = -14.57 kcal/mol

**Sulfonamide**

    dG_rxn = G(P_amide_trans) + G(H2O) - G(AdOH) - G(S_amide)
           = (-1498.9626116102) + (-76.4244591341) - (-465.6324781752) - (-1109.7351430824)
           = -0.0194494866 Eh = -12.20 kcal/mol

Both net reactions are exergonic and the two values differ by only 2.37
kcal/mol, so the *net* thermodynamic driving forces cannot rank the two
substrate classes.  The stage-to-stage differences point the other way: forming
the protonated pyrrolidinium from Ad+ and the sulfonamide is **more** exergonic
(-24.19 kcal/mol) than forming the protonated lactone from Ad+ and the acid
(+1.95 kcal/mol), and yet it is the sulfonamide capture that carries the
activation barrier while the acid capture has none that the computations can
detect.

**Thermodynamic driving direction and local kinetic accessibility are
therefore different statements here.**  Both substrates can reach an
exergonic product; the acid does so without a capture barrier, the sulfonamide
does not, and the more favourable overall cyclization of the sulfonamide does
not make that step faster.  The kinetic contrast therefore comes from the local
capture step and not from the thermodynamic driving force.

## 8. Stereochemistry

Ring-face assignment of every closed geometry of the computed capture
profiles (signed distances of the adamantyl bridgehead and of the ethyl CH2
from the best-fit plane of the five-membered ring; opposite signs = trans):

| profile | relation along the profile |
|---|---|
| acid capture, forward | trans at 3.6 A, trans at 3.19 A, trans at 2.78 A, trans at 2.37 A, trans at 1.96 A, cis at 1.55 A |
| acid capture, reverse | cis at 1.54 A, trans at 2.055 A, trans at 2.57 A, trans at 3.085 A, trans at 3.6 A |
| sulfonamide capture, forward | trans at 4.334 A, trans at 3.787 A, trans at 3.24 A, trans at 2.694 A, trans at 2.147 A, trans at 1.6 A |
| sulfonamide capture, reverse | trans at 1.54 A, trans at 2.237 A, cis at 2.935 A, cis at 3.633 A, trans at 4.33 A |

The two paths differ here.  The **sulfonamide** profile stays trans from the
open cation all the way to the closed pyrrolidinium, so the computed
sulfonamide path delivers the trans diastereomer of the supplied product.  The
**acid** profile is trans only while the ring is still open (down to O17-C14 =
1.96 A); at the closed end of that profile (1.55 A) the adamantyl group lies
essentially in the ring plane (signed distance +0.17 A), and the neutral
lactone built from that cation is the **cis** diastereomer.  The separately
constructed trans lactone lies **4.21 kcal/mol lower**:
G(P_acid_trans) - G(P_acid_cis) = -0.0067122933 Eh = -4.21 kcal/mol.

So the computations establish that the trans lactone is the thermodynamically
lower diastereomer and that the sulfonamide path is trans-selective, but the
computed acid path closes to the cis-like diastereomer.  **The origin of the
observed trans selectivity of the acid reaction is not resolved by these
computations**: a trans-selective acid capture path, a post-closure
equilibration, or a different precursor conformation would each be needed, and
none of them was computed here.

## 9. What the differences support, and what they do not

**Supported.**

1. A molecular pathway for the observed trans adamantyl lactone: ether
   formation with water release, ionization to Ad+, electrophilic C-C
   incorporation at C3 with the cation on C14, intramolecular O17-C14 closure
   of the five-membered ring, deprotonation to the supplied trans lactone.
2. The corresponding sulfonamide pathway with the same first two stages and
   the same C-C incorporation, but N16-C2 closure onto the cation at C2.
3. A local activation contrast of **-2.63 kcal/mol** (acid minus sulfonamide)
   under matched precursor definitions: the acid capture is the less demanding
   step.
4. Two exergonic net reactions, **-14.57** and **-12.20 kcal/mol**, whose
   difference is too small to rank the substrate classes.

**Not supported / not computed.**

* No validated first-order transition state exists for either capture step.
  The acid assignment rests on a computed profile that is monotonic in both
  directions; the sulfonamide value rests on the maximum of a converged
  one-dimensional scan.
* The C-C bond-forming event itself has no validated saddle point:
  `ts_add_acid` failed to converge and `ts_add_amide` converged to the
  open-carbocation minimum itself.
* No transition state was computed for the ether-formation or ionization
  stages, so the +5.39 kcal/mol "ionized" height is a reaction free energy of
  an inventory, not a barrier.
* Cis pathways, alternative regiochemistry, the complete 1,1/1,2 network and
  exact yields were not computed and are not claimed; 293.15 K is a comparison
  convention, not the experimental temperature.
* The computed acid capture path reaches the cis-like diastereomer, so the
  origin of the observed trans selectivity in the acid reaction is **not**
  established by these computations (see section 8).

## 10. Where the evidence is

Native inputs (ORCA decks), native outputs (ORCA stdout logs), geometries and
analyses:

| content | files |
|---|---|
| 37 retained ORCA input decks | `code/orca_runs/*/input.inp` |
| 29 retained ORCA stdout logs | `outputs/orca_logs/*.out` |
| optimized product / cation geometries | `outputs/geometries/*.xyz` |
| IRC endpoints of the failed acid TS candidate | `outputs/irc/ts_close_acid_IRC_F.xyz`, `outputs/irc/ts_close_acid_IRC_B.xyz` |
| scan trajectories (per-step geometries) | `outputs/scan_close_acid.allxyz`, `outputs/scan_close_acid_reverse.allxyz`, `outputs/scan_close_amide.allxyz`, `outputs/scan_close_amide_reverse.allxyz`, `outputs/scan_add_acid.allxyz`, `outputs/scan_add_amide.allxyz` |
| thermochemistry assembly | `outputs/thermo.json`, `outputs/thermo_report.json`, `outputs/thermo_index.json` |
| scan profiles | `outputs/scan_profiles.json`, `outputs/scan_profiles_report.json` |
| connectivity / ring-face validation | `outputs/product_validation.json`, `outputs/product_validation_report.json` |
| ring face along the profiles | `outputs/stereo_profiles.json` |
| cis lactone | `outputs/cis_lactone.json`, `outputs/orca_logs/P_acid_cis.out` |
| atom-numbering map | `outputs/atom_mapping.json` |
| structure manifest (construction provenance) | `outputs/structure_manifest.json` |
| managed job records (inputs, stdout, resource use) | `outputs/execution_jobs/job_*/` |

Machine-readable results: `report/results.json` (`case_id` = `case_09`).
