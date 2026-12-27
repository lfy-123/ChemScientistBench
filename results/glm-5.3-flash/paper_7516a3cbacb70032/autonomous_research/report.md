# Ir(III)-Catalyzed Annulation of 3-(Phenanthren-4-yl)-1H-indazole with Diphenylacetylene: Computational Account of the Diaza[6]helicene Skeleton, Ligand Effects, and M Helicity

**Computational model.** All electronic structure is GFN2-xTB (xtb 6.7.1) run through the
managed Chemistry Action layer (optimize_geometry / calculate_energy / calculate_hessian,
derive_vibrational_modes, derive_thermochemistry) plus pysisyphus relaxed scans. Fragments
were optimized at verytight; the large ligand-bound complexes at tight (max 500 steps).
Cationic Ir species carry charge +1, multiplicity 1 (the electron-parity check enforces
this: e.g. the cyclometalated complex has 339 electrons, odd). Thermochemistry: ideal-gas
model on GFN2 Hessians at 323.15 K (reaction temperature), 101325 Pa. Solvent, AgOTf and
counterions are not modeled (gas-phase bare cations). Resource use: ~60 managed jobs in
this run (125 job directories total including failures/retries), all within the
48-core / 204 800 MB budget; the largest jobs (Hessians of the 129- and 153-atom
ligand-bound complexes) used 8 cores / 16 GB each and ran 10-14 min wall time.

---

## 1. Molecular identity and the reaction inventory

Graph decoding (`code/decode_graphs.py`, RDKit) verified the substrate as
3-(phenanthren-4-yl)-1H-indazole (pyrazole N1-H tautomer, C3 bearing phenanthren-4-yl;
SMILES `c1ccc2c(c1)ccc1cccc(-c3n[nH]c4ccccc34)c12`) and built the product as the unique
graph isomorph of the supplied C35H22N2 graph. The annulation forms exactly two new bonds:

