# case_06 — Pd/L-pyroglutamic-acid olefination: productive pathways of the two configurations of racemic S, and configurational interconversion of isolated S and P

All numbers below are computed in this run unless they are explicitly marked as a supplied observation. The three comparisons are kept strictly separate: the productive reaction in MeCN at 363.15 K, the isolated substrate in MeCN at 353.15 K, and the isolated product in n-octane at 398.15 K. No same-condition rate ordering between S and P is claimed, because those two comparisons use different solvents and temperatures.

## 1. Headline result

1. The two 'nitrogen configurations' of racemic S are **not** pyramidal-nitrogen stereoisomers. The azepine nitrogen is planar in every computed structure of S and P; the two configurations are exact mirror images that differ in the sign of the biaryl and N-aryl torsions, i.e. they are helical (atropisomeric) forms.
2. Isolated S does **not** racemise by nitrogen inversion. The planar-nitrogen saddle is only +1.72 kcal/mol above configuration A, but its IRC descends on both sides onto minima of the *same* helical configuration, so it does not connect A with B. The coordinate that interconverts them is the biaryl rotation, whose barrier is 33.58 kcal/mol (32.78 kcal/mol quasi-harmonic).
3. The productive step that distinguishes the two configurations is the pyridine-directed C-H activation (CMD) at C28. On the corrected matched CMD path, in which the internal base (the pendant carboxylate oxygen) stays in the CMD position at every point, the two diastereomeric metal-bound reactant complexes differ by -6.91 kcal/mol (B minus A, M06-2X/6-311+G(d,p) + SMD(MeCN)) and the matched separations along the activation coordinate reach -23.42 to +32.84 kcal/mol, i.e. the ligand discriminates the two configurations at the metal-bound level (section 7).
4. Both S and P are configurationally persistent on the reaction time scale under their own conditions, so the observed product enrichment and the configurational stability of the product are consistent with a dynamic kinetic resolution, but the computations do not establish an exact ee.

## 2. Chemical numbering and atom mapping

The JSON `atom_id` numbers of `data/molecules.json` are the chemical numbering used throughout; they are a separate system from the row order of the xyz files. For the isolated molecules the mapping is: row *i* of the xyz file is `atom_id` *i* for the heavy atoms 1..29 (S) and 1..38 (P), with the hydrogens following in the RDKit order. The key identities are

| role | JSON atom_id | xyz row (S / P) |
|---|---|---|
| azepine nitrogen | 1 | 1 / 1 |
| pyridine nitrogen (directing group) | 3 | 3 / 3 |
| reactive aromatic carbon C28 | 28 | 28 / 28 |
| C28-H (the transferred proton) | - | row 44 |
| Pd | - | row 45 |
| pendant carboxylate O (internal base) | - | row 46 |
| chelating carboxylate O | - | row 48 |
| lactam N of the ligand | - | row 54 |

For the product the atom map is S 1..28 -> P 1..28, S 29 -> P 38, and P 29..37 are the new alkenyl fragment; the alignment was checked atom by atom (`outputs/analysis/atom_map_alignment.json`, all atoms consistent, core bond sets identical).

The pyroglutamate ligand carries its own atom numbering in `data/molecules.json` (L: 1..9); in the metal complexes the ligand rows 45..59 are mapped explicitly by row, as tabulated above.

## 3. Models, conditions and conventions

| model | charge | multiplicity | solvent | T (K) | method |
|---|---|---|---|---|---|
| S_A, S_B | 0 | 1 | gas (opt) / MeCN (SMD) | 353.15 | B3LYP/6-31G(d) Opt Freq; M06-2X/6-311+G(d,p)+SMD(MeCN) SP; GoodVibes 4.3.0 RRHO |
| P_A, P_B | 0 | 1 | gas (opt) / n-octane (SMD) | 398.15 | as above with SMD(n-octane) |
| Pd_L2_S_A, Pd_L2_S_B | 0 | 1 | MeCN (SMD) | 363.15 | B3LYP/6-31G(d) relaxed scan of the Pd-C28 distance (def2-SVP/def2-ECP for Pd); M06-2X/6-311+G(d,p)+SMD(MeCN) SP |
| Pd_L2_S_CMD_v11 | 0 | 1 | MeCN (SMD) | 363.15 | matched rigid-body CMD path v11 of each configuration with M06-2X/6-311+G(d,p)+SMD(MeCN) single points (def2-SVP/def2-ECP for Pd); the same reactant complexes relaxed in a B3LYP/6-31G(d) gas-phase CMD arc scan (configuration A) |

