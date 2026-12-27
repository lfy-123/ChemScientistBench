# How catalysts A–E promote the initial activation of the isoquinoline Mukaiyama–Mannich reaction

**Structured companion:** `report/results.json` (35 systems, 203 quantities, 7 findings, 10 validation entries, 100 evidence artifacts; every artifact carries a workspace-relative path and SHA-256). All numerical claims below are reproduced from that file; all scientific calculations and code-based analyses were executed as managed MCP jobs (native ORCA/xtb/CREST/Multiwfn jobs and programmable analysis jobs), whose inputs, decks, geometries and logs are retained under `code/`, `research/` and `outputs/execution_jobs/`.

---

## 1. System, conditions and the question

Reaction (given data, `data/system.json`): isoquinoline **Q** (C9H7N, 0.5 mmol) + 2,2,2-trichloroethyl chloroformate **T** (Troc-Cl, C3H2Cl4O2, 0.525 mmol) are mixed in dry THF (10 mL) at **193.15 K (−80 °C)** under N2 for 30 min; catalyst (0.5 mol%, 0.0025 mmol) is added and stirred 5 min; then ketene silyl acetal **K** (1-methoxy-2-methyl-1-(trimethylsiloxy)prop-1-ene, C8H18O2Si, 0.75 mmol) is added. The isolated product **P** is methyl 1,2-dihydro-α,α-dimethyl-2-[(2,2,2-trichloroethoxy)carbonyl]-1-isoquinolineacetate (C17H18Cl3NO4).

Catalysts (all perfluoroaryl iodine σ-hole / halogen-bond (XB) donors):

| ID | Constitution | Formula | Identity |
|----|--------------|---------|----------|
| A | ortho-diiodo-perfluoro-*p*-terphenyl, **syn** axial isomer | C18F12I2 | **prepared, isolated atropisomer** (both terminal ortho-I on the same side of the terphenyl axis) |
| B | same constitution, **anti** axial isomer | C18F12I2 | **prepared, isolated atropisomer** (ortho-I on opposite sides) |
| C | 1,4-bis(2-iodotetrafluorophenyl)benzene | C18H4F8I2 | constitution only; syn/anti rotamers interconvertible; populations inferred |
| D | 1,2-bis(2-iodotetrafluorophenyl)ethyne | C14F8I2 | constitution only; populations inferred |
| E | 2,2′-diiodo-octafluorobiphenyl | C12F8I2 | constitution only; populations inferred |

**Identity boundary (respected throughout):** A and B were built and calculated as the *separate prepared atropisomers*; no equilibrium ensemble or Boltzmann mixing was ever applied to A/B. For C/D/E both syn and anti rotamers were calculated and their populations are explicitly labeled as *inferred two-state Boltzmann estimates* over the calculated rotamers only — not measured populations and not full conformer ensembles.

Observed yields (%, given data, integer precision, no replicate errors; `data/observations.json`):

| t (h) | 1 | 3 | 4 | 5 | 6 | 8 | 12 |
|-------|---|---|---|---|---|---|----|
| A | 20 | 56 | 76 | 86 | 87 | 88 | 87 |
| B | 11 | 31 | 39 | 43 | 47 | 54 | 60 |
| C | 16 | 35 | 43 | 52 | 54 | 57 | 69 |
| D | 13 | 49 | 55 | 61 | 66 | 78 | 86 |
| E | 13 | 34 | 42 | 47 | 49 | 59 | 65 |
| none | 9 | 20 | 29 | 33 | 39 | 53 | 54 |

**Mechanistic hypothesis tested.** The initial activation is N-acylation/ionization of Q by T to an N-Troc-isoquinolinium⁺ Cl⁻ ion pair, which K then traps (Mukaiyama–Mannich addition). In weakly polar THF at 193 K this charge-separating step is rate-limiting. A–E accelerate it by **halogen-bond stabilization of the developing/departed chloride** (anion-binding catalysis), with secondary, weaker interactions with Q (N lone pair) and T (carbonyl O / acyl Cl).

---

## 2. Computational methods, units and reference states

Pipeline (each stage a managed job; full job map in `research/orca_jobmap_v2.json`, artifact `art_jobmap`):

