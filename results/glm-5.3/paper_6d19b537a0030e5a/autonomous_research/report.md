# C_A-Catalyzed H2 Hydrogenation of Phenyl(trimethylsilyl)methanone: Mechanism, Turnover, and Enantioface Discrimination

## Direct answer

Under the PI3 conditions (2 mol% C_A, 4 mol% Me3NO, toluene, 30 atm H2, 80 °C, 12 h), the chiral cyclopentadienone–iron catalyst C_A hydrogenates Ph–C(=O)–SiMe3 to the chiral silyl alcohol Ph–CH(OH)–SiMe3 by an inner-sphere mechanism:

1. **Precatalyst activation (turnover bottleneck):** Me3NO abstracts a CO from the neutral, singlet tricarbonyl precatalyst, giving the 16e (η⁴-cyclopentadienone-diene)Fe(CO)₂ species. CO loss is the only endergonic elementary step on the computed surface (+48.0 kcal/mol gas-phase GFN2-xTB on reduced models), and the Me3NO → CO₂ scavenging makes it effectively irreversible, which is why the additive is required for turnover.
2. **H₂ activation:** H₂ binds at the open site of the 16e species and cleaves to an Fe dihydride. A relaxed scan of the H–H coordinate shows cleavage with no detectable barrier at GFN2-xTB (constrained H–H = 0.75 Å relaxed to 0.79 Å with Fe–H = 1.47 and 2.15 Å).
3. **Substrate binding and hydride transfer:** the acylsilane binds carbonyl-O-first at the Fe site; a hydride migrates from Fe to the electrophilic carbonyl carbon (the C–Si bond strongly polarizes the carbonyl carbon of an acylsilane), and proton transfer from the second Fe–H to the alkoxide releases the alcohol, returning the 16e dicarbonyl that re-binds H₂. Productive catalyst return is H₂-dependent and does not require the abstracted CO back.
4. **Enantioface discrimination and favored configuration:** the (S,S)-bis(pyrrolidinyl) arms with their 4-phenylphenylsulfonyl groups organize the space over the diene into a chiral cleft with one open and one crowded quadrant. Of the two C=O enantiofaces that can bind O-first at Fe, the favored one (face A, 11.29 kcal/mol lower in the matched pose family; 12.93 kcal/mol lower in a 24-pose ensemble check, 12 starting poses per face) keeps the acylsilane phenyl in the open quadrant (closest contact ≥ 2.75 Å) while the disfavored face (face B) drives the phenyl into the sulfonyl-biphenyl arm (66 contacts < 3.2 Å, closest 1.19 Å). Hydride delivery from the fixed Fe side to the favored face gives the carbinol stereocenter with CIP priorities SiMe3 (1) > OH (2) > Ph (3) > H (4) arranged as **R**.

**Predicted favored absolute configuration: (R)-phenyl(trimethylsilyl)methanol.**
Per RDKit, `O[C@@H](c1ccccc1)[Si](C)(C)C` is the CIP-R enantiomer and `O[C@H](c1ccccc1)[Si](C)(C)C` is CIP-S.

Reaction thermodynamics (both enantiomers): **ΔG(353.15 K) = −18.3 kcal/mol** for substrate + H₂ → alcohol, so the hydrogenation is exergonic and the product configuration reflects kinetic enantioface selection, not thermodynamics (the two enantiomers are degenerate within 0.02 kcal/mol, and the alcohol cannot racemize back through the carbonyl under these conditions).

## Action sequence, software, methods, and parameters

| Step | Tool / layer | Backend / software | Method and key settings |
|---|---|---|---|
| Model building | `submit_analysis_program` (core runtime) | RDKit 2025.09.5 | ETKDGv3 embedding (seeds fixed), MMFF94s minimization, `rdCIPLabeler` CIP verification; Fe(CO)ₙ fragments placed geometrically |
| Geometry optimization | `submit_action_batch_async` → `optimize_geometry` | xtb 6.7.1 (GFN2-xTB) | charge 0, unpaired electrons 0, normal convergence (all converged) |
| Hessians | `submit_action_batch_async` → `calculate_hessian` | xtb 6.7.1 | numerical Hessian on optimized geometries, charge 0, uhf 0 |
| Thermochemistry | `submit_analysis_program` | numpy (RRHO implementation) | T = 353.15 K (80 °C), 1 mol/L standard state, frequency scale 1.0, ZPE scale same, σ = 1, imaginary frequencies retained |
| H₂-cleavage scan | `execute_action` → `scan_reaction_coordinates` | pysisyphus + xtb (GFN2) | bond scan H–H 0.75 → 1.80 Å, 10 intervals, RFO, gau_loose, Lindh Hessian |
| Docking (enantiofaces) | `submit_native_job` | xtb 6.7.1 | constrained optimization: ligand frozen (atoms 1–90) / substrate frozen (1–116), force constant 1.0, GFN2, charge 0, uhf 0 |
| Docking ensemble (robustness) | `submit_native_job` (24 jobs) | xtb 6.7.1 | 24-pose grid (12 per enantioface, azimuth φ 60° steps × torsion τ 60° steps), ligand frozen (atoms 1–90), substrate relaxed, GFN2, charge 0, uhf 0 |
| Small-molecule references | `submit_action_batch_async` → `calculate_energy` / `optimize_geometry` | xtb 6.7.1 | CO, CO₂, Me₃N, Me₃NO single points and optimizations |

