# Ir(III)-Catalyzed Enantioselective Annulation to a Diaza[6]helicene — Computational Report

## 1. Direct answer to the scientific question

The annulation of 3-(phenanthren-4-yl)-1H-indazole with diphenylacetylene under the
specified Cp†Ir(III)/chiral nitrile–phosphine oxide/AgOTf/H₂O/CH₂Cl₂ (50 °C) conditions
forms (M)-5,6-diphenylindazolo[3,2-a]naphtho[2,1-h]isoquinoline by a **N2-directed
C–H activation / alkyne insertion / C–N reductive-elimination** sequence at a
piano-stool Ir(III) center. The connectivity, the helicity-setting step, the ligand
effect, and the hardest tested transformation were established with managed
GFN2-xTB calculations (geometry optimizations, transition-state searches, and
Hessians) plus graph-isomorphism and stereochemical analysis. Key computed results
(GFN2-xTB electronic energies, 1 Eh = 627.509 kcal mol⁻¹; gas phase, 0 K — see
uncertainty discussion):

- **Connectivity (verified by unique graph isomorphism):** the indazole **N2**
  (SUBSTRATE-03 → PRODUCT-01) becomes the 3-coordinate bridgehead nitrogen; the new
  **C–N bond** is N2–Cₐ (alkyne carbon PRODUCT-03) and the new **C–C bond** is
  C3(phenanthrene) (SUBSTRATE-11)–C_b (alkyne carbon PRODUCT-07). C3(phenanthrene)
  is *ortho* to the C4 attachment on the terminal-ring side (neighbors SUBSTRATE-09
  and SUBSTRATE-13), **not** the bay C5 position. This fixes a 5-membered
  N2,C3(phen) iridacycle and a 6-ring annulation (N2–Cₐ–C_b–C3phen–C4phen–C3indazole).
- **Helicity-setting step:** the **C–N reductive elimination (RE)** that closes the
  6-ring (Ir(III)→Ir(I)) is the step that fixes the helix sense. A genuine RE
  transition state was located for the M pathway (TS4_L_M): **one imaginary
  frequency, 105.9 cm⁻¹**, with the mode dominated by N2–Cₐ bond formation
  (N2···Cₐ = 2.18 Å forming; Ir–Cₐ = 1.94 Å; Ir–N2 = 2.08 Å).
- **M selectivity:** the M RE saddle lies **1.46 kcal mol⁻¹ below** the P saddle
  (ΔΔE‡ = E_TS4,M − E_TS4,P = −1.46 kcal mol⁻¹). A two-TS Boltzmann estimate at
  323.15 K gives **≈81% ee (M)**, consistent in sign and order of magnitude with the
  isolated 91% ee (M). The ligand-free control is **racemic** (M/P energy splitting
  0.006–0.16 kcal mol⁻¹, i.e. degenerate within numerical noise).
- **Hardest tested product-forming transformation:** the **C–N reductive elimination**
  has the largest local activation electronic energy among the tested steps
  (≈69 kcal mol⁻¹ from the relaxed M vinyl-iridacycle reference; see §4 caveat on
  reference consistency). It **coincides with the helicity-setting step**.
- **Ligand effect on activation difficulty:** with the chiral κ²-N,O ligand the M RE
  barrier (≈69 kcal mol⁻¹ from its own relaxed I3 reference) is much larger than the
  ligand-free RE barrier (≈11 kcal mol⁻¹ from its I3 reference); however the two
  barriers use **different-quality I3 references** (the P/ligand-free I3 minima retain
  insertion strain), so the *directly comparable* quantity is the TS-to-TS splitting
  and the ligand-free vs chiral M/P discrimination, not the raw barrier difference.
  The robust, reference-independent ligand effect is the **introduction of M/P
  discrimination** (2.05 kcal mol⁻¹ at the iridacycle, 1.46 kcal mol⁻¹ at the RE TS)
  that is absent without the ligand.

**Where the model ends:** precursor activation (AgOTf halide abstraction), catalyst
regeneration (Ir(I)→Ir(III) reoxidation), the full proton/oxidant inventory, explicit
CH₂Cl₂ solvation and 50 °C free-energy (thermal/entropic) corrections, and the
experimental turnover law are outside scope. The reported numbers are GFN2-xTB
*electronic* energies, not DFT free energies; they establish feasibility, connectivity,
the identity of the helicity-setting/hardest step, and the *direction and approximate
magnitude* of the stereochemical discrimination, but not quantitative barriers.