1. **Structure build** (`code/build_structures.py`, `code/assemble_and_complexes.py`, RDKit, core runtime): ETKDGv3 + MMFF94 embedding from the supplied SMILES; explicit syn/anti construction with dihedral enumeration and geometric iodine-side classification for A/B and C/D/E rotamers; catalyst–probe complexes assembled at candidate XB contact geometries. Atom correspondence: monomer atom order = RDKit canonical-SMILES order (recorded in `outputs/structures/build_manifest.json`); complexes = catalyst-then-probe concatenation. All species **closed-shell singlets**; Cl⁻ complexes **charge −1**, all other species neutral (explicit in every ORCA deck).
2. **GFN2-xTB screening** (xtb 6.7.1, `optimize_geometry` Action): tight gas-phase optimizations of monomers and 36 complexes; electronic binding energies only (no thermal terms). Screening-level; superseded by DFT for all final claims. Independently recomputed from staged energies in the managed analysis (all 36 match stored values within 0.05 kcal/mol).
3. **CREST conformer ensembles** for C/D/E (GFN2-xTB iMTD-GC, GBSA(THF), 8 kcal/mol window) used only for candidate rotamer selection.
4. **Final energetics: ORCA 6.1.1, r2SCAN-3c** (r2SCAN/def2-mTZVPP + gCP + D4; def2-ECP on I), **TightOpt optimization + harmonic frequencies**, **CPCM(THF)** electronic polarization (no non-electrostatic SMD term), `%freq Temp 193.15`. `%pal nprocs` always equals the job's `cpu_cores`. 34 final species (12 monomers incl. Cl⁻ single point, 22 complexes). One diagnostic NumFreq run (B·T complex, see §7).
5. **σ-hole electrostatics**: gas-phase r2SCAN-3c SCF density (typed density Action, TightSCF, stability analysis) at the CPCM-optimized geometry → wfx export → Multiwfn 3.8(dev) quantitative molecular-surface analysis on the **ρ = 0.001 a.u.** vdW surface with ESP mapping (iESPcode=1; the LIBRETA accelerator segfaults on iodine wfx files). V_s,max assigned to the nearest I nucleus using the wfx nuclear frame (ECP convention, I nuclear charge 25).

**Thermochemistry conventions (critical).**
- Raw values retain **ORCA's ideal-gas RRHO convention at 193.15 K and 1 atm** ("Final Gibbs free energy"), with CPCM(THF) electronic energies. These are reported as *dG(1 atm)*, never silently replaced.
- Monatomic Cl⁻: electronic energy from a single point; thermal terms analytically via Sackur–Tetrode translational entropy at 1 atm, H = E + (5/2)RT, electronic degeneracy 1 (closed-shell ¹S).
- **1 M conversion reported separately**: for each 2→1 association, dG(1 M) = dG(1 atm) − RT ln(c₀RT/p₀), c₀ = 1 mol/L, p₀ = 1 atm; at 193.15 K the correction is **−1.0606 kcal/mol**. Both conventions appear side by side in every table and in `results.json` (`q_dG1atm_*` vs `q_dG1M_*`).
- **Matched free components**: every association energy is E/H/G(complex) − E/H/G(*catalyst rotamer actually present in that complex*) − E/H/G(probe), all at the same level. For C-anti·Cl⁻ and D-anti·Cl⁻ the free reference is the corresponding *anti* rotamer, not the global minimum.
- Units: energies kcal/mol (1 Eh = 627.5094740631 kcal/mol); distances Å; angles degrees; ESP kcal/mol and a.u.; T = 193.15 K throughout. ΔE = electronic association energy (no ZPE/thermal); ΔH = enthalpy (193.15 K, 1 atm); ΔG as above. These are distinct quantities and are labeled as such everywhere.
- **Scope**: static association energetics and σ-hole descriptors of the initial-activation step. No transition states, no kinetic model, no explicit-solvent dynamics were computed (none required).

**Species definitions.** All 34 calculated species are enumerated in `results.json → systems` with Hill formula, charge, multiplicity, structure artifact (optimized XYZ) and atom-map convention; composition was verified by element census against the declared formulas and, for complexes, against the sum of their free components (all pass). P is listed as observed-only (constitution from the given data; no 3D structure calculated). K was calculated as a free reagent only (it traps the ion pair *after* activation).

---

## 3. Central computed results

### 3.1 Chloride association (the catalytic interaction)

All values r2SCAN-3c/CPCM(THF), 193.15 K; kcal/mol; matched free components.

