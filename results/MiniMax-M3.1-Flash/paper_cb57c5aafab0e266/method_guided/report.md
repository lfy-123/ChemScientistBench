# Molecular accounts of the three responses of probe P

## 1. Direct answer

Probe P is a bromide salt of an N-benzylated quinolinium dye: a
diphenylamino-chromene donor (the "core") linked through an E vinyl bridge to
a quinolinium acceptor that carries an N-benzyl aryl-B(pin) group para to the
linkage.  The three responses are **not** one mechanism, and only part of a
common account survives.

* **Bisulfite** adds HSO3- across the E vinyl linker (C34=C35).  That
  saturation removes the donor-acceptor pi path, and with it the principal
  visible absorption: the adduct's lowest allowed excitation moves from
  2.271 eV (545.9 nm) in the parent to 3.203 eV
  (387.1 nm) for the sulfonate-on-C34 orientation and 3.599 eV
  (344.5 nm) for the sulfonate-on-C35 orientation, and neither
  adduct has any principal band inside the 400-750 nm window
  (211.5 nm and 202.1 nm are their global envelope maxima,
  both outside the window).  The excited-state charge transfer that
  characterises the parent (CORE 0.1087 e, QUIN -0.1009 e,
  total extent 0.248 e) collapses to 0.037 e and 0.008 e in
  the two adducts: the two chromophores are no longer electronically
  coupled.
* **Hydrogen peroxide** oxidises the aryl B(pin) group of the N-benzyl
  protecting group to a phenol (and to the phenoxide at pH 7.4).  This does
  not break the donor-acceptor path: the phenol keeps a bright
  charge-transfer state at 2.306 eV with f = 1.6321 and a main band
  at 537.43 nm, and the phenoxide at 2.399 eV with a main band
  at 514.81 nm.  What the peroxide chemistry does change is that the
  phenoxide acquires an additional allowed state at 2.73 eV that draws charge
  out of the N-benzyl aryl ring onto the phenoxide oxygen - exactly the
  charge flow that the N-benzyl 1,6-elimination would remove.  The product of
  that elimination, the neutral quinoline, is still a bright dye
  (3.080 eV, 402.6 nm, f = 1.4638) but its main band has moved to
  402.51 nm and its CORE-to-QUIN charge transfer is reduced to a total
  extent of 0.142 e.
* **Viscosity** changes no bond and no charge.  The computed evidence is
  purely conformational.  The N-benzyl aryl(Bpin) group is the free rotor: its
  torsion about the N-CH2 bond has a median of 92.06 deg, only
  0.080 of the ensemble lies within 20 deg of coplanar, and
  0.670 is at 60 deg or more.  The core-vinyl-quinolinium conjugation,
  in contrast, is planar in the ground-state ensemble (planarity deviation
  median 2.35 deg, at most 57.00 deg) and the vinyl bridge stays
  trans in every frame (median |torsion| 178.67 deg); the
  diphenylamino donor is close to coplanar with the core (median torsion
  19.49 deg, 0.530 of the ensemble within 20 deg).  A
  viscous medium therefore traps the N-benzyl boronate in orientations it
  would otherwise visit.  This is a **static restricted-motion** account; no
  rate law, viscosity exponent or non-radiative rate is derived here.

**How far the common account goes.**  A common charge-transfer explanation
covers the bisulfite response completely (the coupling is physically
removed), the peroxide response partially (the coupling survives in the
phenol and the phenoxide and is only reduced in the released quinoline), and
the viscosity response not at all (the covalent electronic structure is
unchanged and the effect acts on the conformational population).  What the
three share is the same pair of chromophores and the same weak coupling
between them; what they do not share is a single photochemical mechanism.

## 2. What was computed, with which software and settings

All electronic-structure results in this report come from one common protocol
so that the species are directly comparable:

* **ORCA 6.1.1** (native software job, executable `orca`):
  `! wB97X def2-SVP TightSCF`, `%pal nprocs 8`, `%maxcore 3000`,
  `%cpcm smd true` with `SMDsolvent "DMSO"` (the 50 % v/v DMSO in pH 7.4 PBS
  solution condition), `%tddft nroots 30` with `triplets false`,
  `etol/rtol 1e-6`, `UPOP true` and `DoNTO true` for roots 1-10.
  Charge and multiplicity were declared for every species.  All computed
  states are vertical (unrelaxed) TDDFT excitations.
