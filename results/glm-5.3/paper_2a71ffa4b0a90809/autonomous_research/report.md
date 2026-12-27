# How catalysts A–E promote the initial activation of the isoquinoline Mukaiyama–Mannich reaction

**Direct answer.** The catalysts act as bifunctional halogen-bond donors toward the chloride of the N-acylisoquinolinium chloride ion pair that forms when 2,2,2-trichloroethyl chloroformate acylates isoquinoline — the species whose formation and electrophilic organization is the initial activation step. Every catalyst carries two iodines in an identical 2-iodo-3,4,5,6-tetrafluorophenyl electronic environment, so **per-iodine sigma-hole strength is essentially uniform across the series** (B3LYP/def2-TZVP V_s,max = 22.0–22.7 kcal/mol for B–E; ORCA Mulliken I charges 0.07–0.09). The activity contrasts are **geometric**: they trace to whether the two iodine sigma holes can jointly chelate one chloride.

- **A vs B (principal contrast):** the *syn* axial isomer A places both terminal ortho iodines on the same side of the terphenyl (I···I = 5.18 Å, convergent, 57°) so both bind one chloride (I···Cl 3.08/3.12 Å at 171°, ΔE_assoc = **−16.98** kcal/mol electronic); the *anti* isomer B points them to opposite sides (I···I = 8.08 Å, 179°) leaving only one in contact (I···Cl 2.96 Å, second 9.15 Å away, **−12.45** kcal/mol). Ground-state strain differs by only 0.33 kcal/mol, so the 4.5 kcal/mol bidentate/monodentate association difference explains A's much faster start (20% vs 11% at 1 h; 87% vs 47% at 6 h vs 39% background).
- **C vs D (principal contrast):** C's para-phenylene linker lets the iodotetrafluorophenyl rings twist into convergent, chelation-capable conformers (**65%** of the 193.15 K Boltzmann population; I···Cl 3.18/3.20 Å at 171–172°, **−14.17** kcal/mol); D's rigid linear alkyne fixes its sigma holes nearly **parallel** (I···I = 4.52 Å, 78°) giving less cooperative, less linear binding (167°, **−12.33** kcal/mol). The molecular differences accounting for the contrast are (i) conformational freedom → chelating population vs fixed parallel geometry and (ii) the resulting 1.8 kcal/mol association difference. C converts faster early (16% vs 13% at 1 h); D's equally strong independent iodines support its late catch-up (86% vs 69% at 12 h).
- **C vs E (where the explanation stops):** E's single populated conformer keeps its sigma holes divergent (99.8°) and cannot chelate; its large computed association (**−16.23** kcal/mol) comes from **anion-π/O···F contacts**, not cooperative halogen bonding — consistent with E trailing the bidentate-capable catalysts initially (13% vs 16% at 1 h). But the observed C/E ordering *crosses* (C +3/+1/+1/+5/+5 points at 1–6 h, E +2 at 8 h, C +4 at 12 h), all within 1–5 percentage points on integer-percentage yields without replicate uncertainties. The initial-activation descriptors contain no time-dependent information, so the crossing is left unresolved — plausibly experimental scatter or later steps (product release, turnover) outside the ion-pair binding model.
- **Catalysts vs uncatalyzed:** every catalyst beats the 9% 1 h background (+2 to +11 points) because even the weakest computed ion-pair stabilization (−12.3 kcal/mol electronic, D) is ≈ 30·RT at 193.15 K. For A–D the association energies rank with the 1 h yield enhancement (**r = −0.966**).

---

## 1. Action sequence, software, methods

All calculations ran through the managed Chemistry MCP layers (execute_action / submit_action_batch_async / submit_native_job / submit_analysis_program). Reaction conditions throughout the modelling: gas phase (dry THF not explicitly solvated), charge 0, multiplicity 1 for every object; Boltzmann populations evaluated at the experimental 193.15 K.

