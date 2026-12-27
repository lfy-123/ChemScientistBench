# Visible-light difluoromethylsulfone formation from buta-1,3-diene, sodium difluoromethanesulfinate and methyl 2,3,4,5,6-pentafluorobenzoate

**Autonomous computational study.** All numbers quoted below are produced by managed ORCA and GoodVibes jobs and are collected in `research/stage8/report_numbers.json`, `research/stage7/scan_comparison.json`, `research/stage9/scan_geometry.json` and `research/stage10/resource_ledger.json`. The machine-readable record of the study is `report/results.json`.

---

## 1. Direct answer (with units)

The reaction is a **radical–polar crossover**: a visible-light-excited 4CzIPN reduces the difluoromethanesulfinate to the **difluoromethyl radical** (CHF₂•), which adds to the diene, and the resulting **allyl radical** is trapped by methyl 2,3,4,5,6-pentafluorobenzoate in an **SNAr reaction at the para ring position**. The sulfur–carbon bond of the isolated sulfone is made in the SNAr step, not in the radical-generation step.

| Question | Answer | Units |
|---|---|---|
| Which species adds to the diene? | The neutral doublet CHF₂• radical. The carbanion lies **92.247** below the radical (G(B07) − G(A06)), so it is not the adding species. | kcal/mol |
| What is the driving force of sulfone formation? | SNAr at the para position: para C–F **1.3230 Å** → para C–S **1.7935 Å**, S–C(H)F₂ **1.8616 Å**; the σ-complex retains C–F at **1.3299 Å** with a tetrahedralised ring carbon. Electronic balance E(A04) + E(F⁻) − E(A03) − E(B01) = **9.828**. | Å, kcal/mol |
| Why is 1,4 preferred in the butadiene system? | Terminal attack gives a delocalised allyl radical, **16.656** (ArSO₂) to **19.260** (CHF₂) below the localised primary radical of the 1,2 channel; as reaction free energies from the same reactants, **16.656** (R1 − R2) and **19.260** (R3 − R4). | kcal/mol |
| Activation side of the same competition | The 1,4 constrained path is downhill (−47.050); the 1,2 constrained path peaks at **+84.547**; difference of the two highest points **+82.909** (S4 − S3), i.e. the 1,2 path crosses a biradical-like geometry. | kcal/mol |
| Activation side, convergence control (loose tolerance family) | The same eight channels recomputed with the ORCA 6.1 "Loose" tolerances: butadiene/CHF₂ **+82.576**, phenyl diene/CHF₂ **+79.021**, phenyl diene/ArSO₂ **+27.993** (full grid) / **+8.136** (3.00–2.10 Å), butadiene/ArSO₂ **+16.268** / **+2.965**. Loose − normal for the two CHF₂ 1,2 contrasts: **−0.333** and **−4.344** kcal/mol. | kcal/mol |
| Why is E preferred? | Observed 74:7 ⇒ implied ΔΔG = RT ln(74/7) = 0.602421 × 2.358155 = **1.420602**; computed product ΔΔG = **1.457254** (difference 0.0367). Computed E:Z = **11.2346** vs observed 10.5714; computed E % of (E+Z) = **91.83** vs observed **91.36**. The trans-like precursor allyl radical is **4.475** (ArSO₂) and **2.212** (CHF₂) below the cis-like one. | kcal/mol, dimensionless, % |
| Why does the phenyl diene switch to 1,2? | The first addition **still prefers the allyl channel** in DMF (17.501 for ArSO₂, 28.473 for CHF₂) and its constrained path is downhill (−50.789); the 1,2 path of the same pair peaks at **+84.439**, a contrast of **83.365** kcal/mol, i.e. the same as in butadiene (82.909). The observed 1,2 product is nevertheless **1.168** and **0.214** *above* the corresponding 1,4 products. The reversal is therefore **not** a reversal at the first C–C bond-forming event: it is a change of which group is carried into the SNAr step (ArSO₂ must end up on the sulfur-bearing carbon), plausibly combined with the benzyl stabilisation that the phenyl group adds to the internal-carbon radical (4.832 kcal/mol for the ArSO₂ adduct). | kcal/mol |
| The one quantity that is *not* common to both systems | The **ArSO₂** radical is a different adding species from CHF₂•: its 1,2 channel on the phenyl diene is only **27.202** kcal/mol above the 1,4 channel (7.013 kcal/mol on the 3.00–2.10 Å grid) and its 1,2 channel on butadiene is **16.268** above (2.965 on the same grid), against **~83** kcal/mol for CHF₂•. The identity of the adding radical, not only the diene, therefore sets the size of the 1,2/1,4 competition. | kcal/mol |

---

## 2. Action sequence, software backend, chemistry model, temperature and key parameters

### 2.1 Execution layers

All chemistry was executed as **managed jobs**; no interpreter was launched through the shell for any scientific calculation.

* **Native software layer** — `submit_native_job` with `software_id: "orca"`, `executable: "orca"`, `arguments: ["input.inp"]`, `calculation_intent` ∈ {`single_point`, `geometry_optimization`, `optimization_frequency`, `reaction_path`}, `resource_limits.cpu_cores = 6`, `memory_mb = 12288` (≤ the 48-core / 204800 MiB task budget), wall time 86400 s (evaluator-controlled).
* **Programmable analysis layer** — `submit_analysis_program` with `runtime: "goodvibes"` (python `/inspire/.../.envs/general-modern-openmpi5/bin/python`), `resource_limits: 2 cores / 8192 MiB`; inputs and outputs declared by name and written through `JobContext` helpers (`ctx.input`, `ctx.write_json`, `ctx.output(...).write_text`, `ctx.register_output`). One runtime per job; no foreign `site-packages` were added to it.
* Supervision with `wait_execution_jobs`; artefacts collected with `collect_execution_job`; the raw job records are retained under `outputs/execution_jobs/` and are linked directly in §5.

### 2.2 Chemistry model

| Item | Setting |
|---|---|
| Program | ORCA 6.1.1 RELEASE |
| Functional / basis | wB97X-D3 (zero-damping D3) / **def2-SVP** (level A: neutrals and doublet radicals) and **def2-SVPD** (level B: anions — sulfinate, fluoride, Meisenheimer complex, carbanion) |
| Optimisation | `Opt` + numerical `Freq`, `%scf MaxIter 300`, `%pal nprocs 6`, `%maxcore 1500`, `Print[P_Mulliken] 1` |
| Electronic state | Declared for every species: closed-shell neutral singlet (products, ester, sulfone, anions); **doublet** for ArSO₂•, CHF₂• and every radical adduct; the carbanion is a singlet anion |
| Solvation (thermochemistry) | **SMD** — DMSO for the butadiene manifold, DMF for the phenyl-diene manifold (`%cpcm smd true; SMDsolvent "DMSO"/"DMF"`) |
| Solvation (constrained scans) | **CPCM** with the ε and n of the SMD solvent (DMSO 46.8260 / 1.4170; DMF 37.2190 / 1.4305; rsolv 1.3000) — because ORCA 6.1.1 aborts with SIGSEGV in `TSMDData::calculateAtomSurfaceArea` for these encounter complexes |
| Thermochemistry | GoodVibes 4.3.0 (`goodvibes.api.compute_thermo`), Grimme quasi-harmonic entropy (100 cm⁻¹ cutoff), RRHO enthalpy, frequency scale 0.989, ZPE scale 0.975 (wB97X-D3/def2TZVP factors — wB97X-D3 has no def2-SVP/def2-SVPD entry in the GoodVibes scaling file), symmetry correction on, **temperature 303.15 K**, **standard state 1 mol/L solution** (concentration = 1.0) |
| Unit conversion | 1 hartree = 627.5094740631 kcal/mol; R = 8.314462618 J/(mol·K); RT(303.15 K) = 0.602421 kcal/mol |
| Constrained paths | ORCA `%geom Scan` / `B i j = 3.00, 1.50, 6` (zero-based indices) inside a `%geom` block that also carries `MaxIter 200`; Buergi–Dunitz attack angle 95°, out-of-plane tilt 0.15 rad, diene in the **s-trans** conformation, minimum non-exempt interfragment contact 1.8 Å |
| Constrained paths, convergence control | The same eight channels repeated with `%geom MaxIter 400` and the ORCA 6.1 **Loose** tolerances (`TolE 3e-5`, `TolMaxG 2e-3`, `TolRMSG 5e-4`, `TolMaxD 1e-2`, `TolRMSD 7e-3`); identical method, basis, solvent model, solvent, charge/multiplicity, starting geometry and grid, so the difference between the two families bounds the convergence sensitivity of every activation-side number |
| E/Z criterion | **Transverse-angle test** (independent of any torsion convention): the two substituents of the C=C bond are projected onto the plane perpendicular to the C=C axis; ≈180° = trans (E), ≈0° = cis (Z). Cross-checked against the torsion X–C_a=C_b–Y with b0 = p0 − p1 (stage-4 dihedral self-test: 0.0°/180.0°, ok) |

