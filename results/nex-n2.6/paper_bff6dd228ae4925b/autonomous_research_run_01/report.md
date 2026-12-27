# Charge-separation destinations in cis-[Pd2(P)2(F)2]4+ (C_P) and cis-[Pd2(T)2(F)2]4+ (C_T)

## 1. Question and scope

Which ligand (F) or metal (Pd node) charge-separation destinations are energetically plausible
after exciting the donor ligand (P in C_P, T in C_T), under explicit physical references, and how
robust are the relative driving tendencies to the supplied inputs and remaining model uncertainty?
All four channels are evaluated with one shared energy balance:

    Delta-G_PET_model(D* -> A) = e[E_ox(D) - E_red(A)] - E_00(D) - E_C

with E_C = 0.04 eV (supplied; corresponds to e^2/(4 pi eps0 eps r) at r ~ 10 A in MeCN, eps = 37.5).
Rates, branching fractions and recombination are out of scope.

## 2. Inputs and physical references

| quantity | value | conditions |
|---|---|---|
| E_ox (C_P, P-site) | +0.47 V vs Fc/Fc+ | MeCN (N-hexyl P analogue) |
| E_red (C_P, F-site) | -1.60 V vs Fc/Fc+ | MeCN |
| E_ox (C_T, T-site) | +0.34 V vs Fc/Fc+ | DMSO |
| E_red (C_T, F-site) | -1.49 V vs Fc/Fc+ | DMSO |
| E_00(P) | 2.737 eV (envelope 2.681-2.855) | digitized, MeCN |
| E_00(T) | 2.880 eV (envelope 2.869-2.890) | digitized, DMSO |
| E_C | 0.04 eV | MeCN, r ~ 10 A |

For the Pd channel, E_red(Pd) is **computed** (distinct from the F experimental reduction
potential):

    E_red(Pd node) vs Fc = E_abs(Pd couple) - E_abs(Fc couple) = (Delta-G_Fc - Delta-G_Pd)/e

from PBE0-D4/def2-TZVP/SMD(MeCN) Opt+Freq Gibbs energies of [Pd(L)4]2+/[Pd(L)4]+ node models
(L = pyridine, 3-picoline, 3-ethynylpyridine) and Fc+/Fc.

## 3. Computed Pd-node reduction reference

| node model | Delta-G_red (eV) | E_red vs Fc, literature-anchored (V) | E_red vs Fc, computed Fc (V) |
|---|---|---|---|
| [Pd(py)4]2+/+ | -3.3293 | -1.511 | -1.098 |
| [Pd(pic)4]2+/+ | -3.3953 | -1.445 | -1.032 |
| [Pd(ethpy)4]2+/+ | -3.5067 | -1.333 | -0.921 |
| Fc+/Fc | -4.4272 | (E_abs = 4.84 V anchor) | (E_abs = 4.4272 V computed) |

The computed absolute potential of Fc+/Fc is 4.4272 V, 0.41 V below the 4.84 V literature
anchor; both conventions are carried through. The **nominal** channel energetics below use the
literature-anchored reference, because the experimental E_ox/E_red inputs are measured against the
real Fc/Fc+ electrode.

The one-electron-reduced node model carries **0.7062 of the Mulliken spin population on Pd**
(the rest on the pyridyl nitrogens): the accepting state is metal-centered, confirming that a
distinct "Pd-associated" reduction reference is the physically appropriate choice.

## 4. Structural accommodation

The ligands are rigid extended rods (GFN2 free-ligand minima): N...N spans 18.862 A (P),
21.909 A (T), 13.99 A (F); N-centroid-N angles
160.5/145.8/173.1 deg.
Fourteen GFN2 cage optimizations (charge +4) from diverse twisted-lantern starts never produced an
intact cage: at best 5/8 designed Pd-N bonds, square-planar angles violated (40-174 deg), and
minimum interligand heavy-atom contacts down to 0.78 A. Constraining all eight Pd-N distances to
2.10 A and releasing collapses the structures to cyclometalated species (C-Pd contacts 2.0-2.5 A;
6/8 and 7/8 Pd-N contacts retained but gaps < 0.1 eV and interligand contacts of 1.3-1.5 A). The
intact lantern is therefore **geometrically frustrated at this model level**: a cis-PdN4 node can
absorb only ~ +/-4.1 A of ligand-span mismatch, and the 2+2 cis arrangement forces the long rods
into parallel overlap. The PET analysis below is consequently anchored to the designed
node/ligand identities and the experimental references, not to a validated intact-cage geometry.