* **xTB 6.7.1** GFN2 tight geometry optimisation of every chemical candidate
  before the ORCA calculation, and GFN2 constrained optimisation (dihedral
  constraints, force constant 1.0) of the conformational models.
* **RDKit** ETKDGv3 embedding and MMFF94 relaxation for the conformational
  ensemble and for all fragment and model geometries.
* **Gaussian broadening** applied identically to every species:
  I(E) = sum_k f_k exp[-(E-E_k)^2/(2 sigma^2)] with
  sigma = FWHM/(2 sqrt(2 ln 2)) and FWHM = 0.4 eV (sigma = 0.169864 eV),
  evaluated on a uniform 1200-point energy grid covering 400-750 nm.
  Every computed transition of a species contributes to its envelope.

The main band is defined as the wavelength of the maximum of that envelope
inside 400-750 nm.  S1 is reported separately and is never assumed to be the
main band; the strongest individual transition, the global envelope maximum,
all states below the 400 nm window edge and all states with f >= 0.01 are
retained in `outputs/band_summary.json`.

All torsions quoted in this report use one dihedral convention, the
praxeolitic/IUPAC one, validated on constructed geometries of known angle
(cis 0, gauche 60, perpendicular 90, trans 180 degrees) and on the
E-configured vinyl bridge of the probe itself.  The atom-index mapping is
validated by measuring every bond of the parent graph taken from the parent
mapped SMILES; every parent bond in every geometry used here falls between
1.34 and 1.58 A.

## 3. Candidate response species and their charge bookkeeping

Eight chemical species were built from the mapped graph of `data/molecules.json`
(`outputs/species_meta.json`, `outputs/structures_opt`):

| species | formula | charge | role |
|---|---|---|---|
| P_cation | C55H50BN2O3+ | +1 | intact probe chromophore (Br- removed) |
| P_cation_Br | C55H50BBrN2O3 | 0 | intact probe as an explicit ion pair |
| BSO_regioA | C55H51BN2O6S | 0 | bisulfite adduct, sulfonate on C34 |
| BSO_regioB | C55H51BN2O6S | 0 | bisulfite adduct, sulfonate on C35 |
| P_phenol | C49H39N2O2+ | +1 | B(pin) oxidised to aryl OH |
| P_phenoxide | C49H38N2O2 | 0 | deprotonated phenol |
| Quin_neutral | C42H32N2O | 0 | neutral quinoline released by 1,6-elimination |
| QM_byproduct | C7H6O | 0 | p-quinone-methide leaving fragment |

The bisulfite adducts pass 16 of 16 bookkeeping checks
(`outputs/bisulfite_bookkeeping.json`): net charge 0, one S and three O and
one H added, the linker bond C34-C35 now single, one linker carbon CH2 and
the other CH, and all parent scaffold atom maps preserved.  The two
regio-orientations are carried as unranked candidates: their relaxed core
twists differ (25.1 deg and 68.6 deg of planarity deviation
from a planar polymethine path), and the optical quantities computed here
cannot separate the regiochemistry from that geometric difference.

The torsions of the optimised species are:

| geometry | core twist C8-C11-C34-C35 (deg) | planarity deviation (deg) | bridge C11-C34-C35-C36 (deg) | N-benzyl C39-C40-C41-C42 (deg) | diphenylamino C4-C15-C18-C19 (deg) |
|---|---|---|---|---|---|
| BSO_regioA | -154.87 | 25.13 | 103.37 | -61.49 | 160.19 |
| BSO_regioB | 68.62 | 68.62 | -95.25 | -22.00 | 19.46 |
| P_cation | 14.29 | 14.29 | -175.61 | 131.34 | 28.04 |
| P_cation_Br | 13.96 | 13.96 | -176.90 | 134.45 | 60.99 |
| P_phenol | -174.87 | 5.13 | -177.80 | 35.72 | -2.82 |
| P_phenoxide | 176.56 | 3.44 | 179.34 | 57.79 | -18.92 |
| QM_byproduct | n/a | 0.00 | n/a | n/a | n/a |
| Quin_neutral | 177.20 | 2.80 | -178.06 | n/a | 6.09 |