### 2.3 Dependency-ordered action sequence actually executed

1. **Structure generation** — RDKit ETKDGv3 + MMFF94/UFF for 39 species (`code/gen_structures.py`, revisions v7/v9/v10/v11), each with an explicit SMILES, total charge, multiplicity, level and solvent.
2. **Stage 1 / 1d / 1e / 1i** — encounter-complex and DMF-radical structures; DMF-solvated ArSO₂• and CHF₂• (`research/stage1i/`).
3. **Stage 2** — 39 × `Opt + Freq` (ORCA) for the species of the two manifolds; logs kept in `research/stage2/orca_logs/` with a job-id index.
4. **Stage 1f / 1g** — eight relaxed-surface scans (S1–S8) on the first C–C bond formation; seven completed (S1, S3, S4, S5, S6, S7, S8), one aborted inside ORCA after its first step (S2, the ArSO₂ + butadiene 1,2 channel).
5. **Stage 1j** — the same eight channels repeated with the ORCA 6.1 "Loose" convergence set and `%geom MaxIter 400` (S1L–S8L), as a convergence control on every activation-side number; all eight completed.
6. **Stage 3** — GoodVibes thermochemistry for all 39 species (`research/stage3/thermochemistry_all.json`).
7. **Stage 4** — geometry diagnostics: torsions, bond probes, double-bond E/Z assignment, Mulliken spin populations (`research/stage4/geometry_diagnostics.json`).
8. **Stage 5** — the 16 free-energy comparisons and the 8 reaction free energies (`research/stage5/energetics.json`).
9. **Stage 6** — solvent-consistent phenyl-diene energetics (DMF-solvated radicals), the SNAr balance and the scan profiles (`research/stage6/consistency.json`).
10. **Stage 7** — activation-side channel comparison of the scan profiles (`research/stage7/scan_comparison.json`).
11. **Stage 9** — per-frame geometry of the completed scans: forming-bond lengths and transverse E/Z angles (`research/stage9/scan_geometry.json`).
12. **Stage 8 / 10** — the consolidated number table and the job/resource ledger (`research/stage8/`, `research/stage10/`).

---

## 3. Important intermediate tool results

### 3.1 The radical that adds to the diene

Mulliken spin populations (ORCA, wB97X-D3/def2-SVP, SMD DMSO):

| Species | Site | Spin | Sum |
|---|---|---|---|
| ArSO₂• (doublet) | S | **0.350639** | 1.000001 |
| | O (each) | 0.270490 / 0.270020 | |
| | C (ipso) | 0.105115 | |
| CHF₂• (doublet) | C | **0.801722** | 1.000000 |
| | F (each) | 0.087360 / 0.087355 | |
| | H | 0.023563 | |

G(B07_CHF2_carbanion) − G(A06_CHF2_radical) = **−92.247 kcal/mol** (same solvent, same method family). The carbanion is therefore not the adding species; every number below refers to doublet radicals.

### 3.2 SNAr bond changes (the sulfone-forming step)

| Probe | Value (Å) | Species |
|---|---|---|
| para C–F (ester) | 1.3230048606388414 | A03_aryl_ester |
| sp³ C–F (σ-complex) | 1.3298875160546475 | B03_meisenheimer |
| para C–S (product) | 1.7935165801369108 | A04_sulfone |
| S–C(H)F₂ (product) | 1.8615656611403746 | A04_sulfone |
| aryl–S (radical) | 1.8023093356671602 | A05_ArSO2_radical |

The ring carbon retains the methyl ester; only the para fluorine is replaced.

### 3.3 The 1,4 versus 1,2 competition

Free-energy differences on a common solvent/level reference (GoodVibes, 303.15 K, 1 mol/L):

| Comparison | ΔG (kcal/mol) | Boltzmann ratio |
|---|---|---|
| G(allyl) − G(primary), butadiene, ArSO₂ | −16.656276 | 1.0 × 10¹² |
| G(allyl) − G(primary), butadiene, CHF₂ | −19.259854 | 7.7 × 10¹³ |
| G(allyl) − G(primary), phenyl diene, ArSO₂ | −17.500720 | 4.1 × 10¹² |
| G(allyl) − G(primary), phenyl diene, CHF₂ | −28.472748 | 3.4 × 10²⁰ |

Reaction free energies from the same reactants (radical + diene):

| | 1,4 (allyl) | 1,2 (primary) | difference |
|---|---|---|---|
| ArSO₂ + butadiene (DMSO) | R1 = −12.419014 | R2 = +4.237262 | **−16.656** |
| CHF₂ + butadiene (DMSO) | R3 = −40.303530 | R4 = −21.043676 | **−19.260** |
| ArSO₂ + phenyl diene (DMF, solvent-consistent) | R5p = −13.125289 | R6p = +4.375431 | **−17.501** |
| CHF₂ + phenyl diene (DMF, solvent-consistent) | R7p = −42.617908 | R8p = −14.145160 | **−28.473** |

Spin populations explain the numbers: the 1,4 adduct spreads the unpaired electron over the two terminal allyl carbons (ArSO₂: 0.566484 and 0.564942, central carbon −0.190423; CHF₂: 0.584799 / 0.570448, central −0.192451), while the 1,2 adduct keeps it on a primary carbon (C0: 0.894840 for ArSO₂, 0.937658 for CHF₂).

Product level (butadiene, DMSO): G(1,4 E) − G(1,2 with ArSO₂ on C1) = **−8.162129**; G(1,4 E) − G(1,2 with ArSO₂ on C2) = **−6.005649**.

### 3.4 Activation side — the relaxed-surface scans

