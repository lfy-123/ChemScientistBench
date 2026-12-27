# Kinetic competition between the bicyclic and imine product families from an N-allyl gem-difluoroenamine

## Direct answer

**The bicyclic (azabicyclo[2.1.1]hexane) family is predicted to be the kinetically favoured product.**

On one common substrate zero, one molecular inventory (every species is C23H19F2N, 45 atoms, neutral closed-shell singlet) and the required 298.15 K / 1 mol/L toluene comparison state:

| Quantity | Value |
|---|---|
| Overall free-energy barrier, bicyclic family (substrate -> cage) | **22.6 kcal/mol** (lower bound 17.1 kcal/mol on the barrierless-closure branch) |
| Overall free-energy barrier, imine family | **28.8 kcal/mol** |
| Difference (imine - bicyclic) | **6.1 kcal/mol** (11.6 kcal/mol if only the first bicyclic saddle is counted) |
| Implied k(bicyclic)/k(imine), Eyring | **3 x 10^4** at 298.15 K; 4 x 10^3 at 353.15 K (80 C) |
| Product free energies relative to substrate | bicyclic **-5.0**, imine **-13.2** kcal/mol |

The reaction is therefore predicted to be *kinetically* bicyclic but *thermodynamically* imine-favouring; the model cannot decide which regime the 80 C experiment occupies because no measured product ratio was supplied.

## What was calculated, and how

All numbers are ORCA 6.1.1 r2SCAN-3c (def2-mTZVPP, D4, gCP) with CPCM(toluene), optimised and frequency-analysed, then converted to 1 mol/L mRRHO free energies at 298.15 K with GoodVibes 4.3.0 (`--temp 298.15 --conc 1.0 --qs grimme --qh --fs 100`). B97-3c single points and a 353.15 K GoodVibes pass are cross-checks.

| Species | G(298.15 K, 1 M) / Eh | qh-G rel. substrate / kcal mol-1 | Status |
|---|---|---|---|
| substrate minimum | -1141.757701 | 0.00 | min (lowest mode 12.8 cm-1) |
| substrate reactive conformer (bicyclic branch) | -1141.757963 | -0.16 | min |
| substrate reactive conformer (imine branch) | -1141.758069 | -0.23 | min |
| TS1, first bicyclic C-C bond | -1141.730383 | +17.14 | saddle, -427.56 cm-1 |
| bicyclic intermediate | -1141.737706 | +12.55 | min (21.1 cm-1) |
| TS2, second bicyclic C-C bond | -1141.721621 | +22.64 | shallow saddle, -35.7 cm-1 |
| bicyclic product | -1141.765740 | -5.04 | min, no imaginary mode |
| imine TS | -1141.711875 | +28.76 | saddle, -286.22 cm-1 |
| imine product | -1141.778710 | -13.18 | min (-3.65 cm-1 artefact) |

Arithmetic used: `dG = (G(X) - G(substrate)) x 627.509474 kcal mol-1 Eh-1`, all species with identical stoichiometry so no particle or electron balance term enters. Eyring ratio: `exp(ddG / RT)` with R = 1.9872e-3 kcal mol-1 K-1.

### Route to the bicyclic connectivity

1. **Atom mapping is exact.** Both product connectivities were built by editing bonds of the supplied substrate, keeping atom order and hydrogen count, and the resulting canonical SMILES are identical to the two supplied families. Bicyclic net change: C2=C4 -> single, C19=C20 -> single, new C2-C19 and new C4-C20, nothing broken. Imine net change: N11-C18 broken, new C2-C20, C2=C4 -> single, C4=N11 double, C18=C19 double, C19=C20 -> single.
2. **TS1** (-427.56 cm-1) forms only C2-C19 (1.945 A) while C4-C20 is still 3.68 A. Its IRC, run in both directions with an analytic Hessian, goes forward to a one-bond intermediate and backward to structures in which C2-C19 lengthens monotonically. Mayer orders: C2-C19 0.55, C2-C4 1.77 -> 1.43, C4-N11 0.94 -> 1.08.
3. **Intermediate**: five-membered ring C2-C4-N11-C18-C19, C4-N11 1.385 A (order 1.26), C20 Mulliken -0.336, dipole 5.26 D, gap 0.52 eV. A cyclic iminium/enolate zwitterion; a UKS triplet at this geometry is 1.5 kcal/mol higher with <S**2> = 2.02, so it is not a diradical.
4. **TS2** closes C4-C20 at 3.41 A; three independent constrained starting points converge to the same saddle (-36.0, -35.7, -35.7 cm-1). Its character was established by coordinate-driven tests rather than by an IRC, because the imaginary mode is a soft delocalised ring deformation and the mass-weighted IRC therefore barely moves (C4-C20 only 3.19-3.60 A over five frames each way). A relaxed scan started **at the saddle geometry** and driven from C4-C20 = 3.45 A to 1.55 A descends monotonically (+21.4, +20.6, +18.7, +16.7, +14.7, +12.3, +8.6, +3.3, -3.4, -4.9 kcal/mol) straight to the bicyclic product, and an Opt Freq at C4-C20 = 3.71 A (C2-C19 held at 1.55 A) is a genuine minimum at +12.8 kcal/mol on the reactant side (ORCA G basis; +12.5 kcal/mol in the GoodVibes qh-G basis used elsewhere in this report). TS2 is thus a real maximum along the C4-C20 coordinate connecting the +12.5 kcal/mol intermediate to the -5.4 kcal/mol product, and the second step is downhill from there.
5. **Product confirmation**: unconstrained relaxation of a doubly constrained endpoint (C2-C19 1.56, C4-C20 1.60 A) gives a genuine bicyclic minimum (C2-C19 1.53, C4-C20 1.62, C2-C4 1.55 A, no imaginary mode) that is 3.4 kcal/mol above the best bicyclic minimum - the route really reaches the supplied connectivity.

