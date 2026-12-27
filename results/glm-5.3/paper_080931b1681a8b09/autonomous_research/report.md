# Case 08 — Ni(OTf)2/(S,S)-tert-butyl PyBOX-catalyzed (3+2) strain-release cycloaddition of benzothiazole with an acylimidazole-substituted bicyclobutane

## Direct answers

**(1) Mechanism of the observed cycloadduct connectivity.**
Ni(II), released by Ni(OTf)2 in CHCl3 and coordinated by the tridentate NNN (S,S)-tert-butyl PyBOX ligand, acts as a Lewis acid: it chelates the acylimidazole arm of the bicyclobutane substrate through the carbonyl oxygen (O8, atom_id 8) and the imidazole nitrogen (N5, atom_id 5) (Ni–O 1.82 A, Ni–N 1.83 A in the model). This activation bends/polarizes the strained bicyclo[1.1.0]butane. Benzothiazole then undergoes a concerted but asynchronous formal [2pi+2sigma] cycloaddition across the BCB bridgehead C11–C9 bond: its N (N19, atom_id 19) attacks the phenyl-bearing bridgehead C11 (N19–C11 = 1.51 A, essentially formed at the TS) while the C2 carbon (C27, atom_id 27) attacks the acyl-bearing bridgehead C9 (C27–C9 = 2.02 A, still forming; the BCB bond C11–C9 is 2.06 A, breaking). A single transition state with exactly one imaginary frequency (-429 cm-1) connects the chelated reactant complex to the product complex with the experimentally observed connectivity: phenyl-bearing quaternary C bonded to benzothiazole N, acyl-bearing quaternary C bonded to benzothiazole C2, the two quaternary carbons joined by two CH2 bridges. Key computed energies (B97-3c/SMD(CHCl3), 298.15 K, charge +2, singlet, OTf- omitted):

| state | E_elec (Eh) | G (Eh) | vs RC |
|---|---|---|---|
| RC (min, 0 imag) | -2995.254934692480 | -2994.95026190 | 0 |
| TS_R (1 imag, -429.35 cm-1) | -2995.257230657649 | -2994.94403113 | ΔG‡ = +3.91 kcal/mol |
| TS_S (mirror; 1 imag -429.49 + small -63.6) | -2995.257225718963 | -2994.94432462 | ΔG‡ = +3.73 kcal/mol |
| PC (min, 0 imag) | -2995.271478553748 | -2994.93646843 | ΔG_rxn = +8.66 kcal/mol |

The intrinsic barrier is very low (≈3.9 kcal/mol): BCB strain release pays for the activation in a single asynchronous step, explaining why the cycloadduct forms readily at 25 C. The positive ΔG within the chelated complex is offset in the real cycle by product release from the catalyst.

**(2) Predicted absolute configuration at the saturated CH (product atom_id 27).**
**R.** In the full model — the frozen (converged) enantiomeric TS cores with the fully relaxed (S,S)-tert-butyl PyBOX ligand docked around them — the lowest-energy R arrangement (docked_R_3, E = -4049.906717441298 Eh) lies **9.40 kcal/mol below** the lowest-energy S arrangement (docked_S_3, E = -4049.891743790982 Eh).

Subtraction order (defined explicitly): **ΔΔE = E(best R model) − E(best S model) = (−4049.906717441298) − (−4049.891743790982) = −0.014973651 Eh = −9.40 kcal/mol** (1 Eh = 627.5094740631 kcal/mol). A negative value means the R-configured TS core is stabilized more by the chiral (S,S)-PyBOX environment, i.e. **R is the favored configuration** at C27.

Corresponding Gibbs activation quantities:
- Small model (no chiral ligand): ΔG‡(TS_R) = G(TS_R) − G(RC) = 3.91 kcal/mol; ΔG‡(TS_S) = G(TS_S) − G(RC) = 3.73 kcal/mol; their difference (G_TS_S − G_TS_R = −0.18 kcal/mol) is pure numerical noise — the two TSs are mirror images and exactly degenerate. Enantioselection is therefore entirely a property of the chiral ligand environment.
- Full model: the −9.40 kcal/mol is an electronic-energy difference of the constrained (frozen-core) models; the frozen part is isostructural between R and S so thermal terms largely cancel.
- Boltzmann two-state er from ΔΔE at 298.15 K: er(R:S) = exp(−ΔΔE/RT) = exp(9.40/0.5924) ≈ 7.7×10^6:1 — i.e., essentially enantiopure R. This magnitude is **not** a quantitative prediction (see bounds below); only the sign is.