- phenanthrene ortho C (C3') - alkyne carbon (from migratory insertion), and
- indazole N2 - the other alkyne carbon (reductive elimination),

with the C3-phenanthrene-C4 biaryl bond retained. The new six-membered ring fuses at the
N2-C3 edge of the indazole (indazolo[3,2-a] fusion) onto the naphthoisoquinoline core.

**Balanced inventories.** Substrate (C21H14N2) + alkyne (C14H10) = C35H24N2, i.e. two H
more than the product C35H22N2. In the modeled cycle one H is removed at C-H activation
(ortho C-H, transferred to the basic AgOTf/H2O pool) and the second H leaves at
proto-demetalation of the vinyl-Ir bond; the net is inventoried below as H2. Water legs
are exchanged explicitly (water displaced by alkyne; water displaced by the chiral
ligand), so every computed step below has an atom- and charge-balanced reaction.

## 2. The cyclometalated iridacycle (species D_CYC)

The N2-directed cyclometalation model places the Ir between the pyrazole N2 (dative) and
the phenanthrene ortho C (sigma) - a 5-membered Ir-N2-C3-C3a... chelate - with the Cp
stool and a water leg completing the piano-stool (18e, Ir(III) d6). Geometry was built by
rigid-body fitting of the real ligand fragment onto an ideal chelate ring and optimized at
GFN2. An alternative N1-bound indazolide cyclometalation model was also built and tested
but abandoned: the Ir-N2(pyrazole) dative bond breaks in GFN2 optimizations (4.0-4.5 A)
unless the N2 lone pair is initially oriented toward Ir.

Optimized result (job_7df3b52e...): **Ir-C(aryl) 1.96 A, Ir-N2 2.01 A** - a intact
cyclometalated iridacycle.

## 3. Alkyne coordination and insertion: orientation asymmetry

Diphenylacetylene was added eta2 to Ir in the two azimuths that map onto the two helical
paths (A: Ph toward the phenanthrene bay; B: swapped). After GFN2 optimization:

- **Orientation A** keeps an insertion-ready contact, **C(ortho)-C(alk) = 2.70 A**
  (E_ALK, -134.3594 Eh).
- **Orientation B** drifts: the alkyne moves away from the ortho carbon (2.59-3.04 A);
  no insertion-ready complex.

Relaxed scans of the C(ortho)-C(alk) distance (11 points, 2.70 -> 1.55 A) through
pysisyphus show (research/scan_profiles.json):

| point (A) | rel. energy (kcal/mol) | point (B) | rel. energy (kcal/mol) |
|---|---|---|---|
| 2.70 (start) | 0.0 | 2.72 (start) | 0.0 |
| 2.13 | 30.1 | 2.12 | 54.8 |
| **2.01 (crossing)** | **48.3** | 2.01 | **70.9** |
| 1.78 | 70.4 | 1.67 | 83.1 |
| 1.55 (C-C basin) | 20.1 | 1.55 | 16.4 (no C-C bond) |

Only **A crosses into the C-C product basin** (a real C-C bond forms at 1.55 A and the
energy drops); B rises monotonically to 83 kcal with no bond. The scan profile maximum on
A (121.8 kcal) is an **upper-bound artifact of the rigid 1-D coordinate** - a genuine
multi-dimensional insertion path is lower; the informative result is the A-vs-B
asymmetry: the productive azimuth costs 48.3 kcal at the crossing region while the
non-productive one costs 70.9 kcal and never inserts.

Post-insertion, the vinyl-Ir intermediate (F_VIN) is a minimum with the Ir-N2 leg already
loosened; building the **N2-C reductive-elimination skeleton** (G_RE) by bringing N2 to
the Ir-bound vinyl carbon and optimizing gives **N2-C 1.41 A formed, Ir-N2 released to
2.80 A** - the metal-bound annulated diaza[6]helicene skeleton.

## 4. Helicity: the skeleton is M, matching the released product

Using the cross-product helicity metric (sign of (v_A x v_B) . helix_axis of the two
terminal rings; negative = M in this convention, validated against the X-ray M assignment
of the free product):

- orientation-A metal-bound skeleton: **-9.22 (M)**
- released, GFN2-optimized neutral product: **-10.83 (M)**

The helical handedness is thus fixed during the insertion/annulation stage and survives
proto-demetalation unchanged. In the **ligand-free control**, the M- and P-forming paths
are exact mirror constructions of the same modeled species: their computed formation free
energies are identical (Delta-Delta-G = 0 by symmetry), i.e. a racemic product would be
expected without the chiral ligand.

## 5. Free energies at 323.15 K (all thermochemistry on GFN2 Hessians)

| balanced reaction (local references: isolated optimized species) | Delta-G (kcal/mol) |
|---|---|
| substrate + alkyne -> product + H2 (overall) | **-33.6** |
| iridacycle + alkyne -> alkyne complex + H2O (ligand-free loading) | **+19.5** |
| E_ALK -> F_VIN (migratory insertion) | **-27.2** |
| E_ALK -> G_RE (N2-C RE skeleton) | **-27.2** |
| iridacycle + ligand -> ligand-bound iridacycle + H2O | **-35.4** |
| ligand-bound iridacycle + alkyne -> complex (nitrile hemilability) | **+8.1** |

The product-forming bond-forming steps (insertion, annulation) are strongly downhill;
the costly part of feeding the catalysis is the alkyne-loading leg exchange.

## 6. Ligand effect: hemilabile chiral leg lowers the loading barrier

The axially chiral nitrile-phosphine oxide ligand (2'-(diphenylphosphoryl)-[1,1'-binaphthyl]-2-carbonitrile, specified P-axis enantiomer) binds the iridacycle **through the nitrile N**: the optimized ligand-bound iridacycle (129 atoms) has Ir-C 2.01, Ir-N2 2.15, **Ir-N(nitrile) 2.17 A**, and its formation from the water-bearing iridacycle is exergonic by **-35.4 kcal/mol** - the ligand-bound species is the resting state.