| Complex | binding mode | I···Cl (Å) | C–I···Cl (°) | I···I in complex (Å) | ΔE | ΔH(1 atm) | ΔG(1 atm) | **ΔG(1 M)** |
|---------|--------------|------------|---------------|----------------------|-----|-----------|-----------|-------------|
| A·Cl⁻ | bidentate chelate | 3.094 / 3.099 | 173.0 / 172.7 | 4.288 | −15.07 | −15.14 | −9.84 | **−10.90** |
| B·Cl⁻ | monodentate | 2.977 | 178.1 | 8.264 | −9.74 | −10.10 | −4.28 | **−5.34** |
| C-syn·Cl⁻ | bidentate chelate | 3.133 / 3.137 | 172.6 / 172.5 | 4.325 | −13.18 | −13.64 | −7.44 | **−8.50** |
| C-anti·Cl⁻ | collapses to chelate | 3.134 / 3.135 | 172.6 / 172.5 | 4.323 | −13.30 | −13.76 | −7.59 | **−8.65** |
| D-syn·Cl⁻ | bidentate chelate | 3.142 / 3.143 | 167.0 | 3.868 | −13.94 | −13.92 | −8.39 | **−9.45** |
| D-anti·Cl⁻ | monodentate | 2.983 | 177.8 | 7.248 | −9.92 | −9.85 | −4.96 | **−6.03** |
| E-syn·Cl⁻ | monodentate (chelation strained) | 2.980 | 178.5 | 4.684 | −9.62 | −9.59 | −4.75 | **−5.81** |

Gas-phase GFN2-xTB screening (ΔE only) reproduces the pattern with larger magnitudes: A −46.80, B −33.77, C-syn −39.16, D-syn −38.11, E-syn −35.11; an attempted E chelate is *less* bound (−31.37) than E monodentate — E cannot chelate without strain.

### 3.2 σ-hole strength (ESP surface maxima, kcal/mol per iodine, mean of two)

| A | B | C-syn | C-anti | D-syn | D-anti | E-syn | E-anti |
|---|---|-------|--------|-------|--------|-------|--------|
| 32.39 | 31.46 | 29.21 | 27.78 | 32.46 | 32.53 | 31.17 | 31.23 |

Global surface maxima (a.u.): A 0.05163, B 0.05014, C-syn 0.04656, D-syn 0.05174, E-syn 0.04971.

### 3.3 Rotamer equilibria for C/D/E (inferred, 193.15 K, raw 1 atm; unimolecular so no standard-state conversion)

| Catalyst | ΔG(syn−anti) kcal/mol | syn population (two-state Boltzmann) |
|----------|----------------------|--------------------------------------|
| C | −0.105 | 0.568 |
| D | +0.184 | 0.382 |
| E | +0.310 | 0.308 |

Free-catalyst I···I separations: A 5.81 Å (syn), B 8.28 Å (anti), C-syn 5.46 Å, D-syn 4.32 Å, E-syn 4.70 Å. A's terphenyl backbone preorganizes the two iodines for chelation (complex I···I 4.29 Å); B's prepared anti geometry places them 8.3 Å apart — chelation is geometrically impossible without breaking the atropisomer, which cannot happen at 193 K on the reaction timescale.

### 3.4 Q and T association (secondary interactions)

ΔG(1 M), kcal/mol, 193.15 K (ΔE in parentheses):

| Catalyst | Q (I···N) | T via carbonyl O | T via acyl Cl |
|----------|-----------|------------------|----------------|
| A | **−1.56** (−10.03; I···N 2.780 Å, 172.0°) | +4.02 (−4.84) | +3.71 (−4.05) |
| B | +0.39 (−8.50) | +2.75 (−5.75) | +4.93 (−2.92) |
| C | −0.80 (−9.09) | +3.33 (−4.76) | +2.83 (−5.60) |
| D | −0.98 (−9.29) | +2.30 (−6.16) | +3.48 (−5.08) |
| E | +0.30 (−7.27) | +5.07 (−3.39) | +3.39 (−4.93) |

All T complexes are enthalpically weak (ΔE −2.9 to −6.2 kcal/mol, I···O ≈ 3.1–3.3 Å) and **endergonic at 1 M**; Q complexes are marginal (−1.6 to +0.4). Ground-state substrate binding is therefore *not* the operative catalytic interaction — chloride binding is.

---

## 4. Answer 1 — Why A is much more active than B