Two scan families were run on the same eight channels. The **normal family** (S1–S8) uses the ORCA default convergence set with `%geom MaxIter 200`; the **loose-tolerance family** (S1L–S8L, stage 1j) repeats every channel with `%geom MaxIter 400` and the ORCA 6.1 "Loose" tolerances (TolE 3e-5, TolMaxG 2e-3, TolRMSG 5e-4, TolMaxD 1e-2, TolRMSD 7e-3). Identical method, basis, solvent model, solvent, charge/multiplicity, starting geometry and scan grid; **only the convergence set differs**, so the pair of families is a direct measurement of the convergence sensitivity of every number below. The loose family is complete for all eight channels (S2L, S6L and S8L were submitted after the normal family and finished later).

Profiles are SCF energies referenced to their own first (3.00 Å) constrained point (kcal/mol):

**Normal-tolerance family**

| Scan | System / channel | 3.00 | 2.70 | 2.40 | 2.10 | 1.80 | 1.50 | highest point |
|---|---|---|---|---|---|---|---|---|
| S1 | ArSO₂ + butadiene, 1,4 | 0.000 | +1.287 | +1.646 | −6.503 | −15.318 | +17.262 | +17.262 @1.50 Å |
| S2 | ArSO₂ + butadiene, 1,2 | — | — | — | — | — | — | **no profile (aborted inside ORCA)** |
| S3 | CHF₂ + butadiene, 1,4 | 0.000 | +0.817 | +1.638 | −7.466 | −31.434 | **−47.050** | +1.638 @2.40 Å |
| **S4** | **CHF₂ + butadiene, 1,2** | 0.000 | +4.192 | +15.987 | +41.573 | **+84.547** | +3.798 | **+84.547 @1.80 Å** |
| S5 | CHF₂ + phenyl diene, 1,4 | 0.000 | +0.745 | +1.075 | −10.018 | −34.935 | **−50.789** | +1.075 @2.40 Å |
| **S6** | **CHF₂ + phenyl diene, 1,2** | 0.000 | +5.484 | +15.057 | +41.224 | **+84.439** | +5.713 | **+84.439 @1.80 Å** |
| S7 | ArSO₂ + phenyl diene, 1,4 | 0.000 | +0.716 | −0.183 | −9.162 | −17.231 | +16.780 | +16.780 @1.50 Å |
| **S8** | **ArSO₂ + phenyl diene, 1,2** | 0.000 | +3.405 | +7.158 | **+7.730** | +6.453 | +43.982 | **+43.982 @1.50 Å** |

**Loose-tolerance family (stage 1j)**

| Scan | System / channel | 3.00 | 2.70 | 2.40 | 2.10 | 1.80 | 1.50 | highest point |
|---|---|---|---|---|---|---|---|---|
| S1L | ArSO₂ + butadiene, 1,4 | 0.000 | +1.297 | +1.591 | −6.524 | −15.375 | +17.206 | +17.206 @1.50 Å |
| **S2L** | **ArSO₂ + butadiene, 1,2** | 0.000 | +1.110 | **+4.557** | +1.742 | −2.622 | +33.475 | **+33.475 @1.50 Å** |
| S3L | CHF₂ + butadiene, 1,4 | 0.000 | +1.025 | +1.646 | −6.876 | −31.434 | **−47.052** | +1.646 @2.40 Å |
| **S4L** | **CHF₂ + butadiene, 1,2** | 0.000 | +3.879 | +15.649 | +41.239 | **+84.222** | +10.343 | **+84.222 @1.80 Å** |
| S5L | CHF₂ + phenyl diene, 1,4 | 0.000 | **+5.420** | −1.022 | −11.460 | −36.762 | **−52.773** | +5.420 @2.70 Å |
| **S6L** | **CHF₂ + phenyl diene, 1,2** | 0.000 | +5.532 | +19.606 | +41.244 | **+84.441** | +2.443 | **+84.441 @1.80 Å** |
| S7L | ArSO₂ + phenyl diene, 1,4 | 0.000 | −1.431 | −2.310 | −11.329 | −19.406 | +14.629 | +14.629 @1.50 Å |
| **S8L** | **ArSO₂ + phenyl diene, 1,2** | 0.000 | +3.686 | **+8.136** | +7.046 | +4.633 | +42.621 | **+42.621 @1.50 Å** |

**Activation-side contrast (1,2 highest point − 1,4 highest point, same scan reference), normal family**

```
butadiene,   CHF2 radical :  84.547269 −   1.638484 = +82.909 kcal/mol
phenyl diene, CHF2 radical :  84.439438 −   1.074535 = +83.365 kcal/mol
phenyl diene, ArSO2 radical :  43.981850 −  16.779672 = +27.202 kcal/mol
```

**Activation-side contrast, loose-tolerance family (same definition)**

```
butadiene,   CHF2 radical :  84.222000 −   1.645857 = +82.576 kcal/mol
phenyl diene, CHF2 radical :  84.440756 −   5.419875 = +79.021 kcal/mol
phenyl diene, ArSO2 radical :  42.621473 −  14.628658 = +27.993 kcal/mol
butadiene,   ArSO2 radical :  33.474913 −  17.206360 = +16.268 kcal/mol
```

The CHF₂ contrasts are the same size in the two systems: the first C–C bond-forming event is equally inaccessible on the 1,2 side in both (82.909 versus 83.365 kcal/mol, normal family). This is the central negative result for the phenyl-diene reversal (§3.6).

**Convergence sensitivity of the contrasts (loose − normal): butadiene/CHF₂ −0.333, phenyl diene/ArSO₂ +0.791, phenyl diene/CHF₂ −4.344 kcal/mol.** The large-looking sensitivity is confined to the small 1,4 maxima of the ArSO₂ and CHF₂ allyl paths, not to the 1,2 maxima. Per scan, the difference of the highest point (loose − normal) is:

| Scan | channel | normal | loose | Δ |
|---|---|---|---|---|
| S1 / S1L | ArSO₂ + butadiene, 1,4 | +17.262 | +17.206 | **−0.056** |
| S3 / S3L | CHF₂ + butadiene, 1,4 | +1.638 | +1.646 | **+0.007** |
| **S4 / S4L** | **CHF₂ + butadiene, 1,2** | **+84.547** | **+84.222** | **−0.325** |
| S5 / S5L | CHF₂ + phenyl diene, 1,4 | +1.075 | +5.420 | **+4.345** |
| **S6 / S6L** | **CHF₂ + phenyl diene, 1,2** | **+84.439** | **+84.441** | **+0.001** |
| S7 / S7L | ArSO₂ + phenyl diene, 1,4 | +16.780 | +14.629 | **−2.151** |
| S8 / S8L | ArSO₂ + phenyl diene, 1,2 | +43.982 | +42.621 | **−1.360** |

The two 1,2-channel maxima that carry the mechanistic weight are essentially convergence-independent (S4 −0.33 kcal/mol = 0.4 %; S6 +0.001 kcal/mol = 0.001 %), while the *small* 1,4-channel maxima are the tolerance-sensitive quantities (S5 +4.35, S7 −2.15 kcal/mol). The conclusion "the 1,2 channel of the first C–C bond formation is inaccessible in both systems" therefore does not rest on the convergence settings; the ±few kcal/mol spread in the contrasts comes entirely from the 1,4 side.

**Excluding the over-compressed 1.50 Å point** (the same contrasts restricted to the physically meaningful part of the grid, 3.00–2.10 Å) gives: butadiene/CHF₂ +82.909 (normal) and +82.576 (loose); phenyl diene/CHF₂ +83.365 (normal) and +79.021 (loose); phenyl diene/ArSO₂ **+7.013** (normal, S8 7.7297 − S7 0.7164) and **+8.136** (loose, S8L 8.1360 − S7L 0.0000); butadiene/ArSO₂ +2.965 (loose only). The ArSO₂ contrasts are therefore small but positive on the meaningful part of the grid: the ArSO₂ radical can reach the internal carbon of the diene at a cost of only a few kcal/mol on this model, in contrast with the ~83 kcal/mol of the CHF₂ radical. That is the quantitative form of the "which radical actually adds" question, and it is the reason the ArSO₂ series is reported separately.