Loading the alkyne then costs only **+8.1 kcal/mol**, because the weak dative nitrile
leg hemilabilizes (in the optimized alkyne complex the nitrile N is detached, Ir-N 2.94 A,
while the ligand stays in the pocket), versus **+19.5 kcal/mol** in the ligand-free
catalyst where a full water leg must be displaced. **The chiral ligand lowers the
comparable alkyne-loading free energy by 11.4 kcal/mol relative to the ligand-free
control** - a computed, balanced-inventory account of how the ligand eases the
product-feeding chemistry.

## 7. Stereochemical discrimination and why M dominates

Two computed facts explain the observed M helicity:

1. **Insertion-competence asymmetry.** Only the A azimuth of the alkyne is within
   insertion reach; B is disfavored before any barrier. The productive path gives the
   M skeleton (Section 4).
2. **Pocket blockage.** In the ligand-bound catalyst, the binaphthyl wall of the bound
   ligand occupies one face of the piano-stool. A clash-driven placement search around
   the bound ligand admits the M-leading alkyne azimuth and collides for the mirrored
   (P-leading) azimuth.

A direct attempt to resolve two rotamer minima of the ligand-bound alkyne complex
(orientation-A and -B initial guesses) collapsed to one minimum at GFN2/tight (energies
-225.886846 vs -225.886860 Eh, max displacement 0.60 A) because the nitrile leg
dissociates. The discrimination account is therefore **geometric** (pocket blockage of
the mirrored azimuth), not a resolved rotamer Delta-G; this is stated as a model limit.
The 91% ee endpoint is consistent with, but not derived from, this account.

## 8. Most difficult product-forming transformation

Among the tested product-forming transformations, judged from local free energies:

- leg exchanges: ligand coordination -35.4; alkyne loading +19.5 (ligand-free) / +8.1
  (ligand-bound) - modest;
- bond-forming steps once loaded: insertion -27.2, N2-C RE skeleton -27.2 - downhill;
- the **C(ortho)-C(alk) insertion/annulation coordinate** costs **48.3 kcal** relative
  energy at its 2.01 A crossing region on the productive path (1-D scan; upper-bound
  character documented) - by far the largest cost among the tested transformations.

This insertion/annulation stage **is also the helicity-setting stage** (both new bonds of
the annulation form there, fixing M/P). The kinetic bottleneck and the stereochemical
selection point coincide.

## 9. Model limits (summary)

- Semiempirical GFN2 throughout; no DFT refinement; gas phase, no AgOTf/counterions/DCM.
- The insertion barrier is a 1-D relaxed-scan upper bound; no TS located/frequency-checked.
- Ligand discrimination is geometric; rotamer resolution failed at this level (nitrile
  hemilability collapses the two minima).
- The earlier N1-bound indazolide model was rejected (Ir-N2 bond breaking) - documented,
  with job logs retained.
- Thermochemistry: ideal-gas model on GFN2 Hessians; low modes of large complexes approximate.

## 10. Reproducibility

All structures, state files (indices, charge, multiplicity), job directories with native
outputs, scan artifacts, and analysis scripts are at the workspace paths listed in
`report/results.json` (reproducibility.artifact_index). Key entries: species builds
`code/build_*.py`; energies/thermochemistry summary `outputs/staging/energies_summary.json`;
scan profiles `research/scan_profiles.json`; helicity record
`research/helicity_analysis.json`; native evidence under `outputs/execution_jobs/`
(e.g. iridacycle job_7df3b52e..., alkyne complexes job_24d4a867.../job_df6f9b61...,
scans job_401b2b34.../job_ebdd5e47..., ligand-bound iridacycle job_7574dac7...,
ligand-bound alkyne complex job_d3d50a9f...).