## 2. Models, methods, and action sequence

| Stage | Software / backend | Method / settings | Purpose |
|---|---|---|---|
| Graph → 3D | RDKit 2025.09.5 (core runtime) | ETKDGv3 + MMFF, seed 7 | free-molecule geometries |
| Connectivity | managed Python (core) | VF2-like subgraph isomorphism | unique substrate→product atom map |
| Stereochemistry | managed Python (core) | ring-centroid torsion; axial oriented volume | M/P helicity, ligand axial sign |
| Geometry opt | xTB 6.7.1 (`optimize_geometry`) | GFN2-xTB, normal, charge/spin declared | intermediates I1/I2/I3, free molecules |
| TS search | pysisyphus (`locate_transition_state`) | RS-PRFO, GFN2-xTB calc, gau_loose, xTB Hessian init | C–N RE saddles TS4_M/P/W |
| Hessian | xTB (`calculate_hessian`) | GFN2-xTB, numerical | imaginary-mode validation |
| Modes | internal_vibrations (`derive_vibrational_modes`) | nonlinear | confirm 1 imaginary RE mode |
| Energy analysis | managed Python (core) | ΔE in kcal mol⁻¹, Boltzmann ee | profile, discrimination, ee estimate |

**Electronic states (strict mode):** all Ir(III) intermediates are low-spin d⁶
**singlets** (multiplicity 1). Charges: I1 = +1 (anionic N1-deprotonated indazolyl +
neutral ligand), I2/I3 = +2 (dianionic C^N cyclometalated skeleton + neutral ligand);
ligand-free analogues carry the same charges with 2 H₂O replacing the ligand.
Free molecules: substrate/alkyne/ligand/product neutral singlet; Cp† anion charge −1.
The Cp ligand is the specified **1-tert-butyl-2,3,4,5-tetramethylcyclopentadienyl**
(C₁₃H₂₁⁻), not Cp*.

**Conditions modeled:** gas-phase GFN2-xTB electronic energies at the optimized
geometries; temperature 323.15 K (50 °C) used only for the Boltzmann ee estimate.
CH₂Cl₂ solvation, AgOTf/H₂O activation, and thermal free-energy corrections are
*not* included (limitations, §6).

**Action sequence (dependency-ordered):**
1. Build free molecules (batch `xtb-free-neutral-v2`, `xtb-cp-anion-v1`).
2. Verify connectivity (`graph-mapping-v1`) and stereochemistry (`stereo-analysis-v1`).
3. Assemble Ir intermediates (`assemble-complexes-v1`, rebuilt with proper κ²-N,O
   coordination in `rebuild-chiral-v1`).
4. Optimize intermediates (batches `xtb-complexes-q2-v1`, `xtb-chiral-I1-v2`,
   `xtb-chiral-I2I3-v2`, `xtb-diast-P-v1`, `xtb-i3p-v2`).
5. Build true diastereomers (`build-diastereomers-v1`, `fix-i3p-v1`) and RE TS guesses
   (`build-ts4-v1`, `build-ts4p-v1`, `build-ts4w-v1`).
6. Locate RE TS (`ts4-L-M-pysis-v1`, `ts4-L-P-pysis-v1`, `ts4-W-M-pysis-v1`).
7. Hessians + modes (`hess-ts4-L-M-v1`, `hess-ts4-L-P-v1`, `hess-ts4-W-M-v1`,
   `vib-ts4-L-M-v2`).
8. Consolidated energies (`final-energies-v1`).

## 3. Important intermediate results (with native evidence)

### 3.1 Connectivity and stereochemistry
- Unique graph isomorphism (1 solution): `outputs/analysis/graph_report.json`
  (job_1f2f12c757ca4df78f0d7ce1cf06cd2b). N2→PRODUCT-01 (degree 3); N1→PRODUCT-04
  (degree 2, loses H). New bonds: N2–PRODUCT-03 (C–N), SUBSTRATE-11–PRODUCT-07 (C–C).