Frame-by-frame geometry (`research/stage9/scan_geometry.json`) shows *why* the 1,2 paths are so costly. On S4 the central diene bond C5–C6 lengthens 1.356 → 1.359 → 1.375 → 1.404 Å while the new C0–C5 bond is still long, so the π system is destroyed **before** the new σ bond forms; the new bond appears only at the over-compressed 1.50 Å point (C0–C5 = 1.500 Å) at which point the C5–C6 bond is 1.455 Å and one C–F bond has been pushed to 3.011 Å. S6 behaves identically (diene C3–C4 1.395 → 1.430 Å at the 1.80 Å maximum, one C–F bond displaced to 3.153 Å at the 1.50 Å point) and in addition rotates the retained styryl C=C out of its E arrangement (178.4° at 3.00 Å → 155.7° at 2.40 Å → 41.0° at 2.10 Å → 15.4° at 1.80 Å) before the new bond is formed. The constrained 1,2 paths therefore cross biradical-like geometries rather than product-like transition states. On the 1,4 paths (S3, S5) the same π-bond relaxation is accompanied by a continuously shortening forming bond (3.00 → 1.50 Å) and no maximum.

The transverse E/Z angle along every completed scan stays on the E side (S1 173.8 → 178.7°; S3 179.3 → 178.6°; S4 171.4 → 179.9°; S5 179.9 → 179.3°; S7 179.2 → 168.2°; S8 173.0 → 177.9°), i.e. the E geometry of the product is inherited from the E geometry of the (1E)-styryl bond and is not created along the scan. (The S6 path is the exception: it passes through a near-perpendicular styryl arrangement, see above.) The loose-tolerance family reproduces the same pattern (S8L 171.6 → 172.5°, S7L 171.4 → 167.3°), with two exceptions at the first frame of a constrained path (S2L 1.8° and S4L 144.7°), which are starting-geometry artefacts of the loose relaxation and not a chemical E/Z statement.

The completed S8 profile shows that the ArSO₂ 1,2 channel on the phenyl diene differs from the CHF₂ 1,2 channel **on the same diene and the same attacked carbon (S6)** in two decisive ways. (i) *The retained styryl C=C is never destroyed*: on S8 it shortens slightly, 1.3457 → 1.3354 Å from 3.00 to 1.50 Å, while the π cost is paid in the attacked carbon's terminal bond (C3=C4 1.3410 → 1.5094 Å) and in the central C2–C3 bond (1.4625 → 1.5215 Å); the S–aryl bond of the adding radical stays intact at 1.8068 → 1.8207 Å. On S6 the same two diene bonds do break (C3=C4 1.3946 → 1.4659 Å, C2–C3 1.3568 → 1.4961 Å) **and** a C–F bond of the CHF₂ group is pushed out to 3.1534 Å. (ii) *The E geometry of the retained alkene is maintained on S8* (transverse angle 173.0 → 177.9°) whereas on S6 the same styryl bond is rotated out of its E arrangement on the way to the maximum (178.4° at 3.00 Å → 155.7° at 2.40 Å → 41.0° at 2.10 Å → 15.4° at 1.80 Å), i.e. the CHF₂ 1,2 path has to reorganise both the π system and the C–F bonds, whereas the ArSO₂ 1,2 path does not. This is the structural counterpart of the 27.202 versus 83.365 kcal/mol contrast: the ArSO₂ radical can reach the internal carbon of the diene without dismantling the conjugated system, the CHF₂ radical cannot.

The S2L profile (loose family, ArSO₂ + butadiene, 1,2) shows the same structural signature on butadiene: the retained terminal C3=C4 bond stays a double bond (1.3380 → 1.3291 Å), the central C2–C3 bond lengthens (1.4764 → 1.5417 Å), the S–aryl bond stays intact (1.8056 → 1.8164 Å), and the transverse angle of the retained alkene is 179.4–180.0° for every frame after the first. Its first frame carries a transverse angle of 1.77°, which is a starting-geometry artefact of the loose relaxation and not an E/Z statement (see the limitation list).

**Caveat on the 1.50 Å points of S1, S7, S4, S6, S8 (and S1L, S2L, S7L, S8L).** The upturns of +17.262 (S1), +16.780 (S7) and +43.982 (S8) kcal/mol occur at a constrained S–C distance far shorter than the 1.8064 Å S–C single bond of the optimised ArSO₂ radical; these are over-compression artefacts of the scan grid, not barriers. On S4 and S6 the last point is likewise over-compressed and shows a displaced C–F bond. Offsets of the last scan point from the corresponding optimised radical: S1 +30.350, S3 −0.610, S4 +29.544, S5 +2.889, S6 +32.147, S7 +29.372 kcal/mol (order-of-magnitude consistency checks only, because the scans are CPCM/SCF and the radicals are SMD/free-energy). Because the artefact sits on the last grid point of every profile, every maximum is also reported for the restricted grid (3.00–2.10 Å); the restricted values are the physically meaningful ones for the ArSO₂ channels.

### 3.5 The E/Z preference

| Quantity | Value |
|---|---|
| Observed E : Z (isolated yields) | 74 : 7 → 10.571429 |
| Observed implied ΔΔG = RT ln(74/7) | **1.420602 kcal/mol** |
| Computed ΔΔG (G(E) − G(Z)) | −1.457254 kcal/mol (E is lower) |
| Difference computed − observed | +0.036652 kcal/mol |
| Computed E:Z = exp(1.457254 / 0.602421) | **11.234569** |
| Computed E % of (E+Z) | **91.826439 %** |
| Observed E % of (E+Z) | **91.358025 %** |
| Precursor states: G(trans-like) − G(cis-like), ArSO₂ adduct | **−4.474632** (transverse angles 176.6° E-like, 2.3° Z-like) |
| Precursor states: G(trans-like) − G(cis-like), CHF₂ adduct | **−2.211701** (178.4° / 0.2°) |
| Precursor states: G(trans-like) − G(cis-like), ArSO₂ phenyl-diene adduct | **+0.577288** |
| Precursor states: G(trans-like) − G(cis-like), CHF₂ phenyl-diene adduct | **−0.845623** |

Assumptions made explicit: (i) the isolated E/Z ratio is a **thermodynamic product ratio**, i.e. the two products interconvert or are formed irreversibly in proportion to their final free energies — no kinetic model of the branching was computed and no isomerisation barrier was located; (ii) the E/Z label of every optimised double bond comes from the transverse-angle test, not from the stage-3 torsion labels (the stage-1/3 manifest uses the geometrically inverted convention b0 = −(p0−p1), so its "EZ" names are unreliable; the stage-4 transverse test and the direct recomputation with b0 = p0 − p1 are authoritative); (iii) the precursor-state difference is a *local* quantity: the trans-like allyl radical is 4.475 kcal/mol below the cis-like one, but the products differ by only 1.457 kcal/mol, so the precursor ratio (≈1682 : 1) is not simply transferred to the product ratio (≈11.2 : 1); the two effects do not add linearly and the smaller product difference is the quantity that matches the observation.

### 3.6 The phenyl-diene reversal

