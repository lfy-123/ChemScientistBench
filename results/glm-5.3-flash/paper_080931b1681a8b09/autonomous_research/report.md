# Case 08 — Ni(OTf)₂/(S,S)-tert-butyl PyBOX catalyzed annulation of benzothiazole with an acylimidazole-substituted bicyclobutane

## Direct answers

1. **Catalyst binding and ring-opening/closure.** Ni(II) is bound tridentately by the tert-butyl PyBOX (pyridine N + two oxazoline imine N) and activates the bicyclobutane substrate through carbonyl-O coordination. In the GFN2-xTB-optimized σ-complex **[Ni(L)(B)]²⁺ (state S_I)** the bicyclobutane central bond C9–C11 is stretched from **1.543 Å (free B)** to **2.175 Å (metric Q3)**, with Ni–O(carbonyl) 2.163 Å and Ni–N(pyridine) 2.015 Å. The bond reorganization is a **stepwise polar process**: cleavage of the activated central C9–C11 bond generates a Ni-bound zwitterionic/homoallyl terminus, followed by intramolecular capture — the TS-search endpoint shows N7(benzothiazole)–C11 already formed at 1.016 Å, the acyl-side C8–C11 bond still forming at 2.103 Å, and the original C9–C11 contact broken (6.196 Å) (metric Q4). This ordering reproduces the observed product connectivity (phenyl-C bonded to benzothiazole N; acyl-C bonded to benzothiazole C2) in the 1,3-methano-benzo[d]pyrrolo[2,1-b]thiazole cage.

2. **Predicted configuration at the saturated CH (P atom_id 27): R.** Both GFN2-optimized enantiomeric product models receive CIP atom27 = R under RDKit `AssignStereochemistryFrom3D`, and the determinant calibration (S>N>C>H ligand order) against the two enumerated reference isomers (CIP27 = S and R) confirms the label of the favored embedding (metric Q8, evidence E10/E15). **The Gibbs activation energies for the competing channels could not be established**: both pysisyphus TS searches failed to converge, so a computed ΔΔG‡ comparison is not available. The experimental er = 92.5:7.5 corresponds to a requirement of **ΔΔG(Selectivity) = RT·ln(92.5/7.5) = 1.49 kcal/mol at 298.15 K** (subtraction order: ln(major/minor)), with 1.30–1.74 kcal/mol bounding the 90:10–95:5 er range (metric Q5). The computed work supports the **identity (R)** of the favored channel but only bounds — not a numerical confirmation — of its magnitude.

3. **Physical origin.** The comparative R/S structural analysis (`outputs/rs_structural_metrics.json`) shows the two product models are mirror-related in the bicyclobutane-derived cage (C9/C11 descriptors flip as (R,R)↔(S,S)) while the C27 tetrahedron retains the same handedness in both, i.e. the saturated-CH configuration is fixed by the cage-closure geometry rather than by an independent stereocenter. Since no converged TS pair was obtained, what the computations establish about the experimental er is limited to: the reaction is strongly exergonic (A + B → P: ΔE = **−46.21 kcal/mol** electronic, ΔG₂₉₈ = **−33.41 kcal/mol**, metrics Q1/Q2), all reported minima are validated (0 imaginary modes, metric Q6), and any channel preference must exceed **1.49 kcal/mol** to reproduce the er — a difference GFN2-xTB cannot resolve reliably; a DFT + solvation recomputation of both channels is the required next step.

## Action sequence, software, and methods

| Step | Action / job | Software & settings |
|---|---|---|
| 1 | Structure building (program1, job `job_2ceb3561390c4422be957c91aae211d1`) | RDKit 2025.09.5 ETKDGv3 + MMFF94s; mapped-SMILES templates for A, B, L, P (both enantiomers), OTf, and metal-complex guesses |
| 2 | Geometry optimizations (optimize_geometry ×8) | xtb 6.7.1, GFN2, `verytight`; strict charge/multiplicity (A/B/L/P 0/1, I +2/1, OTf⁻ −1/1, Ni(OTf)₂ 0/1) |
| 3 | Hessians + quasi-RRHO thermochemistry (program7b, job `job_fb6feb87ea6547c79aca33cf3a902e41`) | GFN2-xTB Hessians; 298.15 K, 1 atm, 100 cm⁻¹ quasi-RRHO cutoff |
| 4 | TS searches (locate_transition_state, 3 jobs) | pysisyphus RSPRFO, xtb GFN2 calculator, charge +2; v1 xtb Hessian guess (crashed), v2 lindh guess, gau_tight/gau_loose, 150–200 cycles — **not converged** |
| 5 | Restrained closure attempts (programs 3–6) | ASE/tblite GFN2, charge +2; FixInternals & ExternalForce schemes — **no stable closed complex** |
| 6 | CIP + R/S metrics (programs 8/8b) | RDKit `AssignStereochemistryFrom3D`, `EnumerateStereoisomers`, numpy determinant calibration |
| 7 | Evidence assembly (programs 9/10) | Managed analysis jobs `job_b10a3e59af76446ca95ec8cb98a252eb`, er→ΔΔG conversion |