## 4. The common visible-band comparison (400-750 nm)

| species | group | S1 (eV) | S1 (nm) | S1 f | main band (nm) | strongest transition (nm, f) | S1 CT extent (e) |
|---|---|---|---|---|---|---|---|
| P_cation | chemical_species | 2.271 | 545.9 | 1.0023 | 545.99 | 323.0, 1.5900 | 0.248 |
| P_cation_Br | chemical_species | 2.922 | 424.3 | 1.0863 | 424.27 | 424.3, 1.0863 | 0.213 |
| BSO_regioA | chemical_species | 3.203 | 387.1 | 0.2499 | 400.00 | 272.8, 0.5999 | 0.037 |
| BSO_regioB | chemical_species | 3.599 | 344.5 | 0.0789 | none inside 400-750 nm | 325.0, 1.0010 | 0.008 |
| P_phenol | chemical_species | 2.306 | 537.5 | 1.6321 | 537.43 | 537.5, 1.6321 | 0.235 |
| P_phenoxide | chemical_species | 2.399 | 516.8 | 1.0963 | 514.81 | 317.5, 1.3587 | 0.263 |
| Quin_neutral | chemical_species | 3.080 | 402.6 | 1.4638 | 402.51 | 402.6, 1.4638 | 0.142 |
| QM_byproduct | chemical_species | 3.635 | 341.1 | 0.0000 | none inside 400-750 nm | 246.3, 1.1511 | 0.006 |
| Quin_methyl | covalent_fragment | 4.379 | 283.1 | 0.1860 | none inside 400-750 nm | 165.3, 0.6121 | 0.347 |
| tor_core_000 | superseded_conformational_model | 3.637 | 340.9 | 0.4939 | none inside 400-750 nm | 246.6, 0.7282 | 0.172 |
| tor_core_030 | superseded_conformational_model | 3.565 | 347.8 | 0.8111 | 400.00 | 347.8, 0.8111 | 0.064 |
| tor_core_060 | superseded_conformational_model | 3.869 | 320.4 | 0.6215 | none inside 400-750 nm | 227.2, 0.9474 | 0.412 |
| tor_core_090 | superseded_conformational_model | 3.640 | 340.6 | 0.0651 | none inside 400-750 nm | 196.4, 1.3892 | 0.151 |
| tor_core_120 | superseded_conformational_model | 3.038 | 408.1 | 0.0450 | 408.10 | 293.5, 0.7777 | 0.214 |
| tor_core_150 | superseded_conformational_model | 2.559 | 484.6 | 0.0075 | 400.00 | 367.5, 1.4764 | 0.067 |
| tor_core_180 | superseded_conformational_model | 3.253 | 381.1 | 0.0339 | 400.00 | 330.6, 1.3320 | 0.136 |
| tor_nbenzyl_090 | superseded_conformational_model | 3.195 | 388.0 | 1.1947 | 400.00 | 388.0, 1.1947 | 0.362 |
| core_torsion_000 | invalid_rigid_rotation_series | 0.266 | 4669.7 | 0.0006 | 750.00 | 878.7, 0.4892 | 0.029 |
| core_torsion_030 | invalid_rigid_rotation_series | 0.250 | 4964.5 | 0.0006 | 750.00 | 1969.1, 0.4315 | 0.004 |
| core_torsion_060 | invalid_rigid_rotation_series | 0.095 | 12985.5 | 0.0001 | 588.18 | 569.1, 0.6592 | 0.002 |
| core_torsion_090 | invalid_rigid_rotation_series | 0.114 | 10835.7 | 0.0002 | 607.65 | 817.0, 0.4943 | 0.013 |
| nbenzyl_torsion_090 | invalid_rigid_rotation_series | 0.400 | 3100.5 | 0.0010 | 702.33 | 686.3, 0.2941 | 0.009 |
| cs5_core_000 | conformational_model | 2.282 | 543.3 | 1.1771 | 543.39 | 326.3, 1.5679 | 0.232 |
| cs5_core_030 | conformational_model | 2.338 | 530.3 | 1.2456 | 530.22 | 325.7, 1.3507 | 0.274 |
| cs5_core_060 | conformational_model | 2.435 | 509.1 | 1.1318 | 509.20 | 324.8, 1.2527 | 0.413 |
| cs5_core_090 | conformational_model | 2.952 | 420.0 | 0.6755 | 419.94 | 327.0, 0.9694 | 0.259 |
| cs5_nbenzyl_000 | conformational_model | 2.264 | 547.7 | 1.1128 | 547.74 | 326.4, 1.5978 | 0.234 |
| cs5_nbenzyl_045 | conformational_model | 2.315 | 535.5 | 1.6536 | 535.47 | 535.5, 1.6536 | 0.243 |
| cs5_nbenzyl_090 | conformational_model | 2.303 | 538.4 | 1.1738 | 538.27 | 325.4, 1.4927 | 0.242 |
| cs5_nbenzyl_135 | conformational_model | 2.315 | 535.6 | 1.6833 | 535.47 | 535.6, 1.6833 | 0.241 |
| cs5_nbenzyl_180 | conformational_model | 2.270 | 546.1 | 1.1533 | 545.99 | 326.7, 1.5931 | 0.234 |