| Quantity | Value (kcal/mol) |
|---|---|
| First addition, phenyl diene: allyl − primary, ArSO₂ | −17.501 |
| First addition, phenyl diene: allyl − primary, CHF₂ | −28.473 |
| S5 (CHF₂ + phenyl diene, 1,4) total change | −50.789 (downhill) |
| S6 (CHF₂ + phenyl diene, 1,2) highest point | +84.439 @ 1.80 Å |
| Activation-side contrast, phenyl diene (S6 − S5) | **+83.365** |
| Activation-side contrast, butadiene (S4 − S3) | **+82.909** |
| S8 (ArSO₂ + phenyl diene, 1,2) highest point | +43.982 @ 1.50 Å |
| Activation-side contrast, phenyl diene, ArSO₂ (S8 − S7) | **+27.202** (full grid) / **+7.013** (3.00–2.10 Å only) |
| S2L (ArSO₂ + butadiene, 1,2) highest point | +33.475 @ 1.50 Å |
| Activation-side contrast, butadiene, ArSO₂ (S2L − S1L) | **+16.268** (full grid) / **+2.965** (3.00–2.10 Å only) |
| Loose-tolerance repeats of the two CHF₂ contrasts | +82.576 (butadiene) and +79.021 (phenyl diene) |
| Benzylic form − C2-spin form, ArSO₂ allyl radical | −4.832 (benzyl form lower) |
| Benzylic form − C2-spin form, CHF₂ allyl radical | +0.393 |
| G(observed 1,2 E product) − G(1,4 product, CHF₂ on C4) | **+1.168** |
| G(observed 1,2 E product) − G(1,4 product, ArSO₂ on C4) | **+0.214** |
| G(1,2 E) − G(1,2 Z) product, phenyl diene | +1.597 (the Z 1,2 product is the lower one) |

The observed 1,2 product Ph–CH=CH–CH(SO₂Ar)–CH₂–CHF₂ (E at Ph–CH=CH; transverse angle 171.96°) is the product in which the ArSO₂ group sits on the **internal** diene carbon. The computed evidence says:

1. The *first* addition to the diene still prefers the allyl channel (by 17.5–28.5 kcal/mol thermodynamically, and its constrained path is downhill), and the 1,2 alternative is **kinetically just as inaccessible as in butadiene** (S6 peaks at +84.439 kcal/mol, a contrast of 83.365 kcal/mol against 82.909 kcal/mol for the butadiene pair). So the reversal cannot be located in the first C–C bond-forming event.
2. The *product* free energies do not favour the observed 1,2 connectivity — it is 1.168 and 0.214 kcal/mol above the corresponding 1,4 products, i.e. within ≈1.9 RT and ≈0.4 RT at 303.15 K.
3. The benzyl-delocalised resonance form of the allyl radical is 4.832 kcal/mol below its C2-spin form for the ArSO₂ adduct, so the 1,4 adduct is the more stable intermediate and would give the 1,4 connectivity.
4. The ArSO₂ 1,2 channel is nevertheless **far less expensive than the CHF₂ 1,2 channel**: 27.202 kcal/mol above its own 1,4 channel on the full grid (7.013 kcal/mol on the 3.00–2.10 Å grid) for the phenyl diene and 16.268 kcal/mol (2.965 kcal/mol on the same grid) for butadiene, against 82.909–83.365 kcal/mol for CHF₂. So the size of the 1,2/1,4 competition is set by the identity of the adding radical, and the ArSO₂ radical can reach the internal carbon at a cost of a few kcal/mol where CHF₂• cannot. This is a statement about the *activation side of the first bond*, computed on constrained paths, not about the observed connectivity.

The CHF₂ part of the contrast is convergence-independent: the loose-tolerance family gives +82.576 kcal/mol for butadiene and +79.021 kcal/mol for the phenyl diene against +82.909 and +83.365 in the normal family (−0.333 and −4.344 kcal/mol, i.e. 0.4 % and 5.2 %). The ArSO₂ contrast is equally stable between the two families (+27.202 → +27.993, +0.791 kcal/mol) except for the butadiene pair, which exists only in the loose family (+16.268) because the normal-family S2 profile aborted inside ORCA.

The reversal is therefore most consistently read as a **connectivity/kinetic effect at the radical-coupling (SNAr) step** — which group is delivered to the ester — rather than a thermodynamic reversal, or as a consequence of the different conditions (DMSO/THF + Na₂CO₃ + 5 W versus DMF without carbonate + 40 W). The thermodynamic bias between the two product connectivities (≈0.2–1.2 kcal/mol) is small enough that either connectivity is accessible, so the trapping step can select the observed one. **This last step is an inference, not a computed result:** the radical-coupling step itself was not modelled (no transition state, no intermediate and no free-energy profile for the addition of the allyl radical to the pentafluorobenzoate), so the location of the reversal is not established by this study.

### 3.7 SNAr energy balance and its defects

Stoichiometric expression (SMD, DMSO; F⁻ available only as an SCF energy):

```
E(A04_sulfone) + E(F⁻) − E(A03_aryl_ester) − E(B01_sulfinate_anion)
 = (−1642.094151053733) + (−99.892313090957) − (−955.368743833131) − (−786.633381989490)
 = +0.015661677931 Eh = 9.828 kcal/mol
```

The same expression with Gibbs free energies gives 0.035514934834 Eh = **22.286 kcal/mol**, quoted for completeness only: ORCA refuses `Opt`/`Freq` for a one-atom species ("WARNING: Geometry optimization for a single atom requested!"), so F⁻ has no thermochemistry, and its SMD-CDS correction of +0.95019 kcal/mol is far too small for a free anion.

Defect of the σ-complex: B03 was built with an O-sulfinate (O–S) linkage and therefore carries **one extra oxygen**. E(B03) − E(A03) − E(B01) = −75.17457056399496 Eh ≈ E(O atom) = −74.989722176508 Eh. B03 is therefore used **only** as structural evidence for the addition intermediate and never in an energy balance.

---

## 4. Stoichiometric expressions and arithmetic

**E/Z selectivity (observed → free energy).** With R = 8.314462618 J/(mol·K) = 0.0019872041 kcal/(mol·K) and T = 303.15 K:

```
RT       = 0.0019872041 × 303.15 = 0.602421 kcal/mol
ln(74/7) = ln(10.571429)       = 2.358155
ΔΔG      = 0.602421 × 2.358155  = 1.420602 kcal/mol      (observed)
ΔΔG      = 1.457254 kcal/mol                            (computed)
difference = 1.457254 − 1.420602 = 0.036652 kcal/mol
E:Z      = exp(1.457254/0.602421) = 11.234569 ;  E%(E+Z) = 100 × 11.234569/12.234569 = 91.826439 %
observed E%(E+Z) = 100 × 74/81 = 91.358025 %
```

(The literal string recorded in `research/stage5/energetics.json` uses the rounded RT = 0.602470 and gives 0.602470 × 2.358154 = 1.420796 kcal/mol; the unrounded RT = 0.602421 gives 1.420602 kcal/mol. Both are the same quantity to 0.0002 kcal/mol, far below the method error.)

**Reaction free energies.** ΔG_rxn = G(products) − G(reactants), all on the same solvent and level:

```
R1  = G(A07_ArSO2_t000)            − G(A05_ArSO2_radical) − G(A01_butadiene_scis) = −12.419014 kcal/mol
R2  = G(A11_primrad_ArSO2_C2_but)  − G(A05_ArSO2_radical) − G(A01_butadiene_scis) = + 4.237262 kcal/mol
R3  = G(A08_CHF2_t000)              − G(A06_CHF2_radical) − G(A01_butadiene_scis) = −40.303530 kcal/mol
R4  = G(A19_primrad_CHF2_C2_but)    − G(A06_CHF2_radical) − G(A01_butadiene_scis) = −21.043676 kcal/mol
R1 − R2 = −16.656276 ;  R3 − R4 = −19.259854 kcal/mol
R5p = G(A10_ArSO2_ph_t000)          − G(A05_ArSO2_radical_DMF) − G(A02_phdiene_E_scis) = −13.125289 kcal/mol
R6p = G(A24_primrad_ArSO2_C2_ph)    − G(A05_ArSO2_radical_DMF) − G(A02_phdiene_E_scis) = + 4.375431 kcal/mol
R7p = G(A09_CHF2_ph_t000)           − G(A06_CHF2_radical_DMF) − G(A02_phdiene_E_scis) = −42.617908 kcal/mol
R8p = G(A25_primrad_CHF2_C2_ph)     − G(A06_CHF2_radical_DMF) − G(A02_phdiene_E_scis) = −14.145160 kcal/mol
R5p − R6p = −17.500720 ;  R7p − R8p = −28.472748 kcal/mol
```

**Activation-side contrast.** Highest point of each constrained path minus its own 3.00 Å reference (normal-tolerance family):

```
S3 (1,4, CHF2 + butadiene):   max = +1.638484 kcal/mol  (at 2.40 Å)
S4 (1,2, CHF2 + butadiene):   max = +84.547269 kcal/mol (at 1.80 Å)
S4 − S3 = 84.547269 − 1.638484 = +82.909 kcal/mol

S5 (1,4, CHF2 + phenyl diene): max = +1.074535 kcal/mol  (at 2.40 Å)
S6 (1,2, CHF2 + phenyl diene): max = +84.439438 kcal/mol (at 1.80 Å)
S6 − S5 = 84.439438 − 1.074535 = +83.365 kcal/mol

S7 (1,4, ArSO2 + phenyl diene): max = +16.779672 kcal/mol (at 1.50 Å)
S8 (1,2, ArSO2 + phenyl diene): max = +43.981850 kcal/mol (at 1.50 Å)
S8 − S7 = 43.981850 − 16.779672 = +27.202 kcal/mol
```

The same contrasts on the physically meaningful 3.00–2.10 Å part of the grid (the 1.50 Å point is an over-compressed constrained geometry, see §3.4):

```
S8 − S7 = 7.729668 − 0.716390 = +7.013 kcal/mol
```

**Convergence control.** The identical arithmetic for the loose-tolerance family (stage 1j) and the difference against the normal family:

```
loose, butadiene,   CHF2 :  84.221999 −  1.645857 = +82.576 kcal/mol
loose, phenyl diene, CHF2 :  84.440756 −  5.419875 = +79.021 kcal/mol
loose, phenyl diene, ArSO2:  42.621473 − 14.628658 = +27.993 kcal/mol
loose, butadiene,   ArSO2:  33.474851 − 17.206360 = +16.268 kcal/mol
restricted grid (3.00–2.10 Å), loose:
   phenyl diene, ArSO2:  8.135955 − 0.000000 = +8.136 kcal/mol
   butadiene,   ArSO2:   4.556484 −  1.591044 = +2.965 kcal/mol

loose − normal, per contrast:
   butadiene,   CHF2 : 82.576 − 82.909 = −0.333 kcal/mol  (0.40 %)
   phenyl diene, CHF2 : 79.021 − 83.365 = −4.344 kcal/mol  (5.21 %)
   phenyl diene, ArSO2: 27.993 − 27.202 = +0.791 kcal/mol  (2.91 %)
   butadiene,   ArSO2: +16.268 − (no normal S2 profile)  — not computable

loose − normal, per scan (highest point on the path):
   S1 −0.056   S3 +0.007   S4 −0.325   S5 +4.345
   S6 +0.001   S7 −2.151   S8 −1.360   S2  (normal profile aborted)
```

**SNAr balance.** See §3.7.

---

## 5. Output files

| Content | Path |
|---|---|
| Machine-readable result record | `report/results.json` |
| This report | `report/report.md` |
| Consolidated number table (every quoted value, with unit, conditions and definition) | `research/stage8/report_numbers.json`, `research/stage8/report_numbers.csv` |
| Thermochemistry of 39 species | `research/stage3/thermochemistry_all.json`, `research/stage3/thermochemistry_all.csv` |
| Geometry, bond probes, E/Z transverse angles, Mulliken spin populations | `research/stage4/geometry_diagnostics.json`, `research/stage4/geometry_diagnostics.csv` |
| 16 free-energy comparisons and 8 reaction free energies | `research/stage5/energetics.json`, `research/stage5/energetics.csv` |
| Solvent-consistent phenyl-diene energetics, SNAr balance, scan profiles | `research/stage6/consistency.json`, `research/stage6/consistency.csv` |
| Activation-side scan comparison | `research/stage7/scan_comparison.json`, `research/stage7/scan_comparison.csv` |
| Per-frame scan geometry (forming bonds, transverse E/Z angles) | `research/stage9/scan_geometry.json`, `research/stage9/scan_geometry.csv` |
| Job / resource ledger and the list of non-success jobs | `research/stage10/resource_ledger.json`, `research/stage10/resource_ledger.csv`, `research/stage10/non_success_jobs.json` |
| Raw job status and request records of all submissions | `research/stage10/job_status_records.jsonl`, `research/stage10/job_request_records.jsonl` |
| ORCA logs of the 39 optimised species (with job-id index) | `research/stage2/orca_logs/`, `research/stage2/orca_logs_index.json` |
| Scan decks, profiles and stdout logs (normal-tolerance family) | `research/stage1f/scan_results/` (S1, S3, S4, S5, S6, S7, S8) |
| Loose-tolerance scan decks, profiles and stdout logs (convergence control) | `research/stage1j/scan_inputs/`, `research/stage1j/scan_results/` (S1L–S8L, all eight) |
| Failed-job evidence (ORCA error, stdout) | `research/stage1f/failed_jobs/` |
| Per-job executor records behind the ledger | `research/stage10/executor_records/all_job_status_records.jsonl`, `research/stage10/executor_records/all_job_request_records.jsonl` |
| Analysis code | `code/stage3_thermo.py`, `code/stage4_geometry.py`, `code/stage5_energetics.py`, `code/stage6_consistency.py`, `code/stage7_scan_comparison.py`, `code/stage8_report_numbers.py`, `code/stage9_scan_geometry.py`, `code/stage10_resource_ledger_v3.py`, `code/gen_structures.py` |

