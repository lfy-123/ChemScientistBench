# Probe P: molecular origin of the bisulfite (green), H2O2 (orange) and viscosity (red) responses

## Direct answer

Each response follows from what happens to the donor-π-acceptor (D-π-A) charge-transfer pathway. The donor is the triphenylamine (TPA) plus chromene core (maps 1–33), the bridge is the E-C34=C35 vinyl linker, and the acceptor is the N-(4-Bpin-benzyl)quinolinium.

- **Intact P (+1)** has a planar, conjugated ground state (bond-length alternation, BLA, 0.024 Å). Its lowest state S1 is also its main visible band: 529 nm, f = 1.70. S1 is a long-range intramolecular charge-transfer (ICT) state. The hole lies on the TPA (47%) and core (35%), and the electron on the quinolinium (46%), core (35%) and linker (17%). The hole–electron centroid distance D is 5.1 Å.
- **Bisulfite** adds at C34 to give the sulfonate adduct (−1). This adduct is 13.3 kcal/mol below the C36 adduct (PBE0-D3BJ/def2-TZVP). C34 becomes sp³, the linker twists and the conjugation is cut. The adduct has no band in 400–750 nm. Its S1 is a local TPA/core excitation at 359 nm (f 0.53, D 1.2 Å). A blue-shifted, core-localised emitter is consistent with the **green** channel.
- **H2O2** oxidises the boronate to a phenol. The phenol cation itself absorbs like P (525 nm), because the benzyl group is perpendicular to the chromophore. The colour change therefore needs the following 1,6-elimination, which releases the quinoline dye:
  - The neutral dye absorbs at 430 nm (f 1.44). Its excitation is more local (D 2.5 Å) and its BLA is higher (0.070 Å).
  - The N-protonated dye absorbs at 523 nm, with ICT like P.
  - The estimated pKa is about 9.4, which suggests the protonated form at pH 7.4, but the estimate is uncertain.

  The **orange** channel is assigned to this released dye. The assignment is the least certain part of the account. If only the protonated form is present, its computed absorption is just 6 nm from P, which cannot separate it from the red channel.
- **Viscosity** leaves P chemically unchanged. In planar conformers (95% of the Boltzmann population) the bright ICT band is identical at 529 nm. Rotating the core–vinyl bond (conf0, 4.7%) halves f to 0.92 and moves S1 to 548 nm, so the band is sensitive to torsion. The Boltzmann envelope hardly changes (maximum 529.5 nm). Ground-state structure alone therefore cannot explain the stronger **red** emission. The likely mechanism is that viscous media hinder large-amplitude torsions in the excited state and so keep P in the bright planar ICT emitter. This is a kinetic inference that was not computed.
- **How far a common explanation applies:** the continuity and strength of the D→A charge transfer orders all three channels. Bisulfite breaks the pathway (D about 1 Å), H2O2 weakens or replaces the acceptor (D 2.5–5 Å), and viscosity preserves it (D 5 Å). The descriptor works fully for bisulfite and in part for H2O2, where it depends on protonation. For viscosity it explains the colour but not the intensity gain, which is a dynamic effect outside this static model.

## Species and state assumptions

| Species | Charge | Atoms | Role |
|---|---|---|---|
| P cation (Br⁻ omitted) | +1 | 111 | Intact probe; viscosity response |
| SO3_C34 adduct (sulfonate at C34; exocyclic C35=C36; 1,4-dihydroquinoline) | −1 | 115 | Bisulfite product (favoured) |
| SO3_C36 adduct | −1 | 115 | Alternative regioisomer |
| Phenol cation (Bpin → OH) | +1 | 92 | H2O2 intermediate |
| Quinoline dye, neutral / N-H⁺ | 0 / +1 | 77 / 78 | H2O2 final product |

All species are closed-shell singlets. Connectivity and atom maps were checked against the supplied structure, which matched (`outputs/execution_jobs/job_797d7329b600477ebb6bf04e31ff02b2/outputs/structures/species_summary.json`). The E linker is preserved (C11-C34-C35-C36 = 179.9°).

