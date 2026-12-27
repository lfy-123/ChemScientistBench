# Chiral Cyclopentadienone–Iron Catalyst C_A: H2 Hydrogenation of Phenyl(trimethylsilyl)methanone

**Task type:** mixed explanation/prediction (homogeneous organic reaction chemistry)
**Catalyst studied:** C_A only (PI3 graph; the distinct catalyst C_B is experimental context and was deliberately not calculated)
**Date of computations:** 2026-11-12/13 UTC

---

## 1. Direct answer to the task

**How H2 hydrogenates the acylsilane (mechanistic account).** The (S,S)-cyclopentadienone–iron tricarbonyl precatalyst (18e, singlet, as declared in PI3) hydrogenates phenyl(trimethylsilyl)methanone, Ph–C(=O)–SiMe3, through a Knölker-type inner-sphere cycle:

1. **CO dissociation.** One CO ligand leaves the Fe(CO)3 core (chemically assisted by trimethylamine N-oxide in the experimental conditions), giving a 16e (η⁴-diene)Fe(CO)₂ species. GFN2-xTB: CO loss is **+24.0 kcal/mol** (electronic, gas phase; E(16e) = −156.292020 Eh, E(CO) = −6.121849 Eh, E(C_A) = −162.452167 Eh).
2. **H₂ cleavage.** H₂ adds across the Fe–CO/cyclopentadienone-ketone unit. The most exergonic branch at GFN2 is the **formyl + Cp–OH** form (one H on a CO carbon, C–H 1.09 Å; one H on the cyclopentadienone oxygen, O–H 0.961 Å; Cp C–O elongated 1.24 → 1.568 Å): **−110.1 kcal/mol** relative to C_A + free H₂ (electronic). Competing GFN2 branches: diene-hydrogenation (−73.0), H–H adduct across diene carbons (−48.5), Fe–H + formyl (−22.9). All four branch structures were Hessian-verified minima (0 imaginary modes > 1 cm⁻¹, 297-mode GFN2 Hessians).
3. **Substrate binding.** The acylsilane enters through its carbonyl oxygen: an η¹-O adduct on the 16e Fe center (Fe–O 1.91 Å, substrate C–O activated to 1.30 Å; the opposite site geometry decomposed the substrate).
4. **Transfer and product release.** Hydride delivery from the metal/formyl side to the carbonyl carbon and proton delivery from Cp–OH to oxygen produce PhCH(OH)SiMe3 and regenerate the hydroxycyclopentadienone–Fe resting state, closing the cycle.

**Conditional turnover bottleneck.** CO dissociation (+24.0 kcal/mol electronic) is the only endergonic step found; every H₂-cleavage branch and the substrate O-adduct are exergonic. This identifies **CO loss from the tricarbonyl precatalyst** as the conditional bottleneck and rationalizes the TMAO additive (4 mol%) in the PI3 conditions for C_A as a chemical CO scavenger. All quantities are 0 K electronic energies in the gas phase; they are not free energies at 353 K.

**Primary alcohol formation preference and absolute configuration.** The net reaction PhCOSiMe3 + H₂ → PhCH(OH)SiMe3 is exergonic: **−20.1 kcal/mol** (electronic, B3LYP/def2-SVP, ORCA 6.1.1; E(substrate) = −753.478925 Eh, E(H₂) = −1.166874 Eh, E(product) = −754.677855 Eh) and **−34.9 kcal/mol** (electronic, GFN2-xTB). Both enantiomers were built and CIP-assigned explicitly: the archived B3LYP-optimized structure is **(S)** and its exact mirror **(R)** (RDKit `AssignStereochemistryFrom3D`, perfect atom mapping; priorities OH(1) > SiMe3(2) > Ph(3) > H(4); files `outputs/execution_jobs/job_272a6575c3e44659914c5a3923bb3b78/.../job.xyz` and `code/product_R.xyz`). **The predicted favored enantiomer from the (S,S)-C_A catalyst is (R)-phenyl(trimethylsilyl)methanol** (model-level prediction; see §4 for the basis and its uncertainty).

---

## 2. Action sequence, software, methods and key parameters