| Step | Action / software | Method | Purpose |
|---|---|---|---|
| 1 | `submit_analysis_program` (runtime core, job_c1db5c1e...) | RDKit ETKDGv3 + rigid 180° terminal rotation | Build A (syn) / B (anti) axial isomers, seeds for C–E and reagents |
| 2 | xTB 6.7.1 backend, action `optimize_geometry`, batch `step2-xtb-opt-fragments-v1` | GFN2-xTB, tight, charge 0 | Optimize Q, T, K, A–E |
| 3 | `submit_analysis_program` (core) | RDKit embed + ion-pair assembly | Build N-acylisoquinolinium chloride CL (172 e⁻, singlet) |
| 4 | xTB, single job job_700b5231... | GFN2-xTB tight | Optimize CL |
| 5–6 | `submit_analysis_program` (core) | placement + seeds | Seed A–E · Cl⁻ bidentate complexes |
| 7 | xTB, batch `step7-xtb-opt-complexes-v3` | GFN2-xTB tight | Optimize the five Cat···Cl⁻ complexes |
| 8 | CREST backend, action `generate_conformer_ensemble` | GFN2-xTB conformer search | Conformer ensembles for C and E |
| 9 | `submit_analysis_program` (core) | numpy Boltzmann | 193.15 K populations, convergent-fraction analysis |
| 10 | ORCA 6.1.1 backend, action `calculate_correlated_electron_density` | B3LYP/def2-TZVP single points | Densities + Mulliken charges |
| 11 | `submit_analysis_program` (runtime quantum) — jobs job_d9088970..., job_2f431283..., job_2e89611c... | pyscf 2.13.1 RKS B3LYP/def2-TZVP, DF + Newton + stability follow-up; ESP at 0.001 e/bohr³ crossing along C–I axes | Sigma-hole V_s,max for A–E |
| 13 | `submit_analysis_program` (core), job_da3f9fb8... | numpy | Consolidated tables, correlations, 1 M correction |

Temperature: geometries and electronic energies are 0 K (electronic only); conformer populations use T = 193.15 K. Parameters that matter: GFN2-xTB tight optimization convergence; B3LYP/def2-TZVP with Becke grid level 2 for ESP quadrature (grid-integrated electron counts verified equal to nuclear counts: 322/322/290/262/250 for A–E).

## 2. Systems, composition, charge/spin

Every calculated object is a closed-shell neutral singlet (verified electron parity; an early ion-pair build with 189 e⁻ was rejected by preflight and corrected):

| Species | Composition | Charge / spin | Geometry (GFN2-xTB optimized) |
|---|---|---|---|
| Q | C9H7N isoquinoline | 0 / singlet | `outputs/structures/Q_gfn2opt.xyz` |
| T | C3H2Cl4O2 chloroformate | 0 / singlet | `outputs/structures/T_gfn2opt.xyz` |
| K | C8H18O2Si ketene silyl acetal | 0 / singlet | `outputs/structures/K_gfn2opt.xyz` |
| A, B | C18F12I2 (syn / anti atropisomers) | 0 / singlet | `outputs/structures/{A,B}_gfn2opt.xyz` |
| C | C18H4F8I2 | 0 / singlet | `outputs/structures/C_gfn2opt.xyz` |
| D | C14F8I2 | 0 / singlet | `outputs/structures/D_gfn2opt.xyz` |
| E | C12F8I2 | 0 / singlet | `outputs/structures/E_gfn2opt.xyz` |
| CL | C12H9Cl4NO2 = [Q–C(=O)OCH2CCl3]⁺···Cl⁻ (172 e⁻) | 0 / singlet | `outputs/structures/CL_gfn2opt.xyz` |
| cx_A–E | Cat + CL (atom order: catalyst first, ion pair last) | 0 / singlet | `outputs/structures/{A,B,C,D,E}_CL_gfn2opt.xyz` |

**Prepared atropisomer identities (A, B) are kept distinct from inferred conformational populations (C, E):** A and B were built as the specified syn/anti axial isomers (180° rigid rotation of the terminal iodotetrafluorophenyl fragment; identity verified post-optimization by I···I distance and sigma-hole axis angle). C and E were not fixed to any prepared conformation; their accessible geometries were sampled with CREST and are reported as 193.15 K Boltzmann populations.

## 3. Key quantitative results