**Solvent:** implicit water (ALPB or CPCM) stands in for both PBS/50% DMSO and PBS–glycerol. Both media are highly polar, so the relative trends should hold. The DMSO fraction and glycerol content mainly shift absolute energies and, for glycerol, the viscosity, which a continuum model cannot represent.

**Counterion:** Br⁻ was dropped. At 50 µM in polar media the salt is mostly dissociated, so isolated ions were modelled.

The two analytes were treated as separate problems.

## Action sequence, software and parameters
1. **Build** (RDKit, core runtime, `code/build_species.py`, job_797d7329…): ETKDGv3 embedding with MMFF/UFF pre-optimisation and 4 conformers per species, keeping atom maps.
2. **Geometry optimisation** (xTB 6.7.1): GFN2-xTB, ALPB(water), `--opt normal`, 2 threads, run on every conformer. The lowest conformer of each species is in `research/geom/*.xyz`.
3. **Energetics** (ORCA 6.1.1): PBE0-D3BJ/def2-TZVP, CPCM(water), RIJCOSX single points. These gave the bisulfite regiochemistry and an isodesmic pKa (proton exchange with quinoline/quinolinium, experimental reference pKa 4.9).
4. **Excited states** (ORCA 6.1.1): TDA-CAM-B3LYP/def2-SVP, def2/J, RIJCOSX, CPCM(water), TightSCF, 30 roots (reaching about 200–217 nm) and maxdim 6. MOs and the overlap matrix were exported with `orca_2json`. Inputs are in `code/orca/td_*.inp`.
5. **State analysis** (`code/analyze_td.py`, job_9c589c41…):
   - Löwdin S^½ fragment hole/electron populations, built from the TDA |c|² ≥ 0.01 amplitudes with the diagonal approximation and renormalised.
   - Hole–electron centroid distance D and overlap index.
   - Dihedrals, BLA and Löwdin fragment charges.
   - Gaussian broadening in wavenumber at FWHM 0.20, 0.30 and 0.40 eV, with ε = 1.3062974×10⁸·f/σ. One envelope definition was used for all species.
6. **Conformers of P** (TDA as in step 4 but with 12 roots, jobs fdfd650d…, af15dc92… and 18636e5a…). The envelope was Boltzmann-weighted with xTB energies at 298.15 K and FWHM 0.30 eV (`code/conformer_envelope.py`, job_e0fde961…).

## Intermediate results

### Absorption (TDA-CAM-B3LYP/def2-SVP CPCM water, vertical)

| Species | S1 nm (eV), f | Envelope max in 400–750 nm (FWHM 0.30 eV) | S1 character | D (Å) | Main out-of-window bands |
|---|---|---|---|---|---|
| P | 529.4 (2.342), 1.698 | 529.5 nm, ε ≈ 1.53×10⁵ | TPA/core → quinolinium/linker ICT | 5.08 | 374.6 nm (f 0.35), 328 nm (f 0.72) |
| SO3_C34 adduct | 358.8 (3.456), 0.530 | none (ε(525 nm) = 0) | local core/TPA | 1.16 | S2 330.7 nm, f 0.011 (dihydroquinoline → core CT); S3 320.8 nm, f 0.64 |
| SO3_C36 adduct | 381.7 (3.248), 0.531 | none | local core/TPA | 0.70 | ~305 nm envelope |
| Phenol intermediate | 525.1, 1.697 | 525.0 nm | ICT as in P | 5.07 | weak phenol → quinolinium CT 307.7 nm (f 0.001, D 7.4 Å) |
| Dye, N-protonated | 523.3, 1.646 | 523.5 nm | ICT | 4.98 | — |
| Dye, neutral | 429.6 (2.886), 1.440 | 429.5 nm | core → quinoline, more local (overlap 0.82) | 2.50 | 323.4 nm (f 0.95) |

In every species with a visible band, S1 is the strongest state in 400–750 nm. No weak state lies below S1. The adducts have no state in the window. Full stick and envelope data are in `outputs/execution_jobs/job_9c589c41f4324673a9994eb72cf26e26/outputs/analysis_results.json` and `spectra.csv`.