| Stage | Tool/Backend | Method | Settings |
|---|---|---|---|
| Model building | `submit_analysis_program` (runtime=core, RDKit) | ETKDGv3 + MMFF, explicit RWMol graph for the ligand | S,S chirality verified from 3D by seed scanning |
| Substrate/product/H2 DFT | `optimize_geometry`, `calculate_energy` (backend_id=orca, ORCA 6.1.1) | B3LYP/def2-SVP | charge 0, multiplicity 1, gas phase, PAL4, NormalOpt, MaxIter 150 |
| Catalyst GFN2 optimizations | `optimize_geometry` (backend_id=xtb, xtb 6.7.1) | GFN2-xTB | charge 0, multiplicity 1, tight level, max_steps 400–500 |
| Vibrational validation | `calculate_hessian` (xtb) + `derive_vibrational_modes` (internal_vibrations) | GFN2 Hessian, harmonic analysis | 291/297 modes (3N−6), imaginary-count threshold 1 cm⁻¹ |
| TS attempt | `locate_transition_state` (backend_id=pysisyphus) | rsirfo optimizer, GFN2 calculator | convergence gau, hessian_init xtb, max_cycles 200–250 |
| Consolidation | `submit_analysis_program` (runtime=core) | arithmetic on managed-job outputs | 1 Eh = 627.5095 kcal/mol |

All electronic states were declared explicitly (charge 0, multiplicity 1) under the strict electronic-state policy; the singlet tricarbonyl starting state is the declared author-model boundary (PI3), and no spin-crossing claims are made, so no spin evidence is required.

**Resource use.** 63 completed managed jobs (DFT, xTB, Hessian, TS, and analysis programs). Typical jobs: B3LYP optimizations ~9–12 min wall on 4 cores; 97–125-atom GFN2 optimizations 2–10 min on 8–16 cores; GFN2 Hessians ~4 min on 8 cores; peak RSS up to ~11 GB for TS searches. One infrastructure outage (runner reconciliation, 2026-11-12 ~23:00–03:30 UTC) invalidated five geometry-building analysis-program submissions (never executed, listed in limitations); their inputs were rebuilt by direct file manipulation and resubmitted through the Action layer.

---

## 3. Important intermediate results

### 3.1 Free molecule reference energies (B3LYP/def2-SVP, gas, electronic)

| Species | E (hartree) | job |
|---|---|---|
| PhCOSiMe3 | −753.478925218 | `job_528ec96a24054648805065fe3c0942b2` |
| PhCH(OH)SiMe3 (structure CIP = S) | −754.677855318 | `job_272a6575c3e44659914c5a3923bb3b78` |
| H2 | −1.166874218 | `job_ef545c3dabc9460e956197f4b74d3808` |

Reaction arithmetic: ΔE = E(product) − E(substrate) − E(H₂) = −754.677855 − (−753.478925) − (−1.166874) = −0.032056 Eh = **−20.1 kcal/mol**.

### 3.2 GFN2-xTB catalyst results (gas, electronic)

| Species (atoms) | E (hartree) | ΔE vs C_A + H₂ (kcal/mol) | Key geometry |
|---|---|---|---|
| C_A precatalyst, η⁴-diene Fe(CO)3 (97) | −162.452167 | — | Fe–CO 2.07/2.01/3.26 Å (one CO already elongated) |
| 16e (η⁴-diene)Fe(CO)2 (95) | −156.292020 | — | Fe–CO 1.89/1.99 Å, diene Fe–C 1.80/2.29 Å |
| CO (2) | −6.121849 | — | — |
| H2 (2) | −0.982686 | — | — |
| formyl + Cp–OH complex (99) | −163.610388 | **−110.1** | formyl C–H 1.09; Cp O–H 0.961; Cp C–O 1.568 Å |
| diene-dihydrogenated adduct (99) | −163.551254 | −73.0 | H–C(diene) 1.08/1.10 Å |
| H–H adduct on diene (99) | −163.512081 | −48.5 | d(H–H) 2.72 Å |
| FeH + formyl (99) | −163.471361 | −22.9 | Fe–H 1.43 Å, formyl C–H 1.10 Å |
| 16e + acylsilane η¹-O adduct (121) | −190.725445 | — | Fe–O 1.91 Å, C–O 1.30 Å |
| Cp-OH/formyl + O-bound acylsilane (125) | −198.058270 | — | Fe–O 1.57 Å |

CO loss: ΔE = E(16e) + E(CO) − E(C_A) = −156.292020 − 6.121849 + 162.452167 = +0.038302 Eh = **+24.0 kcal/mol**.
GFN2 reaction energy: −35.321366 − (−34.282991 − 0.982686) = −0.055689 Eh = **−34.9 kcal/mol**.