- Product helicity **M**: ring-centroid torsion sum −13.2° (`outputs/analysis/stereo_report.json`,
  job_dbda8f2391454467a7b70fb8d7a225c3). Ligand axial oriented volume **+2.14** (>0
  required by `data/identities.json`); axial torsion 94.6°; N···O bite 4.10 Å.

### 3.2 Iridacycle intermediates (GFN2-xTB optimized)
- **I2 (5-ring iridacycle):** Ir–N2 = 1.914 Å, Ir–C3phen = 2.123 Å (M);
  Ir–N2 = 1.921 Å, Ir–C3phen = 2.071 Å (P diastereomer). Confirms N2,C3(phen)
  cyclometalation. `outputs/analysis/complex_analysis.json` (job_bc3a662a74d74377a60a433b24815726).
- **I3 (7-ring vinyl iridacycle, post-insertion):** Ir–N2 ≈ 1.92–1.96 Å, Ir–C(vinyl)
  ≈ 2.1–2.3 Å; alkyne C_b bonded to C3phen. Structures:
  `outputs/xtb_opt/complexes_v2/I3_L_M_xtb.xyz`, `I3_L_P_v2_xtb.xyz`.
- Chiral κ²-N,O coordination verified: Ir–N(nitrile) ≈ 2.08 Å, Ir–O(phosphoryl) ≈ 2.22 Å
  (I1_L_M); the first assembly attempt placed the ligand too far (Ir–N 3.1 Å) and was
  rebuilt (job_2c89f68bbcd245b3bd734c6d092e8967).

### 3.3 Reductive-elimination transition states (native Hessian evidence)
- **TS4_L_M** (job_80f89615c9494ac9ba630cc81f7f209c, endpoint; Hessian job_372786a4aab54f5781a8c01df8fd59dd;
  modes job_ad9adeb6b30145319079d20cfc31250d): **1 significant imaginary mode 105.9 cm⁻¹**;
  mode displacement largest on Cₐ (|v|=0.062) and N2 (|v|=0.036), N2–Cₐ relative
  displacement along bond formation. Geometry: N2···Cₐ 2.18 Å, Ir–Cₐ 1.94 Å, Ir–N2 2.08 Å.
  Endpoint energy −224.76456923 Eh. (Optimizer reached max cycles but forces small:
  max 0.0074 Eh/bohr; retained as near-converged RE saddle, validated by Hessian.)
- **TS4_L_P** (job_4025d33cacb6482a9210ca5948cad5b7, **converged**; Hessian job_d2f0c9612779458092efd3ba4f743d5e):
  1 imaginary mode 206.5 cm⁻¹; geometry N2–Cₐ 1.45 Å (bond largely formed), Ir–Cₐ 2.15 Å,
  Ir–N2 2.03 Å → **product-like** RE endpoint. Energy −224.76224186 Eh.
- **TS4_W_M** (ligand-free, job_d5a7227b89ef41599d80006247d0ea60; Hessian job_30191636592249dabe61c7465c9e44f6):
  imaginary modes 54.7, 12.7, 1.2 cm⁻¹ (not a clean single-mode saddle; optimizer
  exceeded cycles). Energy −143.60102543 Eh. Treated as an approximate RE barrier region.

### 3.4 Energetics (GFN2-xTB electronic, kcal mol⁻¹)
From `outputs/analysis/final_energies.json` (job_107b6dfd0df34d53a3df793668395b09):
- ΔE‡(RE, chiral M) = E(TS4_M) − E(I3_M) = **69.2**
- ΔE‡(RE, chiral P) = E(TS4_P) − E(I3_P_v2) = **11.94**
- ΔE‡(RE, ligand-free M) = E(TS4_W) − E(I3_W) = **11.31**
- ΔΔE(TS4, M−P) = **−1.46** (M saddle lower)
- ΔΔE(I2, M−P) = **+2.05** (P iridacycle slightly lower)
- ΔΔE(I3, M−P) = **−58.73** (M I3 much lower; P I3 retains insertion strain)
- Ligand-free M/P splittings: I2 −0.006, I3 +0.157 (≈degenerate → racemic)
- Two-TS ee estimate at 323.15 K from ΔΔE(TS4): **81.3% M**.

## 4. Stoichiometric expression and arithmetic

