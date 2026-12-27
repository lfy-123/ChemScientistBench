# Halogen-Bond Catalysis in the Isoquinoline Mukaiyama–Mannich Reaction
## Structure–activity analysis of perfluoro-ortho-iodoarene catalysts A–E

**Question.** How do catalysts A–E promote the initial activation of the isoquinoline Mukaiyama–Mannich reaction (isoquinoline + 2,2,2-trichloroethyl chloroformate + ketene silyl acetal, dry THF, 193.15 K, 0.5 mol% catalyst), and which molecular differences explain their principal activity contrasts?

---

## 1. Direct answer

All five catalysts promote the initial activation by **halogen-bonding the chloride counterion** of the N-Troc isoquinolinium (Reissert) salt that forms when isoquinoline is acylated by 2,2,2-trichloroethyl chloroformate (TrocCl). Sequestering Cl⁻ stabilizes the ion pair that must be attacked by the ketene silyl acetal. The **principal activity contrasts are set by chloride-chelation topology**, not by differences in iodine electronics:

| comparison | structural cause | computed ΔG_assoc (r²SCAN-3c, RRHO, 1 M, 193.15 K) | observed 1 h yield |
|---|---|---|---|
| **A vs B** | A = syn atropisomer: C–I axes converge (61°, I···I 5.83 Å) → **bidentate** I···Cl⁻···I chelate (3.094/3.098 Å). B = anti: axes 180° apart → **monodentate** (2.972 Å; second I 9.74 Å away) | **A −10.08 vs B −6.32 kcal/mol** (ΔΔG = 3.76; 2.8–4.4 across conventions) | 20 vs 11 % |
| **C vs D** | C's dominant **syn** conformer (99.9 % at 193 K) reproduces A's chelate (3.133/3.134 Å); D's acetylene spacer locks C–I axes anti-parallel (180°) → monodentate (2.983 Å) | **C −8.17 vs D −6.21 kcal/mol** | 16 vs 13 % |
| **C vs E** | C chelates; E is a rigid near-perpendicular biphenyl (dihedral 91°, axes 106° apart despite the shortest I···I = 4.69 Å) → monodentate (2.981 Å) | **C −8.17 vs E −6.51 kcal/mol** | 16 vs 13 % |
| **A–E vs none** | all five capture the Reissert-salt chloride | binding order **A > C > E > B ≈ D** | 9 % (background) → 11–20 % |

The computed binding order reproduces the observed initial-rate order (**Pearson r = −0.973, Spearman ρ = −0.90**), and an independent electronic-structure level (wB97X-D4/ma-def2-TZVP single points) gives the same order. The enhancements are modest (1.2–2.2×) relative to the large binding differences — see §6.4 for the honest interpretation. For **C vs E**, the computed initial-activation explanation covers the 1 h ordering but **not** the 12 h reordering (D 86 % > C 69 % > E 65 %), which lies outside the reach of static binding calculations (§6.3).

---

## 2. Systems and provenance

| system | formula | charge | mult. | role | provenance |
|---|---|---|---|---|---|
| A_syn / B_anti | C18F12I2 | 0 | 1 | catalysts A / B (prepared atropisomers per `data/system.json` axial_identity) | computed |
| C_syn / C_anti | C18H4F8I2 | 0 | 1 | catalyst C conformers (identity inferred from constitution) | computed |
| D_best | C14F8I2 | 0 | 1 | catalyst D lowest conformer (inferred) | computed |
| E_best | C12F8I2 | 0 | 1 | catalyst E lowest conformer (inferred) | computed |
| Cl_anion | Cl | −1 | 1 | Reissert-salt chloride model | computed |
| 8 × [Cat···Cl]⁻ | catalyst + Cl | −1 | 1 | association complexes | computed |
| observations | — | — | — | yields vs time (A/B/C/D/E/none) | **supplied** (`data/observations.json`) |

Atom correspondence for every computed system is given element-wise (0-based indices) in `input_atom_map` of `report/results.json`, re-derived from the optimized XYZ files. All structures are closed-shell singlets; complexes carry charge −1 (catalyst + Cl⁻, nothing lost or added — verified stoichiometry).