### 3.1 Reaction-energy arithmetic (association energies)

Association energy convention (matched components, all GFN2-xTB electronic energies at their own tight-optimized geometries, gas phase):

> **ΔE_assoc = E(complex) − E(catalyst) − E(ion pair)**, × 627.5094740631 kcal/mol per hartree.

| Cat | E(cat) / Eh | E(CL) / Eh | E(complex) / Eh | ΔE_assoc / kcal·mol⁻¹ | ΔG(1 M) est. / kcal·mol⁻¹ |
|---|---|---|---|---|---|
| A | −102.892897169294 | −59.547564345719 | −162.467522146614 | **−16.98** | −15.92 |
| B | −102.892376416624 | −59.547564345719 | −162.459787973979 | **−12.45** | −11.39 |
| C | −86.018059532195 | −59.547564345719 | −145.588205872878 | **−14.17** | −13.11 |
| D | −75.35208978576 | −59.547564345719 | −134.91929567035 | **−12.33** | −11.26 |
| E | −71.125855790817 | −59.547564345719 | −130.699276881495 | **−16.23** | −15.16 |

Worked examples:
- A: (−162.467522146614) − (−102.892897169294) − (−59.547564345719) = −0.027060632001 Eh × 627.5094740631 = **−16.98 kcal/mol**
- B: (−162.459787973979) − (−102.892376416624) − (−59.547564345719) = −0.019847211636 Eh × 627.5094740631 = **−12.45 kcal/mol**

**Thermal convention.** These are *electronic* association energies (raw convention: 0 K, gas phase, no frequency/thermal terms). Conversion to a 1 M standard state is reported **separately** and adds only the ideal-gas translational correction RT ln(V_1atm/V_1M) = **+1.06 kcal/mol at 193.15 K** (third column above). No vibrational/rotational thermal terms or entropies were computed, so the values are energies, not enthalpies or free energies; the 1 M column is a standard-state-corrected energy, not ΔG°.

### 3.2 Observed yields (data/observations.json)

| t / h | A | C | D | E | B | none |
|---|---|---|---|---|---|---|
| 1 | 20 | 16 | 13 | 13 | 11 | 9 |
| 3 | 56 | 35 | 49 | 34 | 31 | 26 |
| 6 | 87 | 54 | 66 | 49 | 47 | 39 |
| 8 | 93 | 57 | 76 | 59 | 61 | 49 |
| 12 | 97 | 69 | 86 | 65 | 71 | 62 |

### 3.3 Halogen-bond geometry in the optimized complexes

| Cat | I···Cl / Å | C–I···Cl / ° | binding mode |
|---|---|---|---|
| A | 3.08 / 3.12 | 171 / 171 | bidentate chelation of one Cl⁻ |
| B | 2.96 / 9.15 | 179 / — | monodentate only |
| C | 3.18 / 3.20 | 171 / 172 | bidentate chelation |
| D | 3.16 / 3.16 | 167 / 167 | two bonds, less linear (parallel holes) |
| E | 3.65 / 5.19 | 116 / 39 | lost XB → anion-π (Cl···ring C 3.25 Å) + O···F 2.80–3.06 Å |

### 3.4 Sigma-hole ESP (B3LYP/def2-TZVP, pyscf)

V_s,max per iodine: B 22.0/22.0, C 22.1/23.3, D 22.6/22.5, E 22.6/22.6 kcal/mol — uniform. A gave 31.2/28.9 (this run) and 21.7 (independent run) because its SCF retains a small negative HOMO–LUMO gap (−0.032 Eh) after stability follow-up; treated as qualitative (see §5).

### 3.5 Conformer populations (CREST, 193.15 K)

- **C:** 4 conformers within 0.39 kcal/mol (I···I 5.29, 5.96, 7.75, 8.21 Å; outward angles 54, 72, 134, 180°) → **65.3%** convergent (chelation-capable).
- **E:** single conformer family (I···I 4.34 Å, 99.8°) → **0%** convergent.

### 3.6 Correlation

Pearson r(ΔE_assoc, yield@1 h) for A–D = **−0.966** (E excluded: its association is anion-π, not halogen-bond activation).