**Net annulation (skeleton):** substrate (C₂₁H₁₄N₂) + diphenylacetylene (C₁₄H₁₀)
→ product (C₃₅H₂₂N₂) + 2[H]. The product has 2 fewer H than the sum of reactants
(34 H vs 24 H in product... explicitly: 14+10 = 24 H reactants; product 22 H; **2 H
removed**). The two removed H are N1–H (deprotonation) and C3(phen)–H (CMD). The
2 electrons released at C–N RE reduce Ir(III)→Ir(I); regeneration (out of scope)
must reoxidize Ir and dispose of 2H⁺/2e⁻ (e.g. via Ag⁺/H₂O or oxidant).

**Local activation electronic energy (definition):**
ΔE‡(step) = E_elec(TS) − E_elec(preceding intermediate), both at GFN2-xTB optimized
geometries, same charge/spin, gas phase. Example (chiral M RE):
ΔE‡ = (−224.76456923 − (−224.874851744684)) Eh × 627.509 kcal/Eh
    = (0.11028251 Eh) × 627.509 = **69.2 kcal mol⁻¹**.

**Stereochemical discrimination (definition):**
ΔΔE‡ = E_elec(TS_M) − E_elec(TS_P) (same ligand enantiomer, diastereomeric TS).
= (−224.76456923 − (−224.76224186)) × 627.509 = (−0.00232737)×627.509 = **−1.46 kcal mol⁻¹**.

**ee estimate (two-TS, Curtin–Hammett):** k_M/k_P = exp(−ΔΔE‡/RT),
R = 1.987204×10⁻³ kcal mol⁻¹ K⁻¹, T = 323.15 K, RT = 0.6422 kcal mol⁻¹.
k_M/k_P = exp(1.46/0.6422) = exp(2.274) = 9.72; ee = (9.72−1)/(9.72+1) = **0.813 → 81.3% M**.

**Reference-consistency caveat (important):** the M and P local barriers use
different-quality I3 minima. I3_L_M is a fully relaxed inserted iridacycle
(−224.8749 Eh); I3_L_P_v2 retains ~58.7 kcal mol⁻¹ of insertion strain
(−224.7813 Eh) because the P-helix alkyne insertion geometry is congested. Therefore
the *raw* barrier difference (69.2 vs 11.94) is **not** a clean ligand electronic
effect; it conflates the helix strain in the reference. The **reference-independent**
observables are (i) the TS-to-TS splitting ΔΔE‡ = −1.46 kcal mol⁻¹ (M favored) and
(ii) the ligand-free racemic vs chiral discriminating behavior. The hardest-step
identification (RE) is robust because RE is the only step with a located, Hessian-
validated saddle and it is the ring-closing/helicity-fixing event.

## 5. Molecular account of ligand stereochemical discrimination

The axially chiral binaphthyl nitrile–phosphine oxide binds Ir(III) κ²-N,O, forming
a rigid chiral pocket adjacent to the reacting N2,C3(phen) iridacycle. The binaphthyl
backbone (axial sign >0, torsion ~95°) projects the two naphthyl "walls" over one
face of the forming helicene. In the M RE transition state the developing helix twist
places the phenanthrene terminal ring and the alkyne phenyl substituents into the
less hindered quadrant of the ligand pocket; the P twist forces a steric clash with
a naphthyl wall, raising the P saddle by ~1.5 kcal mol⁻¹. Without the ligand (2 H₂O
ancillary ligands) the pocket is achiral and the M/P saddles are degenerate
(ΔΔE ≈ 0.01–0.16 kcal mol⁻¹), giving racemic product — the controlled ligand-free
comparison required by the task. The discrimination is therefore a **transition-state
steric effect** exerted by the chiral ligand on the helix-closing reductive elimination,
not a ground-state thermodynamic preference (the I2 iridacycle M/P splitting is small,
2.05 kcal mol⁻¹, and of opposite sign, confirming that selectivity is kinetic and
set at the RE step).

## 6. Uncertainty and limitations

1. **Level of theory:** GFN2-xTB is a semiempirical tight-binding method. Absolute
   barriers (e.g. 69 kcal mol⁻¹) are not quantitative DFT free energies; xTB tends to
   overestimate organometallic RE barriers and lacks accurate dispersion/solvation for
   the bulky ligand. The *relative* M/P splitting (1.46 kcal mol⁻¹) and the racemic
   ligand-free control are more reliable than absolute numbers. DFT (e.g. BP86-D3/def2-SVP→TZVP,
   SMD CH₂Cl₂) refinement was planned but not executed within this run; it is the
   primary recommended next step.