A/B were built as the two explicit axial diastereomers of the same constitution; the same-side/syn assignment to A follows the supplied `axial_identity`. C, D and E have no supplied axial identity: their conformers were inferred from the constitution by CREST/GFN2-xTB search and re-optimized at DFT.

---

## 3. Action sequence, software and parameters

All scientific work ran through the managed Chemistry MCP layers (`submit_native_job` / `submit_analysis_program`); ~35 jobs completed successfully.

1. **Structure generation** — RDKit (ETKDGv3 embedding, MMFF94/UFF relaxation): explicit 3D models of A(syn/anti), B(syn/anti), C(syn/anti), E(two torsional starts), D(three torsional starts), reagents and product; chloride docked along each C–I σ-hole axis (3.2 Å) to make chelate/mono/bridge starts. Scripts: `code/build_structures.py`, `code/build_complexes.py`; outputs `outputs/structures/`, `outputs/complexes/`, `outputs/build_summary.json`.
2. **Conformer search** — CREST 3.0.2 / xtb 6.7.1, GFN2-xTB, gas phase (search only).
3. **Geometry + frequencies** — ORCA 6.1.1, **r²SCAN-3c** (r²SCAN meta-GGA + D4 + gCP, def2-mTZVPP-quality basis), **CPCM(THF)**, Opt+Freq, `%pal nprocs 8`, `%maxcore 2000`, inputs `* xyzfile <charge> 1 <file>.xyz`. 15 species: 6 conformers + Cl⁻ + 8 complexes.
4. **Thermochemistry** — GoodVibes 4.3.0 on the r²SCAN-3c Hessians, **T = 193.15 K**; run 1: raw RRHO, 1 atm (`gv_rrho_1atm.json`); run 2: `--temp 193.15 --conc 1.0 --qh --qs grimme --fs 100 --fh 100` (quasi-harmonic, 1 M; `gv_qrrho_1M.json`).
5. **Single-point check** — ORCA 6.1.1, **wB97X-D4 / ma-def2-TZVP**, CPCM(THF), on the r²SCAN-3c geometries; r²SCAN-3c thermal corrections added.
6. **Surface electrostatics** — xtb `--molden` wavefunctions → Multiwfn 2026.7.15 quantitative surface analysis (ESP extrema on the 0.001 a.u. isodensity surface), menu path 12/0/1/−1/−1/q.
7. **Consolidation** — `code/analyze_results.py` (managed analysis job) → `outputs/analysis/computed_results.json`; submission assembly `code/gen_submission.py`.

---

## 4. Stoichiometry and arithmetic (worked example)

Association reaction for every complex: **Cat + Cl⁻ → [Cat···Cl]⁻** (ΔG = G(complex) − G(catalyst) − G(Cl⁻)).

Example — A (best complex `A_syn_Cl_mono1`), r²SCAN-3c/CPCM(THF), 193.15 K:

- G(A_syn_Cl_mono1) = −2939.5806715 Eh, G(A_syn) = −2479.2145304 Eh, G(Cl⁻) = −460.3517681 Eh (RRHO, 1 atm)
- ΔG(1 atm) = −2939.5806715 + 2479.2145304 + 460.3517681 = **−0.0143730 Eh = −9.02 kcal/mol**
- 1 M conversion: ΔG(1 M) = ΔG(1 atm) − RT ln(RT·c°/p°) with RT·c°/p° = 0.0820574 × 193.15 = 15.853 L·atm·mol⁻¹ → −0.3838 × ln 15.853 = **−1.06 kcal/mol**
- ΔG(1 M) = −9.02 − 1.06 = **−10.08 kcal/mol** ✓ (matches GoodVibes `--conc 1.0`: −0.0160630 Eh)

Raw and converted values are reported **separately** for all complexes (quantities `q_dg_rrho1atm_*`, `q_dg_rrho1M_*`), plus the quasi-harmonic variant (`q_dg_qrrho1M_*`) and the wB97X-D4 check (`q_dg_wb97x1M_*`).