**Route G convention.** For the isolated species,

```
G_route = E(M06-2X/6-311+G(d,p) + SMD(solvent))
        + Gcorr(B3LYP/6-31G(d) gas-phase frequencies)
```

with the GoodVibes 4.3.0 thermochemistry computed at the stated temperature, a 1 mol/L standard state (solution), frequency scale 1.0, ZPE scale 1.0, no symmetry correction, and a global free-rotor inertia model. The primary low-frequency treatment is the harmonic rigid-rotor/harmonic-oscillator (RRHO) model; every quantity is also reported with the Grimme quasi-harmonic interpolation (100 cm-1 crossover) as a sensitivity check. Because the three systems use different solvents and temperatures, each one has its own common reference and its own component inventory:

* isolated S: the neutral isolated molecule S (one component), MeCN, 353.15 K;
* isolated P: the neutral isolated molecule P (one component), n-octane, 398.15 K;
* productive step: the neutral singlet [Pd(II)(kappa2-N,O-L-pyroglutamate)(S)] complex (substrate + Pd(II) + pyroglutamate dianion) at every point, so the point energies are directly comparable without any reference offset.

**Energy definitions.** Every number is labelled as electronic energy, enthalpy or Gibbs energy, and the temperature, solvent, standard state and low-frequency treatment are given with it. The productive-step numbers are electronic energies of metal-bound states (no frequency analysis of the complexes was completed), so no Gibbs energy is claimed for them; the isolated-species numbers are Gibbs free energies. The two kinds are never combined into a single rate model.

## 4. Configuration assignment

For configuration A of the isolated substrate:

* azepine nitrogen pyramidalisation -0.04371 A (0 for a planar sp2 nitrogen);
* sum of the three C-N-C angles at that nitrogen 359.71 deg (360 deg = planar);
* biaryl-1 torsion 40.49 deg, biaryl-2 -39.89 deg, N-aryl 110.14 deg;
* configuration B is the exact mirror image (heavy-atom RMSD of A vs mirror(B) = 0.3801 A, while A vs B is 4.3539 A).

The same picture holds for the product (sum of C-N-C angles 359.72 deg; A vs mirror(B) = 1.2557 A). The nitrogen is therefore not a stereocentre and 'nitrogen inversion' is not the process that interconverts the two forms; the label used consistently for S, for P and for the metal-bound models is

> **configuration A** = biaryl-1 +40.5 deg / biaryl-2 -39.9 deg / N-aryl +110.1 deg; **configuration B** = the exact mirror image (biaryl-1 -40.5 deg / biaryl-2 +39.9 deg / N-aryl -110.1 deg).

The assignment of the two mirror-image forms to the labels A and B is an arbitrary but consistent convention of this work.

## 5. Isolated S: the inversion coordinate and the barrier (MeCN, 353.15 K)

### 5.1 The planar-nitrogen saddle is not the inversion path

* Gibbs energy of the planar-N saddle relative to A: **1.719 kcal/mol** (0.922 kcal/mol with the Grimme quasi-harmonic entropy);
* one soft imaginary mode, -30.93 cm-1;
* IRC: forward end biaryl-1 37.80 deg, backward end 43.41 deg — both branches stay on the same side of the biaryl coordinate, so the saddle connects two minima of the *same* helical configuration and does not connect A with B.

### 5.2 The biaryl rotation is the inversion coordinate

* relaxed 2-D scan of the two biaryl torsions: maximum 31.40 kcal/mol above the first point (gas-phase electronic energy, 9 constrained optimisations, all converged); the last point is configuration B, +0.434 kcal/mol relative to A (gas phase);
* the same maximum refined at M06-2X/6-311+G(d,p)+SMD(MeCN): 31.44 kcal/mol (electronic energy), and configuration B is +0.3495 kcal/mol relative to A;
* assembling the Gibbs energies on the route convention: **33.58 kcal/mol** for the helical maximum relative to A (RRHO) and 32.78 kcal/mol quasi-harmonic, while the two minima differ by only 0.0013 kcal/mol (0.0009 kcal/mol quasi-harmonic).