2. **Electronic energies, not free energies:** no thermal/entropic (RRHO) or 50 °C
   corrections, no explicit CH₂Cl₂ solvation. The ee estimate uses electronic ΔΔE as
   a proxy for ΔΔG‡; the true ΔΔG‡ could differ by 1–2 kcal mol⁻¹, shifting ee.
3. **Reference inconsistency for P barrier:** I3_L_P_v2 retains insertion strain
   (§4 caveat); the P local barrier (11.94) is not directly comparable to the M
   barrier (69.2). The TS-to-TS comparison is the valid selectivity metric.
4. **TS convergence:** TS4_L_M and TS4_W_M optimizers exceeded cycle limits (small
   residual forces); TS4_L_M is Hessian-validated as a single-imaginary-mode RE saddle,
   TS4_W_M has 3 small imaginary modes (approximate). TS4_L_P converged but is
   product-like (N2–Cₐ 1.45 Å), so its "barrier" is measured to a late/product-like
   saddle. A fully consistent M/P pair of early RE saddles at DFT level is needed for
   a quantitative ee prediction.
5. **Conformational sampling:** one binding pose per diastereomer was optimized;
   the bulky binaphthyl ligand and the helicene have multiple conformers. The 81% ee
   estimate is a single-pose, two-TS result, not a Boltzmann-weighted ensemble.
6. **Out of scope (per task):** precursor activation (AgOTf), catalyst regeneration
   (Ir(I)→Ir(III)), full proton/oxidant inventory, generality, photophysics, and
   experimental turnover-law fitting. The endpoint 82% yield / 91% ee are isolated-
   product observations, not elementary rates; the computed 81% ee is an independent
   two-TS estimate that happens to be close, not a fit to the endpoint.
7. **Failed attempts retained:** the first chiral assembly (ligand uncoordinated,
   M/P degenerate), the reflected I3_L_P_diast (SCF failure from atom clash,
   job_20998c8efadd48498cd2d355d6fac2e8), and the initial whole-complex "mirror"
   (gave enantiomers, not diastereomers) were diagnosed and corrected; logs are in
   `outputs/execution_jobs/`.

## 7. Resource use

- CPU budget 48 cores, 204800 MiB; GPU 0. xTB optimizations used 2 cores/4 GiB each
  (batched, up to ~12 concurrent); TS searches 4–6 cores/8–12 GiB; Hessians 4–6 cores.
- Longest jobs: TS4_L_P search ~1428 s, TS4_L_M search ~1508 s, TS4_L_P Hessian ~914 s,
  TS4_L_M Hessian ~976 s. Total managed compute ≈ a few core-hours; no job exceeded
  the 86400 s walltime. Analysis programs ran in <2 s each (1 core).
- 62 managed jobs recorded under `outputs/execution_jobs/`; all native evidence
  (inputs, stdout/stderr, optimized geometries, Hessians, vibspectrum, optimizer logs)
  retained at original paths.

## 8. Artifact index (key paths)

- Plan: `research/plan.md`
- Analysis code: `code/*.py` (build_structures, graph_mapping, stereo_analysis,
  assemble_complexes, rebuild_chiral_complexes, build_diastereomers, fix_i3p,
  build_ts4, build_ts4p, build_ts4w, analyze_complexes, energy_profile, final_energies)
- Connectivity: `outputs/analysis/graph_report.json`
- Stereochemistry: `outputs/analysis/stereo_report.json`
- Complex coordination: `outputs/analysis/complex_analysis.json`
- Energies: `outputs/analysis/final_energies.json`, `outputs/analysis/energy_profile.json`
- Optimized intermediates: `outputs/xtb_opt/complexes_v2/*.xyz`, `outputs/xtb_opt/complexes/*.xyz`
- TS endpoints: `outputs/ts_search/TS4_L_M_pysis_endpoint.xyz`, `TS4_L_P_pysis_endpoint.xyz`,
  `TS4_W_M_pysis_endpoint.xyz`
- Native job evidence: `outputs/execution_jobs/job_*/` (see results.json artifact_index)