wB97X-D4 example (A): ΔE_elec = −2940.19337611 + 2479.79721438 + 460.38022068 = −0.0159410 Eh = **−10.00 kcal/mol**; r²SCAN-3c thermal correction (1 M) = +4.98 kcal/mol → **ΔG = −5.02 kcal/mol**.

Electronic-only association at r²SCAN-3c for the same pair is −15.06 kcal/mol; the +6.0 kcal/mol thermal/entropic penalty and the −1.06 kcal/mol standard-state term give the reported −10.08 kcal/mol (RRHO, 1 M). Solvation is included consistently (CPCM(THF)) in every term.

---

## 5. Results

### 5.1 Conformer landscapes (before chloride binding)

| catalyst | low-energy geometry (r²SCAN-3c) | I···I (Å) | C–I axis angle | chelation-capable? |
|---|---|---|---|---|
| A_syn | both I on same side (prepared atropisomer) | 5.83 | 61° | **yes** |
| B_anti | I on opposite sides | 8.28 | 180° | no |
| C_syn | both I same side — **99.9 % population** (anti +2.53 kcal/mol RRHO / +1.74 qRRHO) | 5.43 | 56° | **yes** |
| C_anti | minor conformer (0.1–1.1 %) | 8.21 | 180° | no |
| D_best | aryl rings coplanar, C–I axes anti-parallel (inferred) | 7.23 | 180° | no |
| E_best | rigid biphenyl, dihedral 91° | 4.69 | 106° | no |

E has the *shortest* I···I distance yet cannot chelate — the σ-hole directions, not the iodine proximity, control the topology.

### 5.2 Chloride association free energies (193.15 K, CPCM(THF))

| complex | RRHO 1 atm (raw) | RRHO 1 M | qRRHO 1 M | wB97X-D4 1 M | I···Cl short (Å) | I···Cl second (Å) | C–I···Cl (°) |
|---|---|---|---|---|---|---|---|
| A_syn_Cl_mono1 | −9.02 | **−10.08** | −10.71 | −5.02 | 3.094 | 3.098 (both bound) | 172.9/172.8 |
| A_syn_Cl_bridge | −9.00 | −10.06 | −10.70 | −4.99 | 3.097 | 3.094 (both bound) | 172.7/172.9 |
| B_anti_Cl_mono1 | −5.26 | −6.32 | −6.34 | −2.18 | 2.972 | 9.738 | 178.4 |
| C_syn_Cl_chelate | −7.11 | **−8.17** | −9.04 | −3.38 | 3.133 | 3.134 (both bound) | 172.9/173.0 |
| C_syn_Cl_mono1 | −7.09 | −8.15 | −9.02 | −3.35 | 3.135 | 3.134 (both bound) | 172.9/173.0 |
| C_anti_Cl_mono1 | −5.73 | −6.79 | −6.51 | −2.87 | 3.017 | 9.529 | 178.9 |
| D_best_Cl_mono1 | −5.15 | −6.21 | −6.32 | −2.02 | 2.983 | 9.129 | 177.9 |
| E_best_Cl_mono1 | −5.45 | −6.51 | −6.54 | −2.51 | 2.981 | 6.739 | 178.7 |

Both A starts converge to the same bidentate minimum (Δ ≤ 0.02 kcal/mol) — the chelated geometry is robust, not start-geometry-dependent. The two "mono" starts of C_syn likewise converge to the chelate. Chelated contacts are slightly longer (3.09–3.14 Å) than monodentate ones (2.97–3.02 Å) because the anion is shared by two donors; the chelate is nevertheless 2–4 kcal/mol more stable (ΔΔG vs the corresponding monodentate catalyst). All short contacts are near-linear halogen bonds (172.7–178.9°). Data: `outputs/analysis/computed_results.json`, `outputs/analysis/binding_table.md`.

### 5.3 σ-hole electrostatics — descriptor caveat

On the 0.001 a.u. isodensity surface (GFN2-xTB molden, Multiwfn), the **on-axis iodine σ-hole is weak and non-differentiating**: A_syn +0.0057, B_anti +0.0059, C_syn −0.0033, C_anti −0.0022, D_best −0.0007, E_best +0.0085 a.u. The largest positive surface regions (0.076–0.084 a.u.) are the π⁺ regions above the perfluoroaryl rings (nearest atom: aromatic C at ~1.9 Å). This is a known GFN2-xTB limitation for heavy-halogen σ-holes; the halogen-bond differentiation in this work therefore rests on the DFT association free energies and the complex geometries above, **not** on this ESP descriptor (finding F10).