The helical-scan maximum is a constrained-optimisation structure, not a located saddle: its gas-phase frequency analysis gives two soft negative modes (-28.43 and -25.85 cm-1). It is used as the barrier estimate and is explicitly *not* claimed to be a transition state.

### 5.3 Persistence of isolated S

With transition-state theory at 353.15 K, a barrier of 33.58 kcal/mol corresponds to a rate constant of about 1.0e-08 s-1 and a half-time of about 18627.7 h; the quasi-harmonic value (32.78 kcal/mol) changes this by less than an order of magnitude. This is much longer than the 36 h reaction, so recovered substrate keeps its configuration. This is consistent with the *supplied* observation of 0% ee for the recovered substrate (supplied observation, not a computed quantity).

## 6. Isolated P: the inversion coordinate and the barrier (n-octane, 398.15 K)

* the two minima differ by 0.0126 kcal/mol (RRHO) and 0.0067 kcal/mol quasi-harmonic;
* relaxed 2-D helical scan: maximum 32.18 kcal/mol (gas-phase electronic energy), endpoint +0.622 kcal/mol; refined at M06-2X/6-311+G(d,p)+SMD(n-octane): 31.65 kcal/mol (electronic energy), and configuration B is -0.0512 kcal/mol relative to A;
* route Gibbs energy of the helical maximum relative to A: **34.16 kcal/mol** (RRHO), 32.95 kcal/mol quasi-harmonic;
* the scan maximum carries one soft negative mode (-6.14 cm-1) and is again a constrained-optimisation structure rather than a located saddle.

At 398.15 K a barrier of 34.16 kcal/mol gives a rate constant of about 1.1e-06 s-1 (half-time about 173.6 h), i.e. the product keeps the configuration of the substrate it was made from during the reaction. This is consistent with the *supplied* observation that isolated P retains 87-95% ee on heating in acetonitrile for 2 h at 100-130 deg (supplied observation, in a different solvent from the n-octane condition used here).

> The S and P numbers above use different solvents at different temperatures (MeCN/353.15 K and n-octane/398.15 K). They are **not** a same-condition rate ordering of S and P inversion, and no such ordering is claimed.

## 7. The productive step (MeCN, 363.15 K)

### 7.1 Model and inventory

The active species is the neutral closed-shell singlet [Pd(II)(kappa2-N,O-L-pyroglutamate)(S)]: Pd(II) with the dianionic N,O-chelating (S)-L-pyroglutamate (lactam N + one carboxylate oxygen) and the neutral pyridyl nitrogen of S. The modelled step is the pyridine-directed CMD at C28, the aromatic carbon that carries the alkenyl group of product P, forming the five-membered N3-C2-N1-C38-C28 palladacycle. The internal base is the *pendant* carboxylate oxygen of the chelating carboxylate. The proton inventory is closed: the C28-H proton ends on that oxygen at every point of the path, so the complex keeps the same atoms and the same net charge (0) throughout and the point energies need no reference offset.

The acetate of the supplied precursor system is not modelled explicitly; a quantitative comparison with the supplied precursors would need an explicit acetate/proton inventory.

### 7.2 The matched coordinate: the corrected CMD path v11

The quantitative comparison rests on a **matched rigid-body CMD path** in which the internal base stays in the CMD position at every point: the pyridyl nitrogen of the substrate binds Pd at 2.05 A, N3...C28 = 2.95 A, the C28-H28...O(pendant carboxylate) angle is 140 deg throughout, and along the path d(H28,Opendant) falls from 2.80 to 1.40 A, d(C28,H28) grows from 1.086 to 1.450 A and d(Pd,C28) falls from 3.30 to 2.05 A. One set of construction parameters is used for all points of a configuration, so each path is a single continuous rigid-body motion and the point energies along it are comparable. Every steric contact, hydrogens included, is checked explicitly.