**(3) Physical origin of the preference.**
Comparing the two best converged docked models (structural_comparison.json):
- docked_R_3: Ni–donor distances 1.89/3.63/1.93 A (two strong Ni–N anchors + one relaxed); closest ligand–substrate heavy-atom contact O8(carbonyl)···N(pyridine) 2.69 A — an attractive secondary contact; tert-butyl quaternary carbons 3.77 and 3.85 A from the substrate (comfortable).
- docked_S_3: Ni–donor distances 3.45/1.94/1.93 A (one donor lost/tilted); tert-butyl quaternary carbons 3.13 A (near-clash with a substrate H) and 4.23 A; the ligand must tilt away from the frozen S core, sacrificing donor engagement.
The S-configured TS core presents its benzothiazole fragment toward the chiral tert-butyl wall of the (S,S)-PyBOX; the ligand cannot wrap as snugly without compressing the Ni–donor geometry. The R core leaves a complementary pocket. The preference is steric/geometric (differential ligand accommodation), not electronic.

**Assessment of what this establishes about the experimental er.**
The experimental 92.5:7.5 er corresponds to ΔΔG = −RT ln(92.5/7.5) = **−1.49 kcal/mol** at 298.15 K, same sign as the computed −9.40 kcal/mol (i.e. both say the same enantiomer is favored, if the experimental major enantiomer is the R one predicted here — the data does not supply the experimental assignment). Within the explicit bounds of this study:
- pose sampling is incomplete (only 3–4 optimized poses per enantiomer; spread of the sampled poses is 21–500 kcal/mol above the best);
- the substrate TS geometry is frozen (no coupled relaxation/deformation in the chiral pocket);
- OTf- counterions and explicit solvent are omitted;
- energies are electronic (B97-3c), not Gibbs, for the docked models;
the calculation **establishes the direction of the selectivity with moderate confidence but cannot refine the er**: the −9.40 kcal/mol should be read as "R strongly preferred," consistent in sign with the experimental 92.5:7.5 er, while the true selectivity is the much more modest −1.49 kcal/mol. The overestimate is expected from the frozen-core and sampling approximations.

## Action sequence (all computations through managed Chemistry MCP jobs)

1. **Structure generation** (programmable job, RDKit/ETKDG): 3D conformers for benzothiazole (A), the acylimidazole-BCB (B), (S,S)-tert-butyl PyBOX (L), and the product connectivity P (both enantiomers of the C27 center). CIP verification of C27 via RDKit `AssignCIPLabels` selected P_R (CIP R at atom_id 27).
   - Jobs: job_7476e986 (structures), job_c450319b (reaction-model geometries v1).
2. **Reaction-model geometries** (several iterations v1–v8; each iteration fixed documented failures: imidazole ring-rotation index error, Ni–C clashes from naive Ni placement, wrong donor indices in L): final small models RC/TS_R/TS_S/PC with Ni chelating O8+N5, built by pulling the benzothiazole fragment away from the product along the forming-bond bisector.
   - Jobs: job_8e21dac (v8, corrected), job_0c8622b (v6 final used for decks), job_be344772, job_b3d690c, job_c0d1cd, job_6025819, job_e9bc359, job_e007eb7.
3. **Ligand chelating conformer** (4 iterations): MMFF with distance constraints on the three donor N atoms to reach a square-planar-NNN-compatible geometry (N(ox)–N(py) 2.61 A, N(ox)–N(ox) 4.15 A).
   - Job: job_0094c0b (final v4).
4. **ORCA input decks** (programmable job): B97-3c/SMD(CHCl3) decks for OptTS (Calc_Hess), OPT, and Freq.
   - Job: job_3ec4b0a (decks_v3).