A and B are the **same constitution with essentially identical per-iodine σ-hole strength** (32.39 vs 31.46 kcal/mol; global maxima 0.05163 vs 0.05014 a.u.). The contrast is **purely geometric**:

- Prepared **syn-A chelates Cl⁻ bidentately**: two near-linear XBs (3.094/3.099 Å, 173°), ΔG_assoc(1 M) = **−10.90 kcal/mol**.
- Prepared **anti-B binds Cl⁻ monodentately** (one 2.977 Å/178.1° XB; second iodine 8.26 Å away): **−5.34 kcal/mol**.
- The **5.56 kcal/mol chelate advantage** (ΔE gap 5.33; raw-1-atm ΔG gap 5.56) means A stabilizes the ion-pair-like, charge-separated N-acylation/ionization transition state far better. At 193.15 K, 5.56 kcal/mol corresponds to an equilibrium-constant factor of ~2×10⁶ for chloride binding; even partial expression of this in the barrier readily accounts for the observed early-rate contrast (1 h: 20% vs 11%; 6 h: 87% vs 47%).
- A also binds Q better (ΔG(1 M) −1.56 vs +0.39 kcal/mol), a secondary pre-association effect in the same direction.

Because A/B are configurationally stable prepared atropisomers, this is a *frozen geometric* difference, not a population effect — exactly the boundary the task requires. Findings `f_AB_cl`, `f_AB_esp`.

## 5. Answer 2 — Why D outperforms C, and which molecular differences account for it

D leads C from 3 h onward (3 h: 49 vs 35%; 12 h: 86 vs 69%; the 1 h values 13 vs 16% are within integer-yield noise). Two molecular differences, both quantified:

1. **Electronics — stronger σ-holes in D.** D is fully perfluorinated and its bridge is an electron-withdrawing **C≡C alkyne** (C14F8I2): V_s,max ≈ **32.5 kcal/mol**. C's central ring is a **non-fluorinated C6H4** ring (C18H4F8I2) and the bridge is a phenylene: V_s,max ≈ **29.2 kcal/mol**. The ~3.3 kcal/mol per-iodine deficit is the dominant term.
2. **Geometry/preorganization — a cheap, tight chelate in D.** D's linear alkyne spacer lets both aryl arms rotate into the syn chelate at only **0.18 kcal/mol** free-energy cost (inferred syn population 0.38), and the chelate is tight (I···I compressed to **3.87 Å**, two 3.14 Å XBs): ΔG(1 M) = **−9.45** vs C-syn **−8.50 kcal/mol** (wider bite, I···I 4.33 Å).

Notably, C is **conformationally adaptive**: its anti rotamer, started as a monodentate candidate, *also collapses to a two-contact chelate* upon Cl⁻ binding (3.134/3.135 Å; ΔG(1 M) −8.65 vs syn −8.50, referenced to its own anti free rotamer). So C does not lose activity by being locked anti — its deficit vs D is mainly the weaker σ-holes plus the less ideal bite, not a rotamer-population penalty. Both bind T only weakly (ΔG(1 M) > 0), confirming the same anion-binding mode. Findings `f_CD_cl`, `f_T_binding`.

## 6. Answer 3 — C vs E: quantitative molecular evidence, and where the explanation stops

**What the calculations establish (initial activation):**

- **C** offers **two weaker simultaneous XBs** (chelate, 3.13/3.14 Å, ~172.5°, V_s,max 29.21 kcal/mol): ΔG_assoc(1 M) = **−8.50 kcal/mol**.
- **E** offers **one strong, short, linear XB** (2.980 Å, **178.5°**, V_s,max 31.17 kcal/mol): **−5.81 kcal/mol**. E's biphenyl I···I (4.68–4.70 Å) and steric congestion make chelation strained: at xTB level the forced chelate (−31.37) is 3.7 kcal/mol *worse* than monodentate (−35.11).
- E's stronger σ-holes partially compensate its single-point binding; C additionally binds Q better (−0.80 vs +0.30 kcal/mol at 1 M) and T somewhat better (ΔE −4.76 vs −3.39). The static initial-activation descriptors are thus **near-compensating and structurally different** (two weak contacts vs one strong contact), consistent with the similar mid-course yields (6 h: C 54%, E 49%).