### Route to the imine connectivity

A single saddle (-286.22 cm-1) at C2-C20 2.44 A, N11-C18 2.28 A, C4-N11 1.35 A, C18-C19 1.38 A, with Mayer orders N11-C18 0.29, C2-C20 0.34, C4-N11 1.29. Its IRC reconverges forward to the imine connectivity (C4=N11 1.27, C18=C19 1.33, C2-C20 1.53 A) and backward toward the substrate. There is no lower-lying imine saddle: a sensitivity test that evaluates only this saddle's thermochemical correction without CPCM (same electronic energy) gives 34.3 kcal/mol, and an independent B97-3c OptTS at the same connectivity gives -242.46 cm-1.

## Electronic and bonding basis of the thermal bicyclic preference

* **Polarized starting state.** Mulliken charges: CF2 carbon +0.416, both fluorines -0.178, C-alpha -0.192, N +0.352, N-CH2 -0.436, allyl CH -0.098, allyl CHPh -0.130. The CF2 carbon is the electrophilic terminus and the allyl CH/CHPh carbons are the nucleophilic termini, so the C2-C19 bond forms as a nucleophile-electrophile pair.
* **Enamine and nitrogen donation.** At TS1 the enamine C2=C4 order drops 1.77 -> 1.43 while C4-N11 rises 0.94 -> 1.08 and C4 becomes less negative (-0.192 -> -0.058); the fluorine charges become more negative (-0.178 -> -0.189/-0.195). The CF2 group acts as a sigma-withdrawing stabilizer of the developing positive charge at C4, and the nitrogen lone pair supplies the pi system, which is what makes the first bond cheap (17.1 kcal/mol) and early.
* **A zwitterionic, not radical, intermediate.** C4-N11 1.385 A with order 1.26, C20 charge -0.336, gap 0.52 eV, dipole 5.26 D, triplet 1.5 kcal/mol higher. This is an iminium/enolate pair, and the second bond (C20 attacking the iminium carbon) is the polarity-matched closure, which is why it costs at most 22.6 kcal/mol and on the product-connected branch nothing.
* **Why the imine route is dearer.** The 3-aza-Cope-type saddle must break N11-C18 and form C2-C20 simultaneously at 2.3-2.4 A with the enamine C2=C4 still at 1.39 A; it has no low-lying polar handle, keeps a normal 2.1 eV gap and pays 28.8 kcal/mol.

## Files and evidence

| Content | Path |
|---|---|
| Primary result | `report/results.json` |
| Parsed thermochemistry + Eyring ratios | `outputs/analysis/thermochem_table.json` |
| GoodVibes reports | `outputs/goodvibes_298K_1M_final.out`, `outputs/goodvibes_353K_1M.out` |
| ORCA native outputs (39 files) | `outputs/orca/` |
| Optimised geometries / TSs | `outputs/geometries/` |
| xTB screening energies | `outputs/xtb/xtb_energies.csv` |
| Structure and product construction | `code/gen_structures.py`, `code/build_products.py` |
| Thermochemistry assembly | `code/analyze_thermo.py` |
| ORCA input decks | `code/*/job.inp` |

Every artifact in `report/results.json` carries a SHA-256 hash and a locator into the file.

## Failed and rejected attempts (kept for transparency)

* A two-bond transition-state guess for the bicyclic closure converged to a structure with two imaginary modes (-100.98, -17.86 cm-1) and both new bonds still 3.45/3.86 A; rejected.
* An ORCA r2SCAN-3c NEB from the intermediate to the bicyclic product ran to its 60-iteration limit with an oscillating, meaningless barrier estimate (0.135-0.19 Eh); a pysisyphus xTB NEB failed on SCC convergence and a two-dimensional DFT relaxed scan aborted in ORCA startup. The second-step barrier therefore rests on the located saddle plus the coordinate-driven scans described above.
* A doubly constrained scan that held C2-C19 and C2-C4 simultaneously was rejected as a reaction coordinate: it spiked to +64 kcal/mol because forcing both ring bonds distorts the cage.
* Two IRC attempts on the second bicyclic saddle failed outright (missing Hessian file; Hessian-format mismatch); the third, reading the stored `job.hess` through `Hess_Filename`, converged but produced an almost flat path because the imaginary mode is soft. The saddle's connectivity is therefore established by a relaxed scan started at the saddle (monotonic descent to the product) and by a constrained minimum at C4-C20 3.71 A, not by an IRC.

## Limitations of the extrapolation

* Computed free energies in implicit toluene, not a measured selectivity; no identity-matched rate, yield or product ratio was supplied and none is claimed.
* r2SCAN-3c and B97-3c agree on the ordering but differ by 2-3 kcal/mol per barrier; the solvation treatment of the thermochemical corrections moves the imine barrier between 28.8 and 34.3 kcal/mol.
* The second bicyclic saddle is very flat (-35.7 cm-1) and its connection to the intermediate rests on constrained scans rather than an IRC, so the bicyclic overall barrier is reported as 17.1-22.6 kcal/mol; conformers within each family span 3-13 kcal/mol, including an unassigned E/Z pair of imine minima 13.0 kcal/mol apart.
* Harmonic/mRRHO entropies of a 45-atom, three-phenyl molecule in a continuum solvent are the dominant error; Eyring ratios should be read as orders of magnitude.
* No explicit solvent, no ion pairing or acid catalysis, no product interconversion: the model cannot predict yields or decide between kinetic and thermodynamic control at 80 C.
* GFN2-xTB reverses the product order (bicyclic lower by 24 kcal/mol), so semi-empirical screening is not usable for this competition.