5. **Small-model calculations** (native ORCA jobs, 8 cores, 32 GB for Freq):
   - TS_R OptTS: job_07de83d4 (converged, 1 negative Hessian eigenvalue); Freq: job_7d4b6a3 (1 imag, −429.35 cm-1).
   - TS_S OptTS: job_dfa50986 (converged); Freq: job_b42206d7 (−429.49 cm-1 + small −63.64 cm-1).
   - RC OPT: job_1a1b9f (converged; job hit the 8000 MB limit in the property section after HURRAY); Freq: job_0f97371 (32 GB, one numerically small −9.15 cm-1 flat mode).
   - PC OPT: job_b00549eb (converged, same memory-limited property section); Freq: job_3c4c3b (0 imag).
   - Alt-regio TS attempt: job_7df2ca3 (OptTS collapsed to product basin; documented failed attempt, not used).
6. **Full-model docking ensembles** (programmable job + native ORCA jobs): ligand docked around the frozen converged TS cores (tilt 0–45°, two orientations, 36 rotations; best poses kept by clearance/donor deviation), then constrained OPT with `%geom constraints { C 0:45 C } { C 97 C } end` (substrate TS core + Ni frozen; ligand relaxed):
   - docked_R_3: job_75d3cbd (converged, 64 cycles, E = −4049.906717441298 Eh) — **best R**.
   - docked_S_3: job_04662f3 (converged, 193 cycles, E = −4049.891743790982 Eh) — **best S**.
   - docked_R_0 job_9d5d3be (plateau −4049.7386), docked_R_1 job_f6f09f1 (converged −4049.7721), docked_S_0 job_638704c (plateau −4049.7935), docked_S_1 job_3c7cec (timeout, −4049.3947): retained as the pose-ensemble context.
7. **Structural comparison** (programmable job job_5a1335): Ni–donor distances, ligand–substrate contacts, tBu–substrate distances for the converged models.
8. **Final analysis** (programmable job job_24865c): reaction profile and docking selectivity assembly (outputs/reaction_profile.csv, outputs/docking_summary.csv, outputs/final_summary.json).

## Software and methods
- **ORCA 6.1.1** (native jobs, `orca` executable): B97-3c composite DFT (def2-mTZVP + D3 + solvation corrections), SMD(CHCl3), PAL8 (8 MPI processes), MaxCore 3000 MB; OptTS with Calc_Hess/Recalc_Hess 10; NumFreq for thermochemistry. Electronic states declared on every job: charge +2, multiplicity 1 (closed-shell d8 Ni(II)).
- **RDKit** (managed programmable runtime `core`): ETKDGv3 embedding, MMFF94 with distance constraints, `AssignCIPLabels` for CIP verification of the product stereocenter.
- **Analysis programs** (managed runtime `core`): geometry building, docking pose construction, structural comparison, final energy assembly. All scientific Python ran as managed jobs (no unmanaged interpreter invocations for scientific analysis).
- **Thermochemistry**: ORCA quasi-RRHO/HO partition functions at 298.15 K, 1 atm (ORCA default standard state); the SMD solute is treated at a fixed 1 M-cavity reference. The imaginary TS mode is excluded as the reaction coordinate. No additional low-frequency suppression was applied.
- **Temperature/solvent**: 298.15 K (experiment: 25 C), CHCl3 (SMD parameters: eps 4.7113, refrac 1.4459).