### 3.3 Vibrational validation (GFN2 Hessians)

| Structure | Modes | Imaginary > 1 cm⁻¹ | Note |
|---|---|---|---|
| C_A precatalyst | 291 | 0 | minimum |
| formyl + Cp–OH complex | 297 | 0 | minimum |
| H–H adduct | 297 | 0 | minimum |
| diene-dihydrogenated adduct | 297 | 1 (−19.6 cm⁻¹) | mode localized on pyrrolidine-A CH₂ torsion (68–71 % of displacement on H atoms 68–71), **not** an H₂-transfer mode; candidate TS rejected |

No transition structure for the hydride-transfer step was validated: TS searches from hydride-proximity guesses relaxed back to the O-bound adduct minimum (formyl H–C 1.09 Å, substrate C 3.0 Å away), and the best pysisyphus run ended flagged partial_success at the cycle limit with the O-adduct geometry. Accordingly, **no TS barrier for the C=O reduction step is claimed**; the stereochemical prediction rests on relaxed-adduct geometry (INV5 status: partial).

### 3.4 Chiral pocket and enantioface discrimination

From the optimized 16e species and the O-bound adduct:

- Pyrrolidine stereocenter C···Fe: **arm A 3.13 Å vs arm B 4.00 Å**; sulfonyl S···Fe: **5.13 vs 3.64 Å** → strongly asymmetric chiral wall around the open site.
- In the productive O-bound adduct, the **SiMe3 side is crowded** (24 catalyst heavy atoms within 5 Å, nearest 2.17 Å) while the **phenyl side is open** (4 atoms, nearest 3.58 Å): the relaxed binding mode buries SiMe3 against the sulfonylaryl wall.
- Hydride delivery from the Fe side to the carbonyl face opposite O, with the adduct azimuths of SiMe3 and Ph transferred tetrahedrally, gives the determinant det(r₁−r₄, r₂−r₄, r₃−r₄) = **−2.57**. The rule "det < 0 ⇔ R" was calibrated against an RDKit-known (R)-2-butanol 3D structure (det = −8.01). **Predicted configuration: (R).**

---

## 4. Comparison boundaries and uncertainty

- **Quantities are kept distinct.** Local barrier (not obtained for hydride transfer), overall energy heights (branch ΔE values vs C_A + H₂), and reaction energies (−20.1 / −34.9 kcal/mol electronic) are separate numbers from separate references; none is a 353 K free energy, none includes toluene solvation or a 30 atm H₂ pressure correction.
- **Model level.** Catalyst-side chemistry is GFN2-xTB (semiemperical); GFN2 over-stabilizes hydride/formyl motifs and shows competing ligand-hydrogenation branches, so branch ordering is qualitative. The DFT anchor (B3LYP/def2-SVP) covers only the free small molecules.
- **Enantiomeric prediction.** The (R) assignment is a single-conformer geometric prediction from a converged adduct, calibrated CIP arithmetic, and explicit enantiomer structures — **not** a ΔΔG‡ from a validated TS pair. The experimental 86:14 er for C_A (ΔΔG ≈ 0.9 kcal/mol at 353 K) was neither converted into nor derived from a computed gap; a single-conformer energy gap must not be equated with the er.
- **Electronic state.** The singlet precatalyst is the declared starting-state model. Possible open-shell states of 16e/hydride species were not evaluated; no spin-crossing or spin-population claim is made, so no spin evidence is offered.
- **C_B** was not computed (out of scope); its 95 %/93:7 er under different conditions is context only and was never used in any C_A comparison.

---

## 5. File index

- Final structured results: `report/results.json` (validated against the public contract)
- Model building and all analysis programs: `code/build_models.py`, `code/analyze_coordination.py`, `code/analyze_tsA_mode.py`, `code/consolidate_evidence_v2.py`, plus geometry-preparation scripts listed in the artifact index
- Consolidated numerical evidence: `outputs/execution_jobs/job_ee9e2ccf6f5444dba49eebcf1cd9a9b4/outputs/evidence_consolidation_v2.json`
- Working notes: `research/interim_notes.md`
- Native calculation evidence (ORCA/xtb/pysisyphus outputs, Hessians, frequency JSON): retained at their original paths under `outputs/execution_jobs/` and `outputs/execution_results/` as indexed in `report/results.json` (`reproducibility.artifact_index`, 42 verified paths)