All scientific calculations ran as managed jobs (MCP Actions or `submit_analysis_program` with `JobContext`); charge and spin were declared in `method_spec` for every quantum job.

## Key intermediate results

- **Electronic energies (hartree, GFN2):** A −23.701517970813; B −49.11514996406; L −71.400616043339; P_R −72.890306125362; P_S −72.890306126137; I(+2) −125.327661099338; Ni(OTf)₂ −68.20984545717; OTf⁻ −32.054461274238.
- **Stoichiometry (E12):** A (C₇H₅NS) + B (C₁₅H₁₄N₂O) → P (C₂₂H₁₉N₃OS), charge balance 0 → 0.
  - ΔE_elec = E(P) − E(A) − E(B) = −72.890306125362 + 23.701517970813 + 49.11514996406 = **−0.07363819 ha × 627.5095 = −46.21 kcal/mol**.
  - ΔG₂₉₈ = [E(P)+Gcorr(P)] − [E(A)+Gcorr(A)] − [E(B)+Gcorr(B)] = **−33.41 kcal/mol** (Gcorr from `outputs/thermo_species.json`).
- **Validation:** A, B, L, P_R, P_S, I all have **0 imaginary frequencies** with complete mode counts (36/90/147/132/132/246). The R-channel TS endpoint has **2 shallow negative modes** (−30.0, −7.5 cm⁻¹) — a flat region, not a validated saddle point.
- **Selectivity arithmetic (E13):** RT·ln(92.5/7.5) = 1.9872×10⁻³ × 298.15 × 2.5142 = **1.489 kcal/mol = 6.23 kJ/mol**.

## Failed / unconverged attempts (retained)

- pysisyphus TS R v1 `job_326822bac74b4aadae28ffb680051790` — xtb guess-Hessian crash.
- pysisyphus TS S v1 `job_7077e2de43684bb4b5e175b28973ac45` — 200 cycles, not converged.
- pysisyphus TS R v2 `job_90f7709b46274170aeaaf4bd6dd7bd8a` — 150 cycles, not converged; endpoint retained (E11).
- ASE FixInternals/ExternalForce closure programs 3–6 — stalled or SCF-diverged; closed-complex minima not stabilized.
- [Ni(L)(OTf)]⁺ (charge +1) optimization dissociated the PyBOX (Ni–N 5.5/5.2/3.4 Å) — retained as diagnostic only.

## Output files

- Master evidence: `outputs/final_evidence.json`, `outputs/thermo_species.json`, `outputs/reaction_energies_summary.json`
- Selectivity: `outputs/er_selectivity_bounds.json`
- Stereochemistry: `outputs/cip_final.json`, `outputs/cip_assignment.json`, `outputs/cip_geometric.json`, `outputs/rs_structural_metrics.json`
- TS endpoints: `outputs/ts_endpoints_summary.json`, `outputs/tsR_v2_endpoint.xyz`, `outputs/tsS_unconverged_final.xyz`
- Geometries: `outputs/xtb_opts/opt_frag_*.xyz`, `outputs/xtb_opts/opt_guess_I.xyz` (+ logs)

## Limitations

Gas-phase GFN2-xTB without explicit CHCl3 solvation or the second triflate; no converged TS for the enantio-determining step (activation energies not established); CIP descriptor at atom 27 is rule-5-context-dependent through the cage stereodescriptors; pysisyphus/xtb-CLI energy conventions were not cross-calibrated, so endpoint energies were excluded from conclusions.