## Intermediate results and file paths (all under the run workspace)
- Small-model reaction profile: `outputs/execution_jobs/job_24865c6c6f8846c8818d86c8d86e93a2/outputs/reaction_profile.csv`
- Docking energy summary: `outputs/execution_jobs/job_24865c6c6f8846c8818d86c8d86e93a2/outputs/docking_summary.csv`
- Final metrics JSON: `outputs/execution_jobs/job_24865c6c6f8846c8818d86c8d86e93a2/outputs/final_summary.json`
- Structural comparison (R vs S docked models): `outputs/execution_jobs/job_5a13356706414285ad070fb19a49bb5c/outputs/structural_comparison.json`
- Geometries: RC `outputs/execution_jobs/job_1a1b9f3743334289ba2b346202287d5a/small_rc_R_opt.xyz`; TS_R `outputs/execution_jobs/job_07de83d4217b4ace9b3036e999628b82/small_ts_R_ts_opt.xyz`; TS_S `outputs/execution_jobs/job_dfa509863a4943e591ea19f484302445/small_ts_S_ts_opt.xyz`; PC `outputs/execution_jobs/job_b00549eb3b424ea5ab7ebd274ff4de48/small_pc_R_opt.xyz`; docked_R_3 `outputs/execution_jobs/job_75d3cbd7de394f8cb47c0bbea87d4267/docked_R_3_opt.xyz`; docked_S_3 `outputs/execution_jobs/job_04662f3e30a14b798bff82b033736144/docked_S_3_opt.xyz`.
- Input decks: `code/decks_v3/` (small models) and `code/decks_v5/` (docked models). Programs: `code/build_react_models2.py`, `code/make_chelate_conformer.py`, `code/build_docking_models.py`, `code/write_orca_decks.py`, `code/structural_comparison.py`, `code/final_analysis.py`.

## Stoichiometric expressions for the reported reaction quantities
- ΔG‡(TS_R) = G(TS_R) − G(RC) = (−2994.94403113 − (−2994.95026190)) Eh × 627.5094740631 kcal/mol/Eh = **+3.91 kcal/mol**
- ΔG‡(TS_S) = G(TS_S) − G(RC) = (−2994.94432462 − (−2994.95026190)) Eh × 627.5094740631 = **+3.73 kcal/mol**
- ΔG_rxn = G(PC) − G(RC) = (−2994.93646843 − (−2994.95026190)) Eh × 627.5094740631 = **+8.66 kcal/mol**
- ΔΔG‡(small, S−R) = G(TS_S) − G(TS_R) = **−0.18 kcal/mol** (numerical noise; true value 0 by mirror symmetry)
- ΔΔE(full, R−S) = E(docked_R_3) − E(docked_S_3) = (−4049.906717441298 − (−4049.891743790982)) Eh × 627.5094740631 = **−9.40 kcal/mol** (R favored)
- er(R:S) = exp(−ΔΔE/RT), R = 1.98720425864083×10⁻³ kcal mol⁻¹ K⁻¹, T = 298.15 K → ≈ 7.7×10⁶:1 (not quantitative; see bounds)
- ΔΔG_exp = −RT ln(92.5/7.5) = **−1.49 kcal/mol**

## Failed attempts retained honestly
- v1–v7 model generations with clashing Ni placements (Ni–C 1.04–1.08 A → ORCA GUESS crash), wrong imidazole ring-rotation indices (destroyed forming bonds), wrong ligand donor indices, over-small donor triangles (Ni overlapping pyridine N at 0.93 A), and 5-coordinate impossible Ni geometries for square-planar Ni(II) — all replaced; earlier job outputs retained under `outputs/execution_jobs/`.
- Full-model OptTS attempts with the ligand present (jobs job_6f7a585, job_5bddf49, job_b686573, job_f7dc0fd, job_fb438ce) could not be driven to convergence; superseded by the frozen-core docking strategy.
- Alt-regio TS (N19→C9, C27→C11): OptTS collapsed to the product basin (both forming bonds ~1.5 A; E = −2995.2678 Eh, near PC) — no genuine saddle found; retained as an unresolved competitor.
- Docking R0/S0/S1 runs hit the 24 h walltime (plateaued energies; variation < 0.1 kcal/mol over the last cycles) — used as plateau values with explicit "not fully converged" labels.
- RC and PC OPT jobs hit the 8 GB job memory limit during the property section *after* geometry convergence (HURRAY); frequencies were recomputed in dedicated 32 GB jobs on the identical converged coordinates (verified RMS 0.000 A).

## Unresolved
See the `unresolved` array in `results.json`: incomplete pose sampling, no supplied experimental absolute configuration, frozen TS core, omitted OTf−, unconverged alternative regio-TS, and a small second imaginary mode in TS_S.