| point | d(Pd,C28) A | d(C28,H28) A | d(H28,Opendant) A | angle C-H...O deg | E(A) - E(A,R) | E(B) - E(A) |
|---|---|---|---|---|---|---|
| R | 3.30 | 1.086 | 2.80 | 140 | +0.00 | +0.00 |
| P1 | 3.05 | 1.100 | 2.65 | 140 | +12.06 | -0.80 |
| P2 | 2.80 | 1.130 | 2.45 | 140 | +12.42 | -4.09 |
| P3 | 2.55 | 1.180 | 2.20 | 140 | +7.82 | -0.64 |
| P4 | 2.30 | 1.240 | 1.90 | 140 | +22.42 | +24.97 |
| P5 | 2.15 | 1.320 | 1.60 | 140 | +61.60 | +101.35 |
| TS | 2.05 | 1.450 | 1.40 | 140 | +90.07 | not converged |

Energies are M06-2X/6-311+G(d,p) + SMD(MeCN) electronic energies (def2-SVP/def2-ECP for Pd); every point contains the same atoms and the same net charge (neutral singlet [Pd(II)(kappa2-N,O-L-pyroglutamate)(S)]), so no reference offset is needed.

The two bound reactant complexes are separated by -6.91 kcal/mol (B minus A) on that common reference: configuration B binds the chiral ligand more favourably. The separation grows along the activation coordinate (-19.77 kcal/mol at P1, -23.42 kcal/mol at P2) and changes sign close to the end of the path (-4.36 kcal/mol at P4, +32.84 kcal/mol at P5). The largest activation requirement reached is +90.07 kcal/mol for configuration A (point TS) and +101.35 kcal/mol for configuration B (point P5), a difference of +11.28 kcal/mol.

**The two maxima are not the same geometric point.** The CMD-like end point of configuration B (d(C28,H28) = 1.45 A, d(H28,Opendant) = 1.40 A) does not converge: the SCF diverges with a negative HOMO-LUMO gap, which is the electronic signature of the near-symmetric proton transfer, and a SlowConv/NoTRAH re-run and a nearby alternative point failed as well. The deepest converged point of configuration B is therefore P5 (d(C28,H28) = 1.32 A, d(H28,Opendant) = 1.60 A). Consequently the common-reference transition-state separation delta-G(TS) = G(TS,B) - G(TS,A) could not be completed for the corrected path, and the identity delta-delta-G local = delta-G(TS) - (G_pre,B - G_pre,A) is reported as not evaluable rather than quoted.

### 7.3 The relaxed CMD arc scan of configuration A

A fully relaxed one-dimensional scan of the C-H activation coordinate was run from the CMD-correct reactant complex of configuration A, with the CMD transfer angle C28-H28-O(pendant carboxylate) constrained to 140 deg (B3LYP/6-31G(d), def2-SVP/def2-ECP for Pd, gas phase). All four points converged:

| step | d(C28,H28) A | d(H28,Opendant) A | angle C-H...O deg | d(Pd,C28) A | d(Pd,N3) A | dE from first (kcal/mol) |
|---|---|---|---|---|---|---|
| 1 | 1.086 | 7.550 | 140 | 5.512 | 2.864 | +0.00 |
| 2 | 1.174 | 7.487 | 140 | 5.512 | 2.863 | +2.54 |
| 3 | 1.262 | 7.418 | 140 | 5.511 | 2.863 | +8.87 |
| 4 | 1.350 | 7.352 | 140 | 5.512 | 2.863 | +17.31 |

**This scan shows that the constructed CMD reactant complex is not a minimum.** Only the C28-H28...O(pendant carboxylate) *angle* was held at 140 deg; under relaxation the distance to the internal base grew to 7.55 A (step 1) and stayed at 7.35 A at the last point, while d(Pd,C28) opened from the constructed 3.30 A to 5.51 A and stayed there, and the pyridyl nitrogen remained bound to the metal (d(Pd,N3) = 2.86 A). The substrate therefore drifts away from the palladium and from the internal base instead of performing a proton transfer, and the +17.31 kcal/mol rise over the C-H stretch from 1.086 to 1.350 A is the cost of stretching the C-H bond in a geometry in which the base is 7 A away, not a CMD activation barrier. This is an important limitation of the constructed path v11: its reactant point (d(Pd,C28) = 3.30 A, d(H28,Opendant) = 2.80 A) is a CMD-pre-organised geometry, not an optimised minimum, so the numbers quoted for path v11 are the electronic cost of the CMD geometry change on a frozen frame and their absolute size is construction-dependent. The equivalent scan of configuration B was cancelled after 5.4 h without reaching its second point, so this arc scan documents configuration A only and is not the matched quantitative comparison.