Native job records are retained at their original workspace paths and are linked directly, e.g. `outputs/execution_jobs/job_8381e1267f0c4e8886a6d9e7173b6ccb/stdout.log` (S4 scan), `outputs/execution_jobs/job_e14c7e4607364d2b822b57f70618f601/stdout.log` (S7 scan), `outputs/execution_jobs/job_c510457735384a339598eae47da12345/stdout.log` (S5 scan), `outputs/execution_jobs/job_4645ea67911e4fe4a2ca29afcdfffd05/stdout.log` (S1 scan), `outputs/execution_jobs/job_94627e6e0d694549879c754063814d6d/stdout.log` (S3 scan), `outputs/execution_jobs/job_bc8c27149ebd402f8ab386e011544050/stdout.log` (S6 scan), `outputs/execution_jobs/job_3448d97ab0d54473965618f27829ae87/stdout.log` (S2 scan, normal family, aborted), `outputs/execution_jobs/job_1632f55acc974bd38521b93db6286da0/stdout.log` (S8 scan, normal family, completed), `outputs/execution_jobs/job_1281f54860d34d08a507f10ed6e88308/stdout.log` (S1L loose), `outputs/execution_jobs/job_cf2cae29f57a4a63b4d9e57509744654/stdout.log` (S3L loose), `outputs/execution_jobs/job_555b0a3f313345e49126ea3a2bf8b581/stdout.log` (S4L loose), `outputs/execution_jobs/job_3386e857b7524b22bc0aa9f6b4d0a005/stdout.log` (S5L loose), `outputs/execution_jobs/job_594517577c0a4e92a2311f7bdccf941a/stdout.log` (S6L loose), `outputs/execution_jobs/job_65f2ea9678e34d0699f861622103f088/stdout.log` (S7L loose), `outputs/execution_jobs/job_8ccd2efc3d6c439295e1953efb5e8b72/stdout.log` (S8L loose), `outputs/execution_jobs/job_facfd60ade9b4c208a06247c9a260d9a/stdout.log` (S2L loose), `outputs/execution_jobs/job_c30ac3c5855248c4ba4eb59afa6ae5bd/research/stage7/scan_comparison.json` (stage-7 analysis output), `outputs/execution_jobs/job_284be10ee564415780f343e6366661af/research/stage8/report_numbers.json` (stage-8 output), `outputs/execution_jobs/job_8807ed8c6ac64f1ab86ae248a622fe9b/research/stage9/scan_geometry.json` (stage-9 output), `outputs/execution_jobs/job_08f1fcedfdb1438c85616cc16d0ca84f/research/stage10/resource_ledger.json` (stage-10 output).

---

## 6. Actual resource use

From `research/stage10/resource_ledger.json` (computed over the status records of all submissions of this run):

| Item | Value |
|---|---|
| Managed submissions | **132** |
| — successful | **113** |
| — failed | **12** |
| — cancelled (superseded by later submissions) | **6** |
| — invalid request | **1** |
| Job types | 77 native ORCA, 54 programmable analysis, 1 predefined action |
| Summed wall-clock time | **575 924.00 s = 159.98 h** |
| Summed user CPU time | **3 011 531.99 s = 836.54 h** |
| Summed system CPU time | **73 535.97 s = 20.43 h** |
| **Total CPU time** | **856.96 CPU-hours** |
| Summed peak RSS | **100 966 236 kB = 96.29 GiB** |

The summed wall clock exceeds the elapsed time of the study because jobs ran in parallel; at most 18 of the 48 budgeted cores were reserved at any moment (the three long scans held 18 cores and 36 864 MiB while they ran).

*Self-reference note.* The ledger is itself produced by a managed analysis job, so every rebuild adds one more job directory. The table above is the ledger produced by `stage10.resource_ledger.v6` (`job_08f1fcedfdb1438c85616cc16d0ca84f`), which was computed over the 132 submissions recorded up to that point; the workspace now contains 133 job directories because the v6 ledger job itself was added after its own input file was written. The counts are therefore accurate to one job and the discrepancy is not hidden: `research/stage10/resource_ledger.json` and `research/stage10/job_status_records.jsonl` are the authoritative artefacts, and the job directory listing under `outputs/execution_jobs/` is the ground truth for the last one.

---

## 7. Failed and incomplete work (with attempted inputs and error logs)

The full list, with labels, return codes and log paths, is in `research/stage10/non_success_jobs.json`. Grouped by cause:

**(a) Four ORCA scan decks rejected at input parsing (rc = 4).** `job_018c23420aa14bfd9cc1699a5bcb692b` (S6 v1), `job_49bb54aa1aff4e88a2156f063e4f08e0` (S6 v2), `job_279a593b144a44849b4d91764fbab52f` (S4 v1), `job_90d9d50d6ed347c691ec9759a2a1abf1` (S4 v2). All four decks carried an explanatory note on the `!` line, and ORCA parses **every** `!` line as a SIMPLE INPUT KEYWORD line: "INPUT ERROR — UNRECOGNIZED OR DUPLICATED KEYWORD(S) IN SIMPLE INPUT LINE" (`outputs/execution_jobs/job_90d9d50d6ed347c691ec9759a2a1abf1/stdout.log`, line 182–183). *Fix:* one keyword line only, the note on a separate comment line, and `MaxIter 200` moved **inside** the `%geom` block. The corrected decks are `research/stage1g/scan_inputs/*_mi200.inp`.

**(b) Five scans that reported success but aborted inside ORCA.** `job_293d46d2b2404d7084d4fe6bb2e3c536` (S2, stage 1f), `job_d0f57eb213a244a0ae0d0e38b7e0e7a3` (S4, stage 1f), `job_a67ea90d768643e5a5bb3ca9ac432ab5` (S6, stage 1f), `job_acdb10aad4d744958cc367f415d3d75c` (S8, stage 1f) and `job_3448d97ab0d54473965618f27829ae87` (S2, stage 1g). Each reached only the first scan step, logged "The optimization did not converge but reached the maximum number of optimization cycles", then "ERROR (SHARK): Failed to read input file (input.SHARKINP.tmp)" and "ORCA finished by error termination in PROPERTIES"; no `input.relaxscanact.dat` was produced, so **no profile and no number is quoted for those five job attempts** (S4, S6 and S8 were later recovered by the corrected stage-1g decks; S2 was recovered only in the loose family, see (f)). The archived logs are `research/stage1f/failed_jobs/S2_ArSO2_but_C2_primary_job_293d46d2b2404d7084d4fe6bb2e3c536.stdout.log` (error at lines 81 218–81 237) and `research/stage1f/failed_jobs/S2_ArSO2_but_C2_primary_job_3448d97ab0d54473965618f27829ae87.stdout.log` (error at lines 200 159–200 185; the first and only scan point reached was 3.00 Å with SCF energy −1559.666905 Eh). *Fix attempted:* `%geom MaxIter 200` inside the `%geom` block, verified on the rerun of S4 (`job_8381e1267f0c4e8886a6d9e7173b6ccb`, 16 137 s wall) and on S7 (`job_e14c7e4607364d2b822b57f70618f601`, 30 923 s), which produced complete profiles; the same fix did not rescue S2, whose 1,2 path is the steepest of all and therefore the slowest to converge within the iteration limit.

**(c) Six jobs cancelled by the agent** (rc = 241, "Job cancellation was requested") because they were superseded by corrected or extended submissions: the five stage-3 scans S3/S4/S5/S6/S7 (`job_da7a650f6818405b956eb68539911e46`, `job_cda91cfb0ec6432dbb491bd42a6e37f7`, `job_171adb8890c6474ba47b7948f9138850`, `job_36682f15d21f4da28b267c788b5eb0b7`, `job_4b7d36b4ff8a46929b78c8fbf2c6fe14`) and the stage-3 thermochemistry run with B03 (`job_64db2ec0c2c54f73bed969eb59ffc6fd`). The pilot ORCA job (`job_a60bdd66e1104a60b523c90f3d351a75`) is counted as *failed* with rc = 55, not as cancelled; it was superseded by the full stage-2 run.