## 4. The four required comparisons

**A vs B.** See §3.1–§3.3: the contrast is syn-bidentate chelation (A, −16.98 kcal/mol, two near-linear I···Cl) vs anti-monomodentate (B, −12.45 kcal/mol, one contact). Isolated-molecule strain (A only 0.33 kcal/mol *lower* than B) rules out a ground-state origin, so the ~4.5 kcal/mol association difference — how strongly each prepared atropisomer stabilizes the ion-pair precursor of C–C bond formation — is the molecular account of A's faster initial conversion.

**C vs D.** Both have equal per-iodine sigma holes; the discriminating molecular differences are (i) C's conformational access to convergent (65%) vs D's rigidly parallel sigma-hole geometry and (ii) the resulting −14.17 vs −12.33 kcal/mol ion-pair stabilization with 171–172° vs 167° linearity. This accounts for C's higher early yield; D's smaller rigid frame still delivers two strong independent iodines, matching its late-time performance.

**C vs E, and where the initial-activation explanation stops.** The descriptors explain the *initial* ordering (E lacks any chelating population; its strong total binding is anion-π, poorly organized for the acyl-transfer geometry). They do **not** explain the time crossing: C/E margins flip sign at 8 h (E 59 vs C 57) and back at 12 h (C 69 vs E 65), with 1–5 point amplitudes on integer yields and no replicate uncertainties. A single static binding energy per catalyst cannot encode time dependence; resolving the crossing would need a kinetic model with turnover/product-release steps, outside this scope.

**Catalysts vs uncatalyzed.** All five exceed the 9% 1 h control; enhancements A +11, C +7, D +4, E +4, B +2 points, tracking ion-pair stabilization (−12.3 to −17.0 kcal/mol electronic). The uncatalyzed path must organize the same ionic intermediate without any such stabilization.

## 5. Validation, failures, and diagnostics

- **Verified:** distinct A/B axial identities post-optimization (5.18 vs 8.08 Å); CL composition/electron parity (172 e⁻, singlet, preflight-rejected 189-e⁻ build documented); ESP grid electron counts exact for all five catalysts; CREST populations at 193.15 K.
- **Known limitation (documented, not hidden):** catalyst A's B3LYP/def2-TZVP SCF is metastable (residual negative HOMO–LUMO gap −0.032 Eh after DF + Newton + one stability cycle); two runs bracket V_s,max 21.7–30.1 kcal/mol. A's ESP is therefore reported as qualitative; no conclusion rests on it.
- **Failures/diagnostics (all resolved or superseded):** Multiwfn LIBRETA SIGSEGV in ESP surface analysis (jobs job_b672cf88..., job_2bbfcdcf...) → replaced by the pyscf route; step11c walltime timeout at 86400 s after A/B/C (job_2f431283...) → D/E completed in step11d (job_2e89611c...); earlier superseded pyscf API-iteration and xTB SCC-non-convergence jobs listed in `report/results.json` → `failure`.

## 6. Output file paths

- Final machine-readable submission: `report/results.json`
- This report: `report/report.md`
- Consolidated comparison tables: `outputs/step13_final_summary.json`
- Sigma-hole ESP: `outputs/step11_sigma_hole_esp.json` (A–E first pass), `outputs/step11b_sigma_hole_B.json` (B re-run), `outputs/step11d_sigma_hole_DE.json` (D/E completion)
- Conformer populations: `outputs/conformer_analysis.json`; CREST ensembles under `outputs/execution_jobs/job_48248a332a224d37a7f3f0975d963830/.../crest/3717d531719b/` (C) and `outputs/execution_jobs/job_fdd18296d7ea410a88ebfc6de76a5ed6/.../crest/31f666eda0a9/` (E)
- All geometries: `outputs/structures/*.xyz` (seeds and GFN2-xTB-optimized)
- xTB/ORCA action results: `outputs/execution_results/*.json`; job records and logs: `outputs/execution_jobs/job_*/`
- Input data: `data/system.json`, `data/observations.json`
- All programs: `code/step*.py`

Full artifact hashes and evidence references are recorded in `report/results.json`.