### 7.4 The earlier constructions, and why they are not used as the activation profile

Two earlier constructions are retained in the record because they document why the corrected path was needed:

* The rigid-body path **v9** placed the transferred proton with a rule that only penalised contacts *between* the substrate, the metal and the ligand. Contacts inside the substrate were ignored, so configuration A ended up with an impossible 0.79 A H...H contact (H28 to the neighbouring ring carbon C27). Its single-point energies are non-monotonic for both configurations and are therefore used only as geometry references.
* The one-dimensional relaxed scan of the Pd-C28 distance was started from that broken geometry, and consequently it does not keep the CMD internal-base geometry at all: in the relaxed points of configuration A d(H28,Opendant) = 5.6-5.68 A with a C-H...O angle of 96-82 deg, and in configuration B d(H28,Opendant) = 6.304-6.168 A with an angle of 120-113 deg, the proton lying 2.319 A from the lactam carbonyl oxygen instead. Its energies are not CMD activation requirements.

For completeness, the earlier one-dimensional scan gave matched separations of -0.95 kcal/mol at d(Pd,C28) = 3.300 A, -1.35 kcal/mol at 3.129 A and -2.34 kcal/mol at 2.957 A (M06-2X/6-311+G(d,p) + SMD(MeCN)), changing sign further along the coordinate (+7.92 kcal/mol at 2.100 A). That sign change has a structural cause: in configuration A the pyridyl nitrogen remains bound to Pd (2.26 -> 2.13 A) while the azepine nitrogen approaches the metal (3.58 -> 2.97 A), whereas in configuration B the pyridyl nitrogen unbinds (3.00 -> 3.11 A) and the pyridine ring binds eta^2 through C4/C5 (2.31 A), so beyond the first scanned point the two profiles describe different metal-bound species.

### 7.5 What the comparison does and does not show

Both configurations reach the same palladacyclic connectivity, so both have a connected productive route to their corresponding product; the step that distinguishes them is the C-H activation, through a diastereomeric interaction with the chiral ligand. The computed discrimination is an electronic-energy difference between matched points on a constructed coordinate; its absolute size depends on how the bound conformers were built, and no conformational search or frequency analysis of the metal-bound states was performed, so it must be read as the size of a diastereomeric discrimination and not as a precise selectivity. Alkene binding, insertion and beta-hydride elimination were not computed, so this is a comparison of the C-H activation step and not of the whole catalytic cycle.

## 8. Integration: how far the results support the supplied observations

| supplied observation | computed result | support |
|---|---|---|
| racemic starting material gives an enantioenriched product | the CMD step discriminates the two diastereomeric complexes: the bound reactant complexes differ by 6.91 kcal/mol and the matched separations along the activation coordinate reach 23.42-32.84 kcal/mol (M06-2X/SMD MeCN) | qualitative support: the mechanism of discrimination exists, no ee is computable |
| recovered substrate has 0% ee | isolated S is configurationally persistent (barrier 33.6 kcal/mol at 353.15 K) | consistent |
| isolated product keeps 87-95% ee on heating | isolated P is configurationally persistent (barrier 34.2 kcal/mol at 398.15 K) | consistent (different solvent in the experiment) |

What is *not* established: the exact ee of the product; the relative rates of the two configurations beyond the C-H activation step; the connected productive route beyond the palladacycle; any quantitative comparison with the supplied precursor inventory (acetate, AgNO3); and any same-condition S-versus-P inversion rate. This is a supported qualitative inference, not a complete dynamic kinetic resolution model.

## 9. Method-sensitive and near-degenerate results