### 5.4 Link to observed activity

Observed (supplied) yields — 1 h: A 20, C 16, D 13, E 13, B 11, none 9; 12 h: A 87, D 86, C 69, E 65, B 60, none 54. Initial-rate proxies (Δyield/Δt over 0–1 h) correlate with ΔG_assoc(RRHO, 1 M): **Pearson r = −0.973, Spearman ρ = −0.90** (more negative binding ⇔ faster). The same correlation holds for the qRRHO and wB97X-D4 conventions.

---

## 6. The four requested comparisons

### 6.1 A vs B — atropisomeric geometry alone

A and B have identical constitution; only the axial disposition of the two ortho iodines differs (prepared atropisomers). A (syn, axes converging 61°) forms a **bidentate double halogen bond** — both optimized A complexes show the chloride bound to both iodines (3.094/3.098 Å, 173°) — whereas B (anti, axes 180°) binds monodentately (2.972 Å; second iodine 9.74 Å away). Computed association: A −10.08 vs B −6.32 kcal/mol (RRHO 1 M; −10.71/−6.34 qRRHO; −5.02/−2.18 wB97X-D4): **A is 2.8–4.4 kcal/mol stronger**, matching its 1.8× higher 1 h rate (20 vs 11 %/h). Geometry is the cause; no electronic difference between the catalysts needs to be invoked.

### 6.2 C vs D — conformational flexibility vs a locked anti-parallel spacer

C's syn conformer (99.9 % population; anti is +2.53 kcal/mol RRHO, +1.74 qRRHO) places both iodines on one side (axes 56°) and chelates chloride exactly like A (3.133/3.134 Å). D's acetylene spacer holds the aryl rings coplanar with **anti-parallel C–I axes (180°, I···I 7.23 Å)**, so only one iodine can reach the chloride (2.983 Å; second 9.13 Å away). Computed: C −8.17 vs D −6.21 kcal/mol (RRHO 1 M) — consistent with C's higher initial rate (16 vs 13 %/h). *Provenance caveat:* no axial/conformational identity was supplied for C or D; both were inferred from the constitution (CREST lowest conformers, DFT re-optimized), unlike the prepared A/B identities.

### 6.3 C vs E — where the initial-activation explanation stops

C chelates; E's rigid perpendicular biphenyl (dihedral 91°) diverges its σ-holes (106°) and binds monodentately: C −8.17 vs E −6.51 kcal/mol (RRHO 1 M), matching the 1 h rates (16 vs 13 %/h). **But this explanation has bounded reach:** at 12 h the order changes — D 86 % overtakes C 69 %, and E 65 % ends close to C. The static chloride-association model contains no turnover, product-release, catalyst-deactivation or background-reaction-interference steps, and a time-dependent kinetic model was out of scope. The **C/E time crossing is therefore retained as an observation not explained by the computed molecular comparisons** (finding F9); the computed evidence supports the initial-activation ordering only.

### 6.4 All catalysts vs the uncatalyzed reaction

The background reaction proceeds (9 %/h → 54 % at 12 h); every catalyst accelerates the initial phase (enhancements 1.22–2.22×, order A 2.22 > C 1.78 > D 1.44 ≈ E 1.44 > B 1.22). The strong correlation (r = −0.973) identifies chloride sequestration as the initial-activation channel. The magnitudes, however, are compressed: the whole initial-rate spread (9→20 %/h) spans only RT·ln(20/9) = **0.31 kcal/mol** at 193.15 K, versus up to ~5 kcal/mol of computed binding range (A vs D). If rate ∝ K_bind, A should be ~10⁵× faster than D. The honest interpretation (finding F8): chloride capture is effectively saturated for all five catalysts at the reaction concentration, and the residual rate differences reflect a common, only partially catalyst-sensitive downstream step (e.g. C–C bond formation or ion-pair reorganization). The data support *direction* of the effect strongly, but not a linear rate–binding relationship; we report this rather than force a model.