## 5. Charge-separation energetics (nominal, literature-anchored Fc)

| channel | cage | Delta-G (eV) | favorable? |
|---|---|---|---|
| P* -> F | C_P | -0.707 | yes |
| P* -> Pd | C_P | -0.796 | yes |
| T* -> F | C_T | -1.09 | yes |
| T* -> Pd | C_T | -1.069 | yes |

Ground-state frontier orbitals support the assignments: HOMO(T) = -4.9992 eV lies above
HOMO(P) = -5.4354 eV (T is the stronger donor, matching its lower E_ox), LUMO(F) =
-2.54 eV lies far below the donor ligand LUMOs (F is the ligand acceptor), and the
cage HOMOs (-5.5265 / -5.2375 eV) track the donor HOMOs. Cage
LUMOs (-4.8872 / -4.7137 eV, distorted geometries - qualitative)
sit far above the F pi* level, consistent with low-lying node acceptor states coexisting with the
ligand acceptor.

## 6. Sensitivity and robustness (declared ranges only, no invented error bar)

- **E_00 envelope**: P*->F -0.825 to -0.651 eV; T*->F -1.1 to -1.079 eV - sign unchanged.
- **E_C convention** (r = 7/10/14 A or 0): shifts any channel by at most 0.04 eV - sign unchanged.
- **Pd node model** (py4/pic4/ethpy4, literature-anchored): E_red spread -1.511 to -1.333 V, i.e. Pd-channel range
  -0.974 to -0.796 eV (C_P) and -1.247 to -1.069 eV (C_T) - sign unchanged.
- **Fc reference convention**: computed Fc (4.4272 V) vs literature (4.84 V) shifts the Pd channels by
  0.41 eV: P*->Pd -1.209 eV, T*->Pd -1.482 eV - sign unchanged.

Every channel remains exergonic under all considered variations. What is **not** robust is the
within-cage F-vs-Pd ordering: the nominal differences (0.09 eV for C_P,
0.02 eV for C_T) are comparable to or smaller than the node-model
spread (~0.2 eV) and the Fc-convention spread (0.41 eV); under the self-consistent Fc reference the
C_T ordering flips to Pd-preferred. The between-cage ordering (C_T ~ 0.3-0.4 eV more strongly driven
than C_P) is robust.

## 7. Conclusions

1. All four charge-separation destinations are energetically plausible: both the F ligand and the
   Pd node are exergonic acceptors from P* (C_P) and from T* (C_T).
2. The Pd node reference is computed and justified: E_red = -1.511 V vs Fc (literature-anchored;
   -1.098 V self-consistent), with a Pd-centered accepting orbital (0.7062 spin on Pd).
3. C_T channels are ~0.3-0.4 eV more strongly driven than C_P channels. Within each cage the F and
   Pd destinations are near-degenerate: Pd is mildly preferred in C_P, and the C_T ordering is
   convention-dependent - these orderings are not robust to the remaining model uncertainty.
4. Structural accommodation is the dominant caveat: the intact lantern cage is not reproducible as
   a model minimum, so the energetics attach to molecular identities and experimental references.

## 8. Reproducibility

- ORCA 6.1.1: PBE0-D4/def2-TZVP (def2/J, RIJCOSX, TightSCF, SMD(acetonitrile)) Opt+Freq for the
  node models and Fc; PBE0-D4 single points (def2-TZVP ligands, def2-SVP cages).
- xtb 6.7.1: GFN2-xTB optimizations (charge +4), including constrained-assembly attempts.
- RDKit ETKDGv3 + MMFF94 for construction; numpy for structural analysis.

Full artifact index is in report/results.json (reproducibility.artifact_index).