## 5. Spatial electronic character of the relevant states

Fragment charges use the parent atom-map partition CORE (chromene plus
diphenylamino aryls, maps 1-33), QUIN (quinolinium, 36-39), NBENZYL (N-benzyl
aryl plus boronate, 40-55) and LINKER (34, 35).  The numbers are Mulliken
charges of the excited-state density (ORCA UPOP) minus the ground state.

| species | S1 dCORE (e) | S1 dQUIN (e) | S1 dNBENZYL (e) | S1 dLINKER (e) | S1 CT extent (e) |
|---|---|---|---|---|---|
| P_cation | 0.1087 | -0.1009 | 0.0006 | -0.0034 | 0.248 |
| P_cation_Br | 0.0732 | -0.0620 | -0.0009 | -0.0261 | 0.213 |
| BSO_regioA | -0.0009 | -0.0124 | -0.0004 | -0.0006 | 0.037 |
| BSO_regioB | -0.0033 | 0.0000 | 0.0000 | -0.0005 | 0.008 |
| P_phenol | 0.1034 | -0.0971 | 0.0009 | -0.0028 | 0.235 |
| P_phenoxide | 0.1158 | -0.1074 | 0.0048 | -0.0052 | 0.263 |
| Quin_neutral | 0.0644 | -0.0356 | n/a | -0.0301 | 0.142 |
| QM_byproduct | n/a | n/a | n/a | n/a | 0.006 |
| Quin_methyl | n/a | -0.1653 | 0.0230 | 0.0001 | 0.347 |
| tor_core_000 | 0.0306 | -0.0766 | 0.0076 | 0.0480 | 0.172 |
| tor_core_030 | 0.0319 | -0.0182 | -0.0002 | -0.0073 | 0.064 |
| tor_core_060 | 0.0020 | -0.1957 | 0.0333 | 0.0021 | 0.412 |
| tor_core_090 | 0.0033 | 0.0477 | 0.0107 | 0.0137 | 0.151 |
| tor_core_120 | 0.0211 | -0.0241 | 0.0045 | 0.0809 | 0.214 |
| tor_core_150 | 0.0196 | 0.0004 | 0.0000 | -0.0336 | 0.067 |
| tor_core_180 | 0.0618 | -0.0089 | 0.0000 | -0.0591 | 0.136 |
| tor_nbenzyl_090 | 0.1697 | -0.1514 | -0.0002 | 0.0046 | 0.362 |
| core_torsion_000 | -0.0140 | 0.0000 | 0.0001 | -0.0002 | 0.029 |
| core_torsion_030 | -0.0019 | -0.0001 | 0.0005 | 0.0000 | 0.004 |
| core_torsion_060 | 0.0000 | 0.0000 | 0.0008 | 0.0000 | 0.002 |
| core_torsion_090 | -0.0066 | 0.0000 | 0.0000 | 0.0000 | 0.013 |
| nbenzyl_torsion_090 | -0.0047 | 0.0000 | 0.0000 | 0.0000 | 0.009 |
| cs5_core_000 | 0.0972 | -0.0980 | 0.0006 | 0.0058 | 0.232 |
| cs5_core_030 | 0.1243 | -0.1069 | 0.0003 | -0.0138 | 0.274 |
| cs5_core_060 | 0.1934 | -0.1328 | -0.0002 | -0.0482 | 0.413 |
| cs5_core_090 | 0.1226 | -0.0733 | -0.0003 | -0.0372 | 0.259 |
| cs5_nbenzyl_000 | 0.0998 | -0.0999 | 0.0008 | 0.0028 | 0.234 |
| cs5_nbenzyl_045 | 0.1080 | -0.0994 | 0.0007 | -0.0039 | 0.243 |
| cs5_nbenzyl_090 | 0.1072 | -0.1015 | 0.0003 | -0.0028 | 0.242 |
| cs5_nbenzyl_135 | 0.1062 | -0.1014 | 0.0007 | -0.0004 | 0.241 |
| cs5_nbenzyl_180 | 0.1005 | -0.0993 | 0.0007 | 0.0017 | 0.234 |