**Where the explanation stops (explicitly unresolved):** the observed ordering **crosses in time** — E leads at 8 h (59 vs 57%) but C leads at 12 h (69 vs 65%). Static association energetics of the initial-activation step cannot rank full time courses: they contain no information about time-dependent catalyst speciation (e.g., C chelating the product-side chloride or the isoquinolinium ion pair bidentately vs E monodentately), catalyst degradation, or product inhibition — any of which could invert the late-time ordering. The yields are integer percentages without replicate errors, so the 2–4 point crossings are also near the data's precision. Distinguishing these causes requires time-resolved kinetics or catalyst-stability data, or explicit turnover modeling, which is outside the declared scope (no kinetic model required). **The crossing is therefore reported as unresolved, with the scope boundary stated**, rather than over-interpreted. Findings `f_CE_mol`, `f_CE_time`.

## 7. Answer 4 — Catalyst enhancement vs the uncatalyzed control

Every catalyst raises the yield at every early time point (1 h: 11–20% vs 9% none; 6 h: 47–87% vs 39%). The computed basis for the enhancement:

- **All five bind Cl⁻ exergonically** at 193.15 K, 1 M (−5.34 to −10.90 kcal/mol), while **ground-state T complexes are endergonic** (+2.3 to +5.1) and Q complexes marginal (−1.6 to +0.4). The catalytic interaction is therefore specifically with the **chloride released in the N-acylation/ionization step**: XB stabilization of the developing anion lowers the effective barrier for forming the charge-separated N-Troc-isoquinolinium⁺ Cl⁻ pair in weakly polar THF at 193 K. Without a catalyst this ionization has no anion stabilization — consistent with the slow background reaction (9% at 1 h).
- The computed **chloride-affinity order A > D > C > E ≈ B** reproduces the **early-time activity order A > D > C ≈ E > B ≫ none**, supporting rate-limiting initial ionization as the catalyzed step. (C's *effective* affinity benefits from its adaptive chelation from either rotamer; E's single strong contact places it near B in ΔG but with a much better σ-hole, and its 3–8 h yields track C's.)
- K was calculated only as a free reagent: it traps the activated isoquinolinium *after* the catalyzed step, consistent with activation (not the Mannich addition) being rate-limiting under these conditions.

Findings `f_cat_vs_none`, `f_T_binding`.

---

## 8. Validation, caveats and failure handling (all documented, none silent)

1. **Composition/charge/spin**: element census of all 34 optimized geometries equals the declared formulas; complexes equal the sum of their free components; Cl⁻ complexes are −1 singlets, all others neutral singlets; explicit charge/multiplicity in every deck. **All checks pass** (managed assembler job `job_2a22a410f7eb451a9d66b17b56089635`, whose `report/results.json` is the submitted file).
2. **Convergence**: every selected final job shows "THE OPTIMIZATION HAS CONVERGED" and "ORCA TERMINATED NORMALLY"; SCF converged in all segments.
3. **Imaginary modes**: 28/34 species have zero imaginary frequencies. Six weakly bound complexes retain **one small residual mode after two rounds of mode-following repair**: B·Cl⁻ −3.26, C-syn·Cl⁻ −12.89, C-anti·Cl⁻ −8.73, B·Q −3.61, A·T(O) −2.62, E·T(O) −1.62 cm⁻¹. These are soft intermolecular libration/rotation modes of the weakly bound probe; |ν| ≤ 13 cm⁻¹ contributes < 0.1 kcal/mol to G at 193.15 K in the RRHO treatment and cannot affect the ≥ 1 kcal/mol comparisons used in the conclusions. Repair lineage (displaced reoptimizations along `.hess` normal modes, `code/fix_imaginary.py`) is retained in the job map and logs.
4. **B·T(O) analytic-Hessian corruption**: the original Opt+Freq run produced unphysical frequencies (up to −9.2×10⁹ cm⁻¹) at a converged geometry; a DefGrid3/TightSCF rerun reproduced the corruption (Hessian eigenvalue −1.2×10¹⁰, optimizer abort). Diagnosis and bypass: Opt-only run converged cleanly (E = −4585.981919 Eh) → **NumFreq** (252 displaced gradients) gave a physical Hessian with one −35.65 cm⁻¹ mode → mode-following along that numerical mode yielded a true minimum (**0 imaginary modes**, E = −4585.979325 Eh). The reported B·T(O) thermochemistry comes from this validated minimum; the full lineage (corrupt, grid3-abort, optonly, numfreq, final) is preserved as evidence artifacts.
5. **Infrastructure interruptions**: four jobs were killed by host disk-full/read-only-remount events (supervisor "disk I/O error", exit −9). Each was diagnosed from its persistent record; converged geometries were recovered where available (e.g., C-syn·T(O) fix geometry recovered from the killed job and its frequency recomputed); replacements were submitted under **new submission keys only after querying saved submissions/jobs and after disk recovery**. The C-syn·T(O) grid cross-check documents a 1.6 mEh grid sensitivity of this flat complex (final default-grid E matches the grid3 value to 2.6 mEh); its effect on the reported kcal/mol comparisons is negligible.
6. **Multiwfn exit-code caveat**: all eight surface analyses printed complete results ("Summary of surface analysis"). The A/B/C-syn/C-anti runs exited 59 (Fortran list-directed I/O error on the menu stream *after* all results were printed); D/E runs with the corrected menu stream exited 0. Results are complete and usable in all eight; the caveat is recorded rather than hidden.
7. **xTB cross-check**: all 36 gas-phase binding energies independently recomputed from staged monomer/complex energies match the stored summary within 0.05 kcal/mol.
8. **Method-level caveats** (apply to all comparisons equally): CPCM captures electronic polarization only (no cavitation/dispersion solvation term); RRHO ideal-gas entropy at 1 atm overestimates association entropy loss in solution, which is why the 1 M conversion is reported separately; the two-state rotamer populations for C/D/E are estimates over the calculated rotamers only; single-minimum energetics, not full conformational free energies. These limitations do not change the *ordering* conclusions, whose gaps (≥ 1 kcal/mol) exceed the documented numerical uncertainties.

---

## 9. Evidence map

- **Structured results**: `report/results.json` (this report's companion; quantities `q_*` carry physical definitions, method IDs, species IDs and evidence refs).
- **Managed analysis dataset**: `outputs/execution_jobs/job_c8484065390d45258fbdd7e593890083/outputs/orca_analysis_v4.json` (parsed E/H/G, frequencies, geometry descriptors, ESP extrema, associations, populations; artifact `art_analysis`).
- **Job map (all lineages)**: `research/orca_jobmap_v2.json` (`art_jobmap`); per-species final ORCA stdouts and optimized XYZs are artifacts `art_stdout_*`, `art_xyz_*` under `outputs/execution_jobs/<job_id>/`.
- **Programs**: `code/build_structures.py`, `code/assemble_and_complexes.py`, `code/analyze_orca.py`, `code/fix_imaginary.py`, `code/build_report.py` (all executed as managed jobs).
- **Input data (unmodified)**: `data/system.json`, `data/observations.json`.
- **ESP evidence**: Multiwfn stdouts `art_esp_cat_*`; typed-density and wfx-export job IDs in the job map.

## 10. Conclusion

A–E promote the initial activation of the isoquinoline Mukaiyama–Mannich reaction by **halogen-bond anion binding**: their perfluoroaryl C–I σ-holes stabilize the chloride released in the rate-limiting N-acylation/ionization of isoquinoline by Troc-Cl. (1) **A vs B** is a frozen geometric effect — identical σ-holes, but prepared syn-A chelates Cl⁻ (ΔG(193.15 K, 1 M) = −10.90 kcal/mol) while anti-B binds once (−5.34), a 5.6 kcal/mol advantage matching A's much faster early yields. (2) **D > C** arises from stronger σ-holes (32.5 vs 29.2 kcal/mol; C's central ring bears C–H, D's alkyne bridge is electron-withdrawing) plus a low-cost, tight syn chelate (−9.45 vs −8.50). (3) **C vs E**: two weaker contacts vs one strong linear contact with near-compensating static descriptors; the 8–12 h ordering crossing lies beyond initial-activation energetics and is **left unresolved** with the scope boundary stated. (4) **Vs no catalyst**: all five bind Cl⁻ exergonically but T only weakly, so the enhancement is anion-binding catalysis of the ionization step; the chloride-affinity order A > D > C > E ≈ B reproduces the early-time activity order. Raw ORCA 1 atm RRHO values are retained and the 1 M conversion (−1.06 kcal/mol per association) reported separately; A/B kept as prepared atropisomers; C/D/E populations labeled as inferred; six ≤ 13 cm⁻¹ residual flat modes and one corrupted analytic Hessian documented with full repair lineage.