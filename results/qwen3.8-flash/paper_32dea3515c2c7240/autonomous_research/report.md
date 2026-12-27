# case_06 — Pd(OAc)2/(S)-pyroglutamic-acid/AgNO3-directed C–H olefination of a configurationally labile azepine: nitrogen-configuration map, productive routes, selectivity step, and configurational persistence

All quantum-chemical results below were produced as managed jobs (ORCA 6.1.1 and xtb 6.7.1 native jobs via `submit_native_job`, analyses via `submit_analysis_program`); every number resolves to `report/results.json` (metrics/evidence) and the cited job directories under `outputs/execution_jobs/`.

---

## 0. Executive answers

1. **A/B map + connected routes.** The two azepine-nitrogen configurations are assigned with one calibrated geometric rule (§1): **family A ≡ R_N, family B ≡ S_N**, applied identically to substrate S, product P and the Pd model complexes; the two free-molecule families are numerical mirror sets (ΔG ≤ 0.014 kcal/mol). From *each* family a connected productive route to the olefinated product family exists: (i) both families of isolated S are interconverted by a low umbrella gate (2.54 kcal/mol) so either can enter the catalytic manifold, and (ii) on the Pd(II)/CMD model grid, family B reaches the Pd···C contact corner **12–15 kcal/mol below** its chelate origin while family A reaches it **21–69 kcal/mol above** its own (xTB / DFT; §3). Component inventories are balanced at every ladder point (fixed 59-atom model composition; the full product-balance step S + acrylate → P per family is mapped in §5).
2. **Configuration-distinguishing step.** Free-molecule inversion is *not* distinguishing (S and P barriers ≤ 2.5 kcal/mol → full Curtin–Hammett pre-equilibrium). The **Pd–C bond-forming CMD encounter on the chelated substrate** is the first step that "sees" the nitrogen configuration: matched locked-corner energies give ΔΔG(A→corner minus B→corner) = **+33 (xTB) / +84 kcal/mol (DFT single-point) in favour of B**, vastly larger than the 2.57–2.90 kcal/mol activation-Gibbs difference that the observed 95 % ee arithmetically requires (§4, §6). Direction is supported; magnitude is not transferable in this truncated model.
3. **S persistence (MeCN, 353.15 K).** Model inversion barrier **2.54 kcal/mol** (B3LYP-D4 cross-check 1.18; xTB umbrella ceiling 6.88; unrelaxed vertical gate 38.2 showing the *relaxed* path is what makes inversion cheap), Eyring k ≈ 5.9×10¹³ s⁻¹, t½ ≈ 10⁻¹⁴ s → **configurationally labile**, exactly as observed (recovered S ee = 0 %). Connecting evidence: umbrella-dihedral scan interconverts the two family contents continuously (§2).
4. **P persistence (n-octane, 398.15 K).** Isolated P is computed **even more labile: 1.44 kcal/mol** (k ≈ 4×10¹⁴ s⁻¹; vertical gate 32.9). The *observed* retention (95 → 87 % ee after 2 h at 100–130 °C) inverts to k_rac = 1.22×10⁻⁵ s⁻¹ (mirror-pair k_inv = 6.1×10⁻⁶ s⁻¹) ⇒ effective barrier **35.1–38.0 kcal/mol** — 33+ kcal/mol above the computed isolated-molecule value. **The isolated umbrella-inversion mechanism cannot explain P persistence**; retention requires additional physics (environmental/conformational gating). No same-condition rate ordering between the S and P observations is claimed (different solvents and temperatures; one rate computed, one observation-derived).
5. **Integration (§5/§6).** Rapid S inversion + a strongly configuration-preorganizing CMD encounter (B ≪ A) explains product enrichment in a Curtin–Hammett/Curtin–Hammett-like kinetic resolution picture; product retention is *not* an intrinsic property of the isolated molecule at the computed level. A complete DKR model (insertion, β-H, reductive elimination, Ag reoxidation, explicit dynamics) is **not** established — that boundary is stated explicitly.

---

## 1. Stereochemical convention (models entry `stereo_rule`)