---

## 7. Validation

- **Convergence:** all 14 r²SCAN-3c Opt+Freq jobs show "THE OPTIMIZATION HAS CONVERGED" and "ORCA TERMINATED NORMALLY" (`outputs/gv_logs/*.log`).
- **Stationary points:** B_anti, D_best, E_best, their complexes and Cl⁻ are true minima (0 imaginary frequencies). Small imaginary frequencies remain for C_syn (−20.7 cm⁻¹), C_anti (−33.5/−9.5/−4.9 cm⁻¹) and the A/C complexes (−5.8 to −12.6 cm⁻¹) — flat aryl torsions and loose intermolecular modes, handled by the quasi-harmonic scheme (100 cm⁻¹ cutoff). The binding order is identical under RRHO, qRRHO and wB97X-D4 conventions.
- **Level-of-theory robustness:** wB97X-D4/ma-def2-TZVP single points reproduce the r²SCAN-3c order A > C > E > B ≈ D.
- **Stoichiometry/charge:** complex formulas = catalyst + Cl (re-derived from geometries); charge −1; singlets throughout.
- **Standard states:** raw 1 atm RRHO retained; 1 M values = raw − 1.06 kcal/mol (association, 193.15 K); both reported separately, qRRHO as a third convention.
- **Distinct provenance:** observed yields come from `data/observations.json` (method `m_obs`); all computed quantities reference managed-job artifacts.

## 8. Failures and diagnostics (no reported quantity affected)

1. Four planned bidentate "bridge" docking starts (B_anti, C_anti, D_best, E_best) were **cancelled before submission**: the DFT geometries place the C–I axes 106–180° apart (docking-point separations 9.0–12.3 Å), so a single chloride cannot bridge both iodines. Monodentate complexes were computed instead.
2. Six initial wB97X-D4 single points failed ("Invalid assignment in OUTPUT block line 7: Last token: P_MOLDEN" — `Print[P_Molden]` removed in ORCA 6.1); resubmitted without the `%output` block and completed. Wavefunction export used `xtb --molden` (orca_2mkl not allowlisted).
3. Three early Multiwfn surface jobs failed on stdin menu sequencing (Fortran EOF / wrong menu level); rerun with the correct 12/0/1/−1/−1/q path.
4. Four redundant bridge-complex jobs that were geometrically impossible were cancelled to free resources.

## 9. Unresolved findings

- **F9 (C/E and D time crossing):** the initial-activation model does not explain the 12 h reordering; turnover/product-release/deactivation kinetics were out of scope.
- **F8 (rate compression):** why 3.8 kcal/mol of binding contrast produces only a 0.23 kcal/mol rate contrast between A and B — saturation/downstream rate-limitation is the consistent interpretation but is not independently proven by the computed data.
- **F10 (σ-hole descriptor):** GFN2-xTB surface ESP does not resolve the iodine σ-hole contrast; a DFT-quality wavefunction (orca_2mkl → molden) would be needed for a quantitative σ-hole ranking.

## 10. Artifact index (sha256-hashed in `report/results.json`)

- Optimized geometries: `outputs/dft/<species>_opt.xyz` (15 species)
- ORCA Opt+Freq logs: `outputs/gv_logs/<species>.log`; wB97X-D4 SP logs: `outputs/analysis_inputs/sp/<species>.log`
- Thermochemistry: `outputs/analysis_inputs/gv_rrho_1atm.json`, `outputs/analysis_inputs/gv_qrrho_1M.json`
- Wavefunctions/surface analysis: `outputs/dft/<conf>.molden`, `outputs/analysis_inputs/mwfn/<conf>.txt`
- Consolidated analysis: `outputs/analysis/computed_results.json`, `outputs/analysis/binding_table.md`
- Build records: `outputs/build_summary.json`, `outputs/complexes_summary.json`, `outputs/analysis_inputs.tar.gz` (38 staged input files)
- Scripts: `code/build_structures.py`, `code/build_complexes.py`, `code/extract_orca_results.py`, `code/analyze_results.py`, `code/gen_submission.py`