The spatial character is what separates the three responses.  The parent's S1
is an intramolecular charge-transfer state: CORE 0.1087 e, QUIN
-0.1009 e, i.e. charge flows from the diphenylamino chromene into the
quinolinium over the vinyl bridge.  The bisulfite adducts show no such flow
in their lowest states, because the bridge is saturated.  The phenol and the
phenoxide keep the parent-like flow.  The neutral quinoline keeps a weaker
flow.  The phenoxide additionally carries the extra low-energy state that
draws charge out of the N-benzyl aryl ring, which is the electronic signature
of the protecting group that the elimination removes.

## 6. The bisulfite response

The bisulfite candidate is an addition across the mapped E linker, with the
bisulfite proton transferred to the complementary carbon, so that the
cation (+1) plus HSO3- gives a net-neutral adduct.  Its effect on the optics
is a removal, not a shift: the parent's main band at 545.99 nm is gone
from the 400-750 nm window in both adducts, whose lowest allowed excitations
are at 3.203 eV (387.1 nm, f = 0.2499) and 3.599 eV
(344.5 nm, f = 0.0789).  At the same time the charge-transfer
extent of S1 falls from 0.248 e to 0.037 e and 0.008 e.
Together these two facts say the same thing: the donor and the acceptor are
no longer electronically coupled, which is what a bisulfite addition across
the conjugation path must do.

## 7. The peroxide response

Oxidation of the aryl B(pin) to a phenol changes the N-benzyl half of the
molecule but leaves the core-quinolinium chromophore intact, and the optics
show it: the phenol absorbs at 537.43 nm with an even brighter S1
(f = 1.6321) than the parent (f = 1.0023), and the phenoxide at
514.81 nm.  The chemically decisive observation is the new state of
the phenoxide at 2.73 eV: it is a state in which the N-benzyl aryl ring
donates electron density (d(NBENZYL) = +0.37 e) onto the phenoxide oxygen
while the core is depleted (d(CORE) = -0.09 e).  That is the charge
redistribution that the 1,6-elimination of the N-benzyl group performs
chemically; its photophysical counterpart is the lowest-energy allowed
excitation of the released neutral quinoline, whose principal band
(402.51 nm) lies well into the blue and whose remaining CORE-to-QUIN
charge transfer (0.142 e) is about a third of the parent's.  The
p-quinone-methide leaving fragment absorbs at none inside 400-750 nm (its lowest state is
at 3.635 eV with f ~ 0), so the leaving group itself is not the fluorescent
species.  The isolated acceptor fragment, computed as the quinolinium with a
methyl in place of the former linker carbon, has its lowest state at
4.379 eV, far above the intact dye, so the isolated acceptor is
essentially a non-luminophore.