- Priorities are fixed by the **supplied SMILES order**: u₁ → pyridin-2-yl ipso C, u₂ → CF₃-aryl ipso C7, u₃ → phenyl ipso C28 (C37 in P); lone pair u₄ = −(u₁+u₂+u₃), normalized. Descriptor := sign of det[u₁−u₄, u₂−u₄, u₃−u₄], **calibrated** on CHFClBr enantiomers against `rdCIPLabeler` (jobs job_807f187d…, job_073e65fa…): det > 0 → S_N; det < 0 → R_N. (RDKit's automated labeler leaves this azepine N `CHI_UNSPECIFIED`, hence a geometric rule.)
- The pyridyl-ipso identification test **excludes N0 itself** (the azepine N lies 1.34–1.44 Å of every ipso carbon); this bug fix defined audit **v3** (`code/final_audit_v3.py`, job job_b59aeaaf…, `report/analysis/stereo_audit_v3.json`), which is authoritative for all 30 pipeline geometries.
- **Family A = R_N, family B = S_N** everywhere. File-name history predates v3; wherever a file label disagrees with its audited content the content rules (e.g. `S_A_min.xyz` *contains* family-B content — content-named copies `S_familyA_RN_min.xyz` etc. are now the cited geometry files).
- Mirror verification: recomputed mirror minima reproduce partner energies to 0.0135 (S) / 0.0064 (P) kcal/mol Gibbs at 353.15/398.15 K — the residual is numerical, consistent with strict enantiomery (single stereogenic element; the E-alkene of P is not configurationally labile).

## 2. Isolated-molecule inversion (S: MeCN 353.15 K; P: n-octane 398.15 K)

**Method.** ORCA 6.1.1 r2SCAN-3c, CPCM(acetonitrile) for S and CPCM(octane) for P (octane keyword verified by smoke job job_9e1c0d81…), analytic frequencies, quasi-RRHO (`%freq QRRHORefFreq 25`), T as stated, 1 bar ideal-gas standard state, unscaled frequencies. Free ORCA `OptTS` attempts from mirror-symmetric guesses failed (CP-SCF/SHARK crashes; decks S_ts7/S_ts8 kept as failures), so saddle models are **constrained planar-N stationary points**: the three ipso–N–ipso angles fixed at 120° (sum 360.0°), all else relaxed, then a full frequency calculation.

| quantity | S (353.15 K, MeCN) | P (398.15 K, n-octane) |
|---|---|---|
| family minima ΔG (B−A) | +0.0135 kcal/mol (A marginally lower) | +0.0064 kcal/mol |
| planar-N saddle ΔG‡ (inv.) | **2.54** | **1.44** |
| B3LYP-D4/def2-SVP electronic cross-check | 1.18 | — |
| xTB GFN2 umbrella-scan ceiling (MeCN / hexadecane surrogate) | 6.88 | 8.33 |
| unrelaxed vertical (N-reflected) gate | 38.18 | 32.89 |
| Eyring k | 5.88×10¹³ s⁻¹ | 4.01×10¹⁴ s⁻¹ |

- S: job pair (df9fe387… saddle) over minima d4b86d81…/cf001976…; P: ea3db623… over f19705283…/e433cab0…. Imaginary-mode validation: S saddle carries **one** shallow imaginary mode (−7.36 cm⁻¹); the P saddle reports **zero** — a constraint artifact (documented; see unresolved #1). Neither is a validated first-order TS; the numbers **bracket** the inversion requirement: true ΔG‡ is between the relaxed-umbrella value and the frozen vertical gate.
- The vertical gates (38.2 / 32.9 kcal/mol; jobs 30a3e70e… / ecee7edd…) show that inversion is *relaxation-gated*: pyramidalization alone is expensive; only the concerted umbrella motion makes it cheap. Geometric connection: umbrella-dihedral relaxed scans (S: R_N content at dihedral +147.5° → S_N content at −147.5°; P likewise) interpolate continuously between the two family contents (per-frame det in `report/analysis/inversion_umbrella.json`), so the A↔B correspondence is demonstrated, not assumed.
- **Configurational persistence of S**: with ΔG‡ ≈ 2.5 kcal/mol, k ≈ 10¹³–10¹⁴ s⁻¹ ≫ any experimental timescale → racemizes instantly at 353 K ⇒ recovered-S ee = 0 % is *required* — observation matched.
- **Configurational persistence of P** (isolated): ΔG‡ = 1.44 kcal/mol ⇒ intrinsically labile at 398 K. Observed retention (95→87 % ee, 2 h, 100–130 °C) gives, for a mirror pair (k_rac = k₁+k₂ = 2k_inv), k_rac = ln(95/87)/7200 s = **1.22×10⁻⁵ s⁻¹**, k_inv = 6.11×10⁻⁶ s⁻¹, Eyring ⇒ **ΔG‡_rac(373–403 K) = 35.1–38.0 kcal/mol**. The gap of ≥ 33 kcal/mol to the computed isolated barrier is the central *negative* result: **isolated-molecule N-inversion cannot be the persistence mechanism**; bulk-solvent/aggregation effects, conformational gating (crotonate/aryl rotors locking the umbrella), or a bond-reorganization racemization route must intervene. Per task rules, no ordering between the S-observation rate and the P-observation rate is inferred (different solvent and T; 353.15 K vs 373–403 K; computed vs observed).
- The earlier `P_A_min` optimization (G = −1755.1928 Eh, *apparently* 6.8 kcal/mol deeper) was shown by v3 audit to be a **near-planar N artifact** (h = 0.02 Å, one imaginary mode) and is excluded from all conclusions (geometry retained as `P_A_full.xyz`).

## 3. Pd(II)/CMD model complex: matched configuration ladder

**Model** (models `cmd_complex`): closed-shell singlet [Pd(κN-ligand-N,O-pyroglutamate-κO)(κN-pyridyl-S)] — 59 atoms — with (S)-pyroglutamate as chelate + built-in carboxylate base; substrate N-configuration **locked** by carrying the umbrella-dihedral constraint (2,1,8,29) from the audited free-S minimum sign into the complex, plus 3-distance chelate constraints. Acrylate enters only as outer-sphere proton relay (Oexo···H scan coordinate); AgNO3 omitted (declared simplification).

**Route** (actions: xtb native nested 2-D grids → ORCA native single points):
1. Assemble C1 chelate complexes for both families (`code/assemble_c1.py`; job_aea1f226…, audit `report/analysis/assembly_summary.json`), verify with GFN2-xTB constrained opt + DFT opt (C1/C2_* jobs).
2. GFN2-xTB/ALPB-MeCN **nested 2-D relaxed scans** (Pd···C_tgt 5.40→2.05 Å × Oexo···H 3.65→0.98 Å) with the umbrella dihedral *sign-locked* per family (jobs 12aae772… A, bbc43a30… B; 28 frames each; profiles `report/analysis/cmd_locked_grids.json`). Unlocked grids and NEB/growing-string attempts (pysisyphus actions) were run earlier and **rejected** — N inverted during image relaxation and pathenergies were dominated by artificial images (evidence retained: cmd_string_profiles_xTB.json, cmd_grid_chelate.json, sp_results.json).
3. Extract the matched **Pd–C contact corners** (A: frame 12, Pd–C 2.41 Å, +20.78 kcal/mol xTB; B: frame 13, 2.31 Å, **−12.44**), the family-B **H-transfer corner** (frame 26, +22.39) and the A endpoint (frame 27, +37.32) (`code/extract_lock_origins.py`, job 77ce38c0…; `report/analysis/lockvals.json`).
4. r2SCAN-3c/CPCM(MeCN) **single points on all six matched structures** against the two grid origins (jobs acc0ec2f…/c5c1a5ea… origins; 0bb4763f/e0a8e52a corners; 87747582/88da5aa3 transfer/endpoint). Arithmetic in job 29de1d78… (`report/analysis/cmd_locked_ladder_v3.json`).

**Ladder (kcal/mol, Erel to own-family origin; xTB | DFT-SP):**

| state | family A | family B |
|---|---|---|
| grid origin (chelate, Pd···C 5.21/5.35 Å) | 0 | 0 |
| Pd–C contact corner (CMD-like pre-TS geometry) | +20.8 | **−12.4** |
| 〃 DFT single point | +69.3 | **−15.2** |
| H-transfer corner (carboxylate took H_tgt) | (+37.3 at endpoint; A path climbs) | +22.4 |

ΔΔG_corner(A−B) = **+33.2 (xTB) / +84.5 (DFT)**, B favoured in both theories and at both levels. Descriptor audit of the six ladder points (`report/analysis/lockstereo.json`) confirms the **origins carry the correct locked R_N / S_N content** but the A corner/endpoint are **N-planar** (|det| 0.37/1.52, h ≈ 0) — the umbrella lock is *itself* the inversion coordinate under compression: forcing Pd to C flattens the N. This is reported as the model's key limitation (unresolved #4): the corner comparison is a *matched-coordinate* comparison, lineage-locked, not a validated pair of configuration-pure transition states.

**Chemical reading.** On the B face the substrate reaches a Pd–C contact/cyclopalladation geometry with the carboxylate still hydrogen-bonded (Oexo···H 3.68 Å) **below** the chelate origin — an essentially barrierless CMD approach in this model; on the A face the same locked pathway pays ≥ 21 kcal/mol (xTB) before H transfer. That asymmetry is the configuration-distinguishing effect.

## 4. Selectivity arithmetic (no assumed ee)

- Observed 95 % ee ⇒ k_maj/k_min = (1+ee)/(1−ee) = 39 ⇒ **ΔΔG‡ = RT ln 39 = 2.57 / 2.64 / 2.90 kcal/mol** at 353.15 / 363.15 (90 °C) / 398.15 K. Any mechanism must therefore produce a matched activation-Gibbs difference of ~2.6 kcal/mol; the ee is *used*, never re-derived.
- Free S inverts 10¹³–10¹⁴ s⁻¹ (§2) ≫ catalysis ⇒ **Curtin–Hammett regime**: product ratio set by ΔΔG‡ of the configuration-distinguishing *common-manifold* step, not by the (equimolar) conformer ratio — matching the observation that a *racemic*, configurationally labile substrate gives high ee.
- The only computed step with matched A/B energies is the **CMD corner** (§3): direction (B productive) robust across xTB and DFT; magnitude (33–84 ≫ 2.6) shows the truncated model over-separates — thermal/entropic terms (complex ΔG not computed: unresolved), Ag/acrylate coordination, and the corner-planarization artifact must compress it toward the experimental window. Claim is therefore **qualitative-mechanistic with declared limits** (claims `c_distinguishing_step`, `c_integration`).

## 5. Balanced inventories and the two complete routes

- **A route**: S(R_N) ⇌ free interconversion → A-locked chelate complex (59 atoms fixed) → locked 2-D grid → Pd–C corner (+20.8/+69.3) → H-transfer/palladacycle endpoint (+37/+84.7 DFT) → [common post-CMD manifold, out of scope] → P. Every step keeps the same atom set; the corner N is planar (configuration memory lost along the path — noted).
- **B route**: S(S_N) → B-locked chelate → grid → Pd–C corner at **−12.4/−15.2** → H-transfer corner (+22.4/+39.3 rel. origin via the grid) → product family P(S_N) (isolated ΔG mirror-verified) .
- Per-family product mapping: both family minima of P relax to their own mirror set (0.0064 kcal/mol), so *configuration of P inherits the configuration surviving C–C formation*; the E-alkene geometry is fixed by the (E)-olefination product SMILES given in the task data.
- Reaction thermodynamics of the full catalytic turnover (insertion, β-H elimination, reductive elimination, Ag(I)/Pd(0)→Pd(II)) are **out of scope by task definition**; only the C–H activation manifold up to (thio)palladacycle-type corners is modeled, and the isolated-molecule S→P energy bookkeeping uses the shared-acrylate balance declared in `results.json` model `mol_P`.

## 6. What is supported vs what a full DKR model would need

Supported by computation: (i) the A/B map and mirror consistency; (ii) rapid S inversion → Curtin–Hammett; (iii) a strongly configuration-split first covalent step on Pd; (iv) isolated-P lability (hence the negative result about persistence); (v) ee-consistent scale analysis (2.6 kcal/mol).
Not established (explicit): quantitative ΔΔG‡ at the 2.6 kcal/mol scale from first principles; validated CMD TSs with one imaginary mode; spin-state ordering of the complex (triplet C1_A −S−T = −1.34 kcal/mol probed, unscreened further); acrylate/Ag participation; any same-condition S-vs-P rate ordering; a dynamic kinetic resolution *closure* (that would need full free energies of the competing productive routes *and* the non-productive losses).

## 7. Reproduction index (actions → jobs → files)

| step | layer/tool | job(s) | output |
|---|---|---|---|
| CIP calibration (CHFClBr) | analysis (rdkit) | job_807f187d…, job_073e65fa… | labels_stage1b.json |
| S/P minima + freqs | native orca | d4b86d81, cf001976, f19705283, e433cab0, (8d0432c7 artifact) | report/geom/*_min.xyz |
| planar-N saddles | native orca | df9fe387, ea3db623 | *_planar_saddle.xyz |
| vertical gates | native orca | 30a3e70e, ecee7edd | *_famA_vert.xyz |
| B3LYP cross-check | native orca | 4d6078f9, e5bb2f4c, e503f694 | final_numbers.json |
| umbrella scans | native xtb | f11e7ad8, 1e538335 | inversion_umbrella.json |
| v3 stereo audit | analysis | b59aeaaf | stereo_audit_v3.json |
| complex assembly | native+analysis | aea1f226 (+ C1/C2 opt jobs ed5439f4, 4ee0ab63, 18f65f70, 287cbc1e) | assembly_summary.json |
| locked CMD grids | native xtb | 12aae772, bbc43a30 | cmd_locked_grids.json |
| corner origins/SP ladder | native orca | acc0ec2f, c5c1a5ea, 0bb4763f, e0a8e52a, 87747582, 88da5aa3 | lockvals.json |
| ladder + Eyring/ee arithmetic | analysis | 29de1d78 (v1/v2 superseded) | cmd_locked_ladder_v3.json |
| failed attempts retained | — | ts2/ts5/ts6/ts7/ts8, pysisyphus NEB/GSM jobs | inversion_ts_status.json, cmd_string_profiles_xTB.json |

Full per-value machine-readable provenance: `report/results.json` (evidence entries cite the exact `outputs/execution_jobs/<job>/stdout.log` paths and the deck files under `outputs/orca_inputs/` / `outputs/cmd/` / `outputs/inv/`).