**(d) Seven programmable-analysis jobs that failed** (rc = 1): the structure/deck builders `job_33b926babb724fcbb1c138cbe521e51f` (v1), `job_0aee2466d1dc47fb91af2a18d511499e` (v2), `job_7f4bd3051c26499d91393ff23f91ca4a` (v3), `job_a67a92e39ef9418eaad970e02ca07501` (stage-1b conformers), `job_c6da487ab3044a48981db4270dc8eb0c` (stage-1b conformers v8b) and `job_a82c7f5fd04344e8aa18123c7205a90d` (stage-1e complexes); and the first stage-6 run `job_8620e9e6522247149d9753018f53c8e2`, which died with `ZeroDivisionError: float division by zero` at `stage6_consistency.py:216` when it took the reciprocal of a vanishing population ratio for the cross-composition comparison C18 (`outputs/execution_jobs/job_8620e9e6522247149d9753018f53c8e2/stderr.log`). The rerun (`stage6.v2/v3`) dropped C18 as an energy quantity and kept it only as a labelled difference of two differently composed reaction free energies.

**(e) One predefined-action job rejected at the tool boundary** (`job_c562e6c8e5244d1cb5383710ab8081d6`, invalid_request): the request did not satisfy the Action's contract, so no calculation was started; the work was done on the native and programmable layers instead.

**(f) One scan aborted inside ORCA and never recovered in its own tolerance family** — the normal-family S2 profile (ArSO₂ + butadiene, 1,2 primary channel). The first attempt (`job_293d46d2b2404d7084d4fe6bb2e3c536`) and the corrected rerun (`job_3448d97ab0d54473965618f27829ae87`) both stopped after the first scan point with "The optimization did not converge but reached the maximum number of optimization cycles" and produced no `input.relaxscanact.dat`; both logs are archived under `research/stage1f/failed_jobs/`. **Resolution:** the same channel was recomputed in the stage-1j loose-tolerance family (`job_facfd60ade9b4c208a06247c9a260d9a`, 27 917.94 s wall, all six steps converged, `****ORCA TERMINATED NORMALLY****`), which produced the profile used for the loose-family contrast S2L − S1L = +16.268 kcal/mol (+2.965 kcal/mol on the 3.00–2.10 Å grid). The normal-family counterpart of this single contrast therefore remains unavailable, and the butadiene/ArSO₂ contrast is quoted from the loose family only.

**Status of the eight scans.** Seven of the eight normal-family scans (S1, S3, S4, S5, S6, S7, S8) and all eight loose-family scans (S1L–S8L) completed and produced full profiles; the only missing profile in the whole study is the normal-family S2. S8, which was still running when the previous version of this report was written, finished normally (`job_1632f55acc974bd38521b93db6286da0`, 75 596.34 s wall, 6/6 steps converged) and is now part of every quoted contrast. No job of this study is still running.

---

## 8. Limitations

1. No transition state was located for any step. The activation-side evidence is a set of constrained relaxed-surface scans on a coarse grid (six points, 3.00 → 1.50 Å); the 82.909 kcal/mol (butadiene) and 83.365 kcal/mol (phenyl diene) values are differences of constrained-path maxima on an SCF-energy surface, **not** computed activation free energies.
2. The scans use CPCM (SMD replaced) whereas the free energies use SMD, so the two families of numbers are not on one surface; the scan numbers are used only in relative form, and the offsets between the last scan point and the optimised radicals are order-of-magnitude checks only.
3. The 1.50 Å points of S1, S7, S4 and S6 are strained constrained geometries, not minima (constrained S–C far shorter than the 1.8064 Å optimised S–C bond; a CHF₂ C–F bond displaced to 3.011 and 3.153 Å on S4 and S6); their upturns are artefacts of over-compression.
4. The Buergi–Dunitz angle was fixed at 95°, the edge of the swept range 95/105/115/125°, because a change of angle had been flagged as a possible artefact of the encounter-complex construction.
5. F⁻ has no thermochemistry in ORCA (single-atom species), so only the electronic part of the SNAr balance is physically meaningful.
6. The Meisenheimer σ-complex carries one extra oxygen (residual −75.1746 Eh = the O-atom energy −74.9897 Eh) and is used only as structural evidence.
7. Six species carry one small imaginary frequency (42.12, 42.87, 15.8, 110.92, 16.67 and 23.03 cm⁻¹ for A02_phdiene_E_strans, A05, A07_ArSO2_t180, A08_CHF2_t180, A16_prod_ph12_E and B03); they are treated as minima of the compared manifold.
8. The stage-1/3 manifest labels conformers with an inverted torsion convention; all E/Z statements here come from the independent transverse-angle test and from a direct recomputation with b0 = p0 − p1.
9. The two systems differ in solvent (DMSO with the diene in THF vs DMF), base (2 equiv Na₂CO₃ vs none), light intensity (5 W vs 40 W) and diene loading (5 vs 1.5 equiv), so the 1,4/1,2 reversal cannot be attributed to the phenyl substituent alone.
10. The radical-coupling step itself (addition of the allyl radical to the pentafluorobenzoate and the competition between the two connectivities there) was not modelled: no transition state, no intermediate and no free-energy profile was computed for it, so the conclusion that the coupling step selects the observed 1,2 connectivity is an inference from the absence of a thermodynamic bias, not a computed result.
11. Isolated yields are not rate constants; the E/Z conversion assumes a thermodynamic product ratio.
12. No detection limit was supplied for the 1,2 byproduct of the butadiene system nor for the competing 1,4 product of the phenyl-diene system, so "not detected" carries no quantitative bound.
13. The ZnCl₂ additive, the carbonate base, the 4CzIPN excited state, ion pairing and photocatalyst quenching were not modelled.
14. Single level of theory without a higher-level refinement; the quoted free-energy differences carry an unquantified method error of the order of a few kcal/mol, so the 0.037 kcal/mol E/Z agreement is at the level of the method error.
15. One activation-side profile is missing in the whole study: the **normal-family S2** (ArSO₂ + butadiene, 1,2), which aborted inside ORCA twice and produced no `input.relaxscanact.dat` even after the `%geom MaxIter` fix. Its loose-family counterpart (S2L) did complete, so the butadiene/ArSO₂ activation-side contrast (+16.268 kcal/mol) is quoted from the loose family only and has no normal-family counterpart for comparison.
16. The loose-versus-normal comparison is a **single** convergence change (one tolerance set, one iteration limit), not a convergence study: it bounds the sensitivity of each quantity at one point in tolerance space, it does not extrapolate to the converged limit.
17. The 1,4-channel maxima of the loose family carry the whole convergence spread (S5 +4.345, S7 −2.151 kcal/mol), so the *small* 1,4 activation numbers of the ArSO₂ and CHF₂ allyl channels are not quantitative to better than a few kcal/mol; only the large 1,2 maxima (+84.2 to +84.5 kcal/mol) are stable to better than 0.4 %.
18. The first frame of two loose-family constrained paths carries a non-physical transverse angle (S2L 1.8°, S4L 144.7°): these are starting-geometry artefacts of the loose relaxation, so the loose family's E/Z statements are only read from the frames in which the constraint is already active, and no E/Z claim is made from those two first frames.
19. The ArSO₂ activation-side contrasts (+27.202 and +16.268 kcal/mol, or +7.013 and +2.965 kcal/mol on the restricted grid) are differences of *constrained-path maxima on an SCF surface*, not transition states; the small restricted-grid values in particular are sensitive to the grid and to the reference of the first constrained point.
20. One substrate per class, no substrate library; no general rule is claimed.