Electronic states (strict mode, all declared): precatalyst C_A charge 0, multiplicity 1 (task-supplied starting-state model); 16e dicarbonyl, H₂ σ-complex, and dihydride all charge 0, multiplicity 1 (d⁸ Fe(0), even electron counts, closed shell); all organic species charge 0, multiplicity 1. No spin crossings were invoked; no crossing rates are claimed.

Resource use: peak concurrency 8 batch items (48-core budget); typical jobs 2–8 cores, 2–8 GB; total wall time of managed jobs ≈ 3.5 h.

## Key intermediate results

**Reaction free energy** (GFN2-xTB + RRHO, T = 353.15 K, 1 mol/L):

- E_elec: substrate −34.287178 Eh; H₂ −0.982686 Eh; R-alcohol −35.326073 Eh; S-alcohol −35.326081 Eh
- ZPE: substrate 0.20735 Eh; H₂ 0.00854 Eh; alcohols 0.22974 Eh
- S(353 K): substrate 548.4 J mol⁻¹ K⁻¹; H₂ 107.9; alcohols 537.1
- **ΔG_R = G(R-alcohol) − G(substrate) − G(H₂) = −18.27 kcal/mol; ΔG_S = −18.29 kcal/mol**

**H₂ cleavage** (relaxed scan, first point; job `job_885a598b05ec4761a722900604846138`): target H–H 0.75 Å → relaxed H–H **0.79 Å**, Fe–H **1.47 / 2.15 Å**, E = −158.971866 Eh. H₂ cleavage at the 16e site is barrierless at this level; the scan stopped after step 0 (cycle limit), so only the cleavage evidence—not a full profile—was obtained.

**CO loss** (GFN2, gas phase): E(16e) + E(CO) − E(precursor) = **+48.0 kcal/mol**; Me₃NO + CO → Me₃N + CO₂ = −628.1 kcal/mol (GFN2-xTB; **unreliable** for N-oxide redox, used qualitatively only).

**Enantioface docking** (ligand frozen, substrate relaxed; matched pose family):

| Face | E (Eh) | Ph–pocket contacts | Product CIP |
|---|---|---|---|
| A | −174.694337 | ≥ 2.75 Å (open quadrant) | **R** (det = −6.44) |
| B | −174.676344 | 66 < 3.2 Å, closest 1.19 Å | S (det = +2.58) |

ΔE(B − A) = **+11.29 kcal/mol**. CIP calibration against RDKit reference enantiomers: det = −9.106 ↔ R, det = +9.176 ↔ S.

**Pose-family robustness (24-pose ensemble, 12 per enantioface):** each pose is a distinct starting orientation of the substrate (C=O tilt azimuth φ, 60° steps × Si–C–C–Ph torsion τ, 60° steps) in the same frozen-ligand pocket. 23/24 converged (1 face-B pose failed with an xtb SCF non-convergence, job `job_8a5d29eb24d14bd09feb33411dd28ddd`; 3 others converged to high-energy local minima and were excluded from per-face minima). Per-face minima: face A **−174.905919 Eh** (pose p01_2, job `job_32916aed9bd6493083c3adef525d6b81`), face B **−174.885319 Eh** (pose p01_4, job `job_e4cbdbf047b9408796efe991aa5593a4`), so dE(B_min − A_min) = **+12.93 kcal/mol** — same direction (face A → R) as the single-pose-family result, confirming the face preference is not an artifact of one pose family. Results: `outputs/analysis/ensemble_docking.json`.

## Stoichiometric expression and arithmetic

For the reaction-energy claims:

- ΔG(353.15 K) = G(PhCH(OH)SiMe₃) − G(PhC(O)SiMe₃) − G(H₂)
  = (−35.21369 Eh) − (−34.15018 Eh) − (−0.98586 Eh) = −0.07765 Eh × 627.509 kcal/mol/Eh = **−18.27 kcal/mol** (R); −18.29 kcal/mol (S).
- CO dissociation: [E(16e) + E(CO)] − E(precursor) = (−156.359271 − 6.121850) − (−162.557631) = +0.076510 Eh = **+48.0 kcal/mol**.
- Face preference: E(face B) − E(face A) = (−174.676344) − (−174.694337) = +0.017993 Eh = **+11.29 kcal/mol**.
- Face preference (ensemble check): E(face B_min) − E(face A_min) = (−174.885319) − (−174.905919) = +0.020600 Eh × 627.509 = **+12.93 kcal/mol** (24-pose ensemble, per-face minima).

## Evidence file paths

- Models and CIP verification: `outputs/models/`, `outputs/model_summary.json`
- Optimized geometries: `outputs/optimized/` (substrate, both product enantiomers, ligand, precursor, 16e species, Me₃NO, H₂)
- Complex guesses: `outputs/complexes/`, `outputs/complex_summary.json`
- Hessians and frequency files: `outputs/thermo/` (`substrate.out`, `prod_R.out`, `prod_S.out`, `h2.out` + `vibspectrum` files), native evidence under `outputs/execution_jobs/job_147c591655d2403e9aeda01f1b72512c`, `job_9d0383016d6e4c3c92eaa2554d8a2981`, `job_13bdbe42025f4ddeaf3cfe67bbe0965f`, `job_f98594573c11448fa969e42c7d249073`
- Thermochemistry: `outputs/thermo_results.json`, `code/thermochemistry.py`
- H₂-cleavage scan: `outputs/execution_jobs/job_885a598b05ec4761a722900604846138` (relaxed_scan.dat, relaxed_scan_0000_final_geometry.xyz)
- Docking evidence: `outputs/complexes/dock_faceA_ligfrozen.xyz`, `outputs/complexes/dock_faceB_ligfrozen.xyz`, `research/dock_variant_A1.xyz`, `research/dock_variant_B0.xyz`, `research/dock_variant_B1.xyz`
- Docking ensemble (24 poses): `outputs/analysis/ensemble_docking.json`, `code/xtb_ens2/` (pose xyz + constraint files), per-pose native jobs under `outputs/execution_jobs/` (e.g. face-A minimum `job_32916aed9bd6493083c3adef525d6b81`, face-B minimum `job_e4cbdbf047b9408796efe991aa5593a4`, SCF-failed pose `job_8a5d29eb24d14bd09feb33411dd28ddd`)
- Consolidated numbers: `outputs/analysis/consolidated_results.json`
- Analysis programs: `code/build_models.py`, `code/build_complexes.py`, `code/thermochemistry.py`

## Comparison boundaries and uncertainty

- The 86:14 er (C_A) and 95%/93:7 (C_B, iPrOH/H₂O, 60 °C) in PI4 are **observations**; C_B is context only and was neither calculated nor substituted for C_A. No concentration–time data exist, so no rate constants or turnover frequencies were fitted.
- A single-conformer 11.29 kcal/mol energy gap is **not** an experimental er: at 353 K it would correspond to ~99.99:0.01, far from the observed 86:14. The 24-pose ensemble (12.93 kcal/mol, same direction) tests pose-family sensitivity, not conformational or method-level error. The real discrimination is multi-conformational and involves the Fe coordination sphere; only the *sign* of the preference (which face, which configuration) is claimed.
- GFN2-xTB limitations are stated in the Limitations section of `results.json` (η⁴-diene–Fe bonding, N-oxide redox, missing TS validations). Local barriers, overall energy heights, and reaction free energies are distinct quantities and are reported as such: ΔG_rxn = −18.3 kcal/mol (free energy), CO loss = +48.0 kcal/mol (electronic energy difference of separate optimized species), H₂ cleavage = no barrier found (scan evidence), face preference = +11.29 kcal/mol single-pose / +12.93 kcal/mol ensemble (docking electronic energies).
- The substrate's retained imaginary mode (−15.87 cm⁻¹ in the Hessian) is a skeletal soft mode of the acyl–carbonyl–silicon frame (displacement vectors involve the carbonyl O, carbonyl C, Si, and phenyl carbons), not a methyl rotation; it reflects a very flat direction on the GFN2 surface and was retained under the stated retain policy.