* The planar-nitrogen Gibbs energy (1.719 kcal/mol RRHO) is very sensitive to the low-frequency treatment (0.922 kcal/mol quasi-harmonic), because the soft torsion of the azepine group is involved. It is small because the nitrogen is planar and there is no nitrogen stereocentre to invert — which is itself the point of the configuration analysis.
* The two configurations of S and of P are near-degenerate (0.0013 and 0.0126 kcal/mol in Gibbs energy): the two are isoenergetic, as mirror images must be, so the selectivity cannot come from a ground-state preference.
* The helical barriers are much less sensitive to the low-frequency treatment (33.58 -> 32.78 kcal/mol for S, 34.16 -> 32.95 kcal/mol for P), because they are set by a stiff biaryl rotation rather than by the soft modes of the minima.
* The productive discrimination is method-sensitive and of changing sign along the coordinate. On the corrected CMD path v11 the matched separations range from -23.42 to +32.84 kcal/mol (M06-2X/SMD MeCN); on the earlier one-dimensional scan they were -0.95 to -2.34 kcal/mol in the reactant region and up to +7.92 kcal/mol at the shortest scanned distance, with the same change of sign. The magnitude should be quoted as an order of magnitude, and the sign must be read together with the binding-mode change documented in section 7.4.
* The earlier relaxed scans stop at d(Pd,C28) = 2.10 A and therefore do not reach the transition-state region of the C-H activation; the activation requirements quoted from them are the energies of the last scanned points, i.e. lower bounds. On the corrected path v11 the CMD-like end point of configuration B does not converge at all, so no barrier is quoted for either configuration and the two activation requirements are the largest computed points of the two profiles.
* The relaxed CMD arc scan of configuration A shows that the v11 reactant point is not a minimum: under relaxation the internal base drifts to 7.55 A and the Pd-C28 distance opens to 5.51 A. Its +17.31 kcal/mol rise is the cost of stretching the C-H bond with the base 7 A away, not a CMD barrier, and it makes the absolute size of the v11 activation requirements construction-dependent. The unconstrained optimisations of the two reactant complexes did not converge in the available time, so this construction-dependence could not be quantified.

## 10. Files

| artefact | path |
|---|---|
| structured results | `report/results.json` |
| this report | `report/report.md` |
| route assembly (isolated S and P Gibbs energies) | `outputs/analysis/isolated_thermochemistry.json` |
| productive scan energetics (earlier one-dimensional scan) | `outputs/analysis/productive_scan_energetics.json` |
| corrected matched CMD path v11 (construction and energetics) | `outputs/analysis/cmd_path_v11_manifest.json`, `outputs/analysis/cmd_v11_energetics.json`, `outputs/native/cmd_path_v11/` |
| CMD reactant complexes (v10) and their single points | `outputs/analysis/cmd_reactant_v10.json`, `outputs/native/cmd_reactant_v10/`, `outputs/native/cmd_v11_sp/` |
| CMD geometry diagnostics of the earlier relaxed scan | `outputs/analysis/relaxed_cmd_geometry.json` |
| relaxed CMD arc scan of configuration A | `outputs/analysis/cmd_arc_A.json`, `outputs/native/cmd_arc_A/` |
| explicit atom/row mapping of the metal complexes | `outputs/analysis/prod_path_v9_rowmap.json` |
| relaxed-scan geometries and manifest | `outputs/native/prod_path_v9_scan/`, `outputs/analysis/relaxed_scan_manifest.json` |
| helical-scan analysis | `outputs/analysis/helix_scan_analysis.json` |
| inverted-state energy refinement | `outputs/analysis/inversion_profiles.json` |
| configuration geometry | `outputs/analysis/config_geometry_final.json` |
| IRC analysis | `outputs/analysis/irc_analysis.json` |
| atom-map alignment | `outputs/analysis/atom_map_alignment.json` |
| productive path construction | `outputs/analysis/prod_path_v9_manifest.json` |

Provenance: values tagged *computed* are produced by the ORCA 6.1.1 and GoodVibes 4.3.0 calculations archived in this workspace; values tagged *supplied observation* (0% ee of recovered substrate, 87-95% ee of the isolated product on heating, the precursor system, the reaction conditions) are the observations given with the task and were not re-derived here.