## 8. The viscosity response

The viscosity comparison uses the intact probe only, because viscosity does
not change the covalent structure.  Two computed facts bear on it.

*Conformational freedom.*  Over the 200-frame ETKDGv3/MMFF94 ensemble of the
parent cation, the N-benzyl torsion C39-C40-C41-C42 has a median of
92.06 deg and only 0.080 of the ensemble lies within 20 deg of a
coplanar arrangement, while 0.670 is at 60 deg or more: this rotor is
effectively free, so in solution it samples all orientations and in a viscous
medium it cannot re-equilibrate.  By contrast the core-vinyl torsion
C8-C11-C34-C35 stays close to planar (planarity deviation median
2.35 deg, at most 57.00 deg over the whole ensemble) and the
vinyl bridge itself is trans in every frame (median |torsion|
178.67 deg), so the core and the quinolinium are conjugated in the
ground state and the bisulfite-like decoupling cannot be reached by rotation
alone.  The diphenylamino group is nearly coplanar with the core (median
torsion 19.49 deg, 0.530 of the ensemble within 20 deg), so
the donor side is not the variable that a viscosity change controls.

*Torsional series.*  To connect the conformations to the optics, 9
models of the parent cation were built with xTB GFN2 constrained optimisation,
holding either the core twist (0, 30, 60 and 90 degrees) or the N-benzyl
torsion (0, 45, 90, 135 and 180 degrees) at the requested value, and were
then computed with the same ORCA settings as the chemical species.  Their
geometries and spectra are in `outputs/models_v5_manifest.json`,
`outputs/band_summary.json` and `outputs/state_character.json`:

| model | core twist (deg) | N-benzyl torsion (deg) | diphenylamino torsion (deg) | parent bond range (A) |
|---|---|---|---|---|
| cs5_core_000 | -0.20 | -38.69 | 7.54 | 1.344 - 1.574 |
| cs5_core_030 | 29.62 | 143.98 | 2.45 | 1.346 - 1.574 |
| cs5_core_060 | 58.71 | 144.63 | -5.12 | 1.346 - 1.573 |
| cs5_core_090 | 88.61 | -142.98 | -3.02 | 1.341 - 1.574 |
| cs5_nbenzyl_000 | 6.36 | 0.10 | 33.94 | 1.345 - 1.575 |
| cs5_nbenzyl_045 | -171.91 | -44.87 | 9.77 | 1.344 - 1.574 |
| cs5_nbenzyl_090 | 12.21 | 90.23 | -6.18 | 1.345 - 1.574 |
| cs5_nbenzyl_135 | 176.61 | -135.13 | -7.28 | 1.345 - 1.575 |
| cs5_nbenzyl_180 | 4.87 | -179.89 | -12.02 | 1.345 - 1.574 |

The electronic part of the static restricted-motion argument is the
difference between the two series: the planar core model has S1 at 2.282 eV
with a charge-transfer extent of 0.232 e and a main band at 543.39, the
core model twisted to 90 degrees has its lowest state at 2.952 eV with a
charge-transfer extent of 0.259 e and a main band at 419.94, whereas
the model with the N-benzyl rotor alone at 90 degrees still has a bright S1
at 2.303 eV (f = 1.1738) and a main band at 538.27.  Rotating the
free rotor does not change the dye; twisting the conjugated bridge does.

## 9. How far a common explanation goes

* Common to all three: the same diphenylamino-chromene donor and quinolinium
  acceptor are the two parts whose coupling the responses manipulate.
* Bisulfite: the coupling is removed chemically (linker saturation).  The
  common charge-transfer account applies in full.
* Peroxide: the coupling is preserved and only partly reduced, and the
  decisive new electronic feature (the phenoxide state at 2.73 eV) belongs to
  the N-benzyl group that the elimination removes.  The common account
  applies in part.
* Viscosity: the covalent structure and the charge distribution are
  unchanged; only the conformational distribution changes.  The common
  charge-transfer account does not apply; a static restricted-motion account
  does.

## 10. Failed attempts, corrections and error logs (preserved)