### Structure and energetics

- **Regiochemistry:** the C36 adduct lies above the C34 adduct by ΔE = +13.3 kcal/mol (DFT) and +9.7 kcal/mol (xTB). In the C34 adduct, C11–C34 is 1.484 Å, C34–C35 is 1.486 Å and C34–S is 1.834 Å, and the linker is twisted (−32°/−55°).
- **P conf2:** the linker dihedrals are 177.4°, 179.9° and 3.7°, and BLA is 0.024 Å. The TPA propeller angles are about 35–38°. The N-benzyl group sits at −107°, out of conjugation.
- **P orbitals:** HOMO −6.30 eV (TPA 45%, core 37%); LUMO −2.16 eV (quinolinium 47%, core 34%, linker 17%).
- **Dye protonation:** the isodesmic ΔE is −6.08 kcal/mol, giving pKa(dyeH⁺) ≈ 9.4. The neutral dye has BLA 0.070 Å and a 22.7° twist; the protonated dye has BLA 0.022 Å.

### P conformers (viscosity, static)

| Conformer | ΔE_xTB (kcal/mol) | Weight | Key torsion | S1 nm | f |
|---|---|---|---|---|---|
| conf2 | 0.00 | 0.434 | planar | 529.4 | 1.698 |
| conf1 | 0.08 | 0.378 | planar, different TPA propeller | 528.8 | 1.694 |
| conf3 | 0.67 | 0.140 | core-linker −167.8°, vinyl-quinoline 19.6° | 528.8 | 1.731 |
| conf0 | 1.31 | 0.047 | C8-C11-C34-C35 = 14.9° (rotated core–vinyl) | 548.1 | 0.923 |

The Boltzmann envelope has its maximum at 529.5 nm (ε 1.49×10⁵ M⁻¹cm⁻¹), a half-maximum range of 497.5–565.5 nm and a mean S1 f of 1.66 (`outputs/execution_jobs/job_e0fde961f498427b806224ed0bc232c8/outputs/conformer_envelope.json`).

## Limitations and assumptions

- **Solvent:** a water continuum was used for all media. Specific solvation and the effect of DMSO or glycerol are not modelled, and viscosity is not represented.
- **Counterion:** Br⁻ was omitted.
- **Absorption only:** only vertical absorption was computed. Emission, Stokes shifts and quantum yields were not, so the mapping to green, orange and red channels is inferred from absorption and state character. TDA-CAM-B3LYP absolute energies typically carry errors of about 0.2–0.3 eV.
- **Sampling:** conformer sampling was limited (4 per species), and the DFT energies are electronic only.
- **Fragment populations:** the diagonal approximation makes them semi-quantitative.
- **pKa:** the estimate is uncertain by several units, and the protonation state of the H2O2 product controls the orange assignment.
- **H2O2 pathway:** the oxidation and elimination steps were assumed from known boronate chemistry, not computed.
- **Viscosity:** no torsional barriers, excited-state surfaces or rates were computed. The viscosity explanation is static plus a qualitative kinetic inference.

## Output paths

- **Structured results:** `report/results.json`
- **Geometries:** `research/geom/`
- **Inputs:** `code/orca/`
- **Scripts:** `code/*.py`
- **Native logs:** `outputs/execution_jobs/<job_id>/stdout.log`. The job IDs are listed in `reproducibility.artifact_index`.

## Resource use

There were 50 managed jobs, all successful:

- 1 RDKit build.
- 25 xTB optimisations, each under 1 min on 2 cores.
- 7 DFT single points, taking 1–25 min on 4–8 cores.
- 6 TDA jobs for the species, taking 20–85 min on 8 cores.
- 3 TDA jobs for the P conformers, taking 61–69 min on 15 cores.
- 6 `orca_2json` exports.
- 2 analysis jobs.

The summed wall time was about 10.1 h, and allocated core time was about 102 core-hours, within the 48-core and 200 GB budget. No GPU was used.