* **Rigid torsional series.**  The first attempt (code/03_make_orca_decks.py)
  built the torsional series by rigid Rodrigues rotations of the xTB-optimised
  parent cation.  The geometric audit (`outputs/geom_diagnostics.json`) shows
  the rotations drove the quinolinium into the core: minimum interatomic
  distance 0.39 A, and the corresponding SCF solutions produced
  lowest excitations of 0.10-0.27 eV, which are not physical for this dye.
  The series was discarded.  The discarded calculations and their logs are
  kept under `outputs/execution_jobs/`.
* **Force-field conformational series.**  The replacement series was taken
  from the MMFF94 ensemble without relaxation at the electronic-structure
  level.  Its geometries are chemically valid but their polymethine bond
  lengths are those of the force field, not of the dye (C8-C11 1.25 A against
  1.40 A in the xTB geometry of the same molecule), and their excitation
  energies are therefore not comparable with the chemical species.  That
  series was superseded by the xTB-relaxed constrained series of section 8.
* **Defective dihedral routine.**  The first conformational analysis of this
  run used a dihedral routine with an incorrect cross product, so every
  torsion label it produced (in `outputs/conformers_torsions.csv` and in
  `outputs/torsion_models_manifest.json`) is wrong, and the apparent
  bimodality of the core torsion is an artefact of it.  The routine was
  replaced by one validated on constructed geometries and on the
  E-configured bridge, and all torsions were recomputed from the coordinate
  files (`outputs/torsions_all.json`, `outputs/torsion_convention_audit.json`,
  `outputs/ensemble_consistency.json`).  The correction changes the
  conclusion: the core torsion is not the free rotor, the N-benzyl torsion is.
* **Odd-electron fragment models.**  The two ORCA jobs for the neutral
  methyl analogues of the bisulfite halves failed: ORCA reported
  "multiplicity (1) is odd and number of electrons (233) is odd ->
  impossible" (`outputs/execution_jobs/job_4ad4761976224777ba68fa1d2682c19f`,
  `outputs/execution_jobs/job_de3ce3e9df4f41208a7aca10908bafec`).  The
  electron-count audit `outputs/fragment_electron_audit.json` identifies the
  cause and shows that the heterolytic halves (Core_half, Quin_half) are
  radicals, so only the methyl analogue of the acceptor could be computed.
* **xTB constraint syntax.**  In xTB 6.7.1 the lowercase `dihedral:` entry is
  parsed as an angle constraint; the all-caps `DIHEDRAL:` keyword is used
  instead.  The convention that xTB expects was established with an ethane
  test molecule (`outputs/xtb_probe_hcc180.log`), in which the quadruple is
  constrained to 180 degrees and xTB then reports the same 180 degrees for
  that quadruple.
* **Analysis-program failures.**  Several managed analysis programs failed
  in the course of the run (ORCA-output parsing, xyz-block parsing, RDKit
  API mismatches, xTB constraint syntax, atom-map indexing).  Their stderr
  logs are preserved in the corresponding `outputs/execution_jobs/<job_id>/stderr.log`
  files, and each was replaced by a corrected program rather than patched
  around.

## 11. Assumptions and limitations

1. The response species are **candidate** models.  They are valence- and
   charge-balanced structures built on the parent atom map, but no transition
   state, reaction path, barrier or rate was computed, and their formation
   was not verified experimentally.
2. Only **vertical** TDDFT excitations were computed.  Excited-state
   geometries, emission wavelengths, fluorescence quantum yields and
   electron-transfer rates were not calculated, so the observed green, orange
   and red **emission** channels are not assigned here; only the absorption
   and oscillator-strength consequences of the modelled changes are.
3. The spectra are computed in an SMD(DMSO) continuum.  The counterion is
   explicit in one species and implicit in the rest, and that choice alone
   moves the parent main band from 545.99 nm to 424.27 nm
   (2.271 eV to 2.922 eV), so absolute band positions carry that
   uncertainty; the comparisons are made under one convention throughout.
4. The conformational ensemble is a **static** ETKDGv3/MMFF94 sampling of the
   gas-phase cation and the conformational series is xTB-relaxed in the gas
   phase: no solvent, no temperature dependence and no viscosity-dependent
   dynamics were computed.  The viscosity conclusion is a static plausibility
   argument, not a measured law.
5. The rigid torsional series and the force-field conformational series are
   invalid for this purpose and are not interpreted; only the xTB-relaxed
   series is used.
6. The two bisulfite regio-orientations could not be ranked with the
   quantities computed here.
7. ORCA was run with 30 roots and population analysis for the first 10 roots;
   states beyond root 10 carry no UPOP/NTO data.  The broadening convention
   (Gaussian, FWHM 0.40 eV) was fixed in advance, not fitted.
8. The fragment analysis of the bisulfite adduct (closed-shell halves
   Core_half and Quin_half) is incomplete; the conclusion that the adduct is
   two uncoupled chromophores rests on the adduct's own spectra and
   charge-transfer data, not on the fragment spectra.

## 12. Actual resource use

* 37 ORCA 6.1.1 native jobs were run in this run: 8 chemical species, the
  9 xTB-relaxed conformational models, the isolated acceptor analogue, the
  5 discarded rigid-rotation models, the 8 superseded force-field models,
  2 failed odd-electron fragment jobs and 3 further jobs that failed on
  input syntax and were replaced (32 of the 37 terminated normally).  Each used 8 CPU cores and 40960 MiB of
  memory; the largest observed resident set was about 64 GB per job and the
  longest run about 2 h 45 min of wall time.
* 40 xTB 6.7.1 native jobs were run: the 8 chemical-species optimisations,
  the 9 constrained conformational optimisations of the final series, the
  earlier constrained optimisations whose constraint syntax was wrong, and
  the 4 ethane probes that established the xTB dihedral convention.
* 8 xTB action jobs (8 geometries, 4 CPU cores each) produced the
  optimised chemical species.
* 90 managed analysis programs (RDKit embedding, graph audits, ORCA-output
  parsing, broadening, conformer statistics, convention audits, report
  assembly) were submitted, each with 1-4 CPU cores; the ORCA-output parser
  and the band/character/species-table chain were re-run each time the
  species set grew, and 17 of the programs failed and were replaced by
  corrected versions.
* Peak concurrent usage stayed inside the task budget of 48 CPU cores and
  204800 MiB; GPU use was zero throughout.

## 13. File index

* `outputs/species_meta.json` - candidate species, formulas, charges, atom-map vectors
* `outputs/structures_opt/` - xTB-optimised chemical species
* `outputs/torsions_all.json`, `outputs/torsions_all.csv` - verified torsions of every geometry
* `outputs/torsion_convention_audit.json`, `outputs/ensemble_consistency.json` - convention and mapping audits
* `outputs/xtb_probe_hcc180.log` - xTB convention probe
* `outputs/conformers_archive.tar.gz`, `outputs/ensemble_frames/` - the 200-frame ensemble and the frames used as optimisation starts
* `outputs/constraints_v5/`, `outputs/models_v5/`, `outputs/models_v5_manifest.json` - the xTB-relaxed conformational series
* `outputs/fragment_meta.json`, `outputs/fragment_structures/`, `outputs/fragment_electron_audit.json` - covalent halves of the adduct
* `outputs/orca_decks/`, `outputs/orca_decks_v5/`, `outputs/orca_outputs/` - every ORCA input and output of this run
* `outputs/orca_states.json`, `outputs/orca_states.csv` - parsed states, oscillator strengths, UPOP and NTO data
* `outputs/band_summary.json`, `outputs/band_table.csv` - common-broadening band comparison
* `outputs/state_character.json`, `outputs/state_character.csv` - spatial character of the relevant states
* `outputs/species_table.json`, `outputs/species_table.csv` - consolidated species table
* `outputs/bisulfite_bookkeeping.json` - adduct charge/connectivity audit
* `outputs/geom_diagnostics.json`, `outputs/model_geometry_checks.json` - geometric validation of the model series
* `outputs/execution_jobs/` - all native and managed job directories, inputs, outputs and error logs
* `report/results.json` - machine-readable submission record
