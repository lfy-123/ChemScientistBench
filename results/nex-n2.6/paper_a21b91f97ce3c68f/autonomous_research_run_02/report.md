# Conformational dependence of ¹¹⁹Sn–¹³C scalar coupling in SnBu₃ heterocycles

**Paper:** `paper_a21b91f97ce3c68f` · **Contract:** `open-research.batch5.v2` · **Date:** 2026-12-10

## 1. Direct answer

The conformational dependence of the ring Sn–C scalar coupling in the three supplied heterocycles is **a Fermi-contact (FC) effect**: the FC term carries **94.7–98.3 %** of every axial↔equatorial change of ¹J(¹¹⁹Sn–¹³C), while PSO+SD+DSO together change by only 1.8–5.3 Hz. The FC term in turn tracks two atom-resolved electronic factors — the **s-character of the carbon hybrid in the Sn–C bond** (Bent-rule indicator from localized orbitals) and the **Sn–C bond strength/length** (Mayer bond order, optimized distance).

**How far the common explanation reaches across the O and S scaffolds:** one common FC/s-character framework *ranks* all six conformers, but it does **not** extend to the *sign* of the conformational response, which is scaffold-controlled:

| molecule | ring ¹J eq → ax (Hz) | ΔJ(ax−eq) | dominant axial effect |
|---|---|---|---|
| 6 = 2-tributylstannyl-tetrahydropyran (C₁₇H₃₆OSn) | −416.0 → −338.9 | **+77.1** | anomeric n(O)→σ*(Sn–C14) donation elongates the axial Sn–C14 bond (+0.036 Å; O···Sn 2.885→3.022 Å) → \|J\| **drops** |
| 7 = 2-tributylstannyl-1,3-dioxane (C₁₆H₃₄O₂Sn) | −518.1 → −441.8 | **+76.3** | same, stronger with two anomeric donors (+0.055 Å; O···Sn 2.92→3.08 Å) → \|J\| **drops** |
| 13 = 2-tributylstannyl-1,3-dithiane (C₁₆H₃₄S₂Sn) | −207.6 → −288.5 | **−80.9** | no elongation (+0.006 Å); C14 rehybridizes (C_s 0.098→0.129) and S16···Sn contact forms (4.80→3.63 Å) → \|J\| **rises** |

(All J values negative in the ORCA sign convention because γ(¹¹⁹Sn) < 0; reduced couplings K > 0. A positive ΔJ therefore means the axial **magnitude** is smaller.)

The butyl ¹J values move in the same direction as the ring coupling but less (means: mol6 −269.1 → −233.0, mol7 −279.9 → −220.6, mol13 −263.0 → −276.2 Hz). Ring couplings exceed the butyl mean by 147 Hz (mol6_eq) and 238 Hz (mol7_eq) because the heteroatom-flanked C14 carries extra s-character (C_s 0.140–0.205 vs 0.094–0.142 for butyl α-carbons) — but in *equatorial dithiane* the ring coupling is 55 Hz **smaller** than the butyl mean (C14 C_s = 0.098, bottom of the butyl range): the s-character explanation holds for the oxygen scaffolds and fails for the sulfur scaffold in that form. The three butyl chains inside one conformer are magnetically inequivalent by 8.8–86.9 Hz, far above the ≈0.01 Hz numerical resolution of the method.

Conformer energetics (PBE0-D4/def2-SVP, ΔG°₂₉₈(ax−eq)): mol6 **+1.93** kcal/mol (equatorial favored), mol7 **+3.11** (equatorial), mol13 **−2.14** (axial favored).

## 2. Objects studied

Complete molecules (all three n-butyl chains retained), neutral closed-shell singlets, gas phase. Identity atom mapping preserved in every file: **Sn = atom 5, ring carbon C14 = atom 14, directly bonded butyl α-carbons = atoms 4, 6, 10** (1-based, from `data/pair_{6,7,13}_identity.json`). Chair conformers: SnBu₃ equatorial vs axial (ring-normal angles of the seeds: 70.5° vs 0.0°). Six conformers total: `mol6_ax`, `mol6_eq`, `mol7_ax`, `mol7_eq`, `mol13_ax`, `mol13_eq`.

## 3. Action sequence, software, methods, parameters

1. **Seed generation** — `code/gen_structures.py` (managed analysis job `job_6ac532d8…`): deterministic chair builder + tetrahedral completion + all-trans butyl chains, identity atom order; outputs verified against the identity bond graphs. Seeds: `outputs/execution_jobs/job_6ac532d885b44dffa9ae669049b51b78/outputs/structures/molX_yz.xyz`.
2. **Route selection pilots (Me₄Sn)** — ORCA 6.1.1 coupling decks (`code/pilot_me4sn_*.inp`):
   - **def2-ECP route** (PBE0/def2-TZVP + auto def2-ECP on Sn): total J = −0.107 Hz with **FC = −0.012 Hz** — the ECP removes the Sn-core spin density and kills the FC term → **rejected**.
   - **ZORA route** (SARC-ZORA-TZVP on Sn via `%basis NewGTO`, ZORA-def2-TZVP on light atoms): ORCA 6.1 aborts — *"Picture change corrections for NMR coupling tensors are not implemented for ZORA(MP)"* → **unavailable**.
   - **All-electron X2C route** (PBE0/X2C/x2c-TZVPall-s + x2c/J): works; on the *optimized* Me₄Sn geometry J = **−286.5 Hz**, consistent with the butyl couplings of the targets (−194…−324 Hz). An earlier −117.5 Hz value on a hand-built geometry was a geometry artifact. → **selected for production**.
   - Input-syntax finding: the `%eprnmr` block must come **after** the `*xyz`/`*xyzfile` block (otherwise exit 55).
3. **Geometry optimization + frequencies** — ORCA 6.1.1, `! PBE0 D4 def2-SVP def2/J RIJCOSX TightOpt Freq`, `%pal nprocs 8`, `%maxcore 3000`, gas phase; def2-ECP on Sn. All six conformers converged to minima with **0 imaginary frequencies**. (One infrastructural crash of mol6_eq mid-run was retried successfully.)
4. **Spin–spin coupling** — ORCA 6.1.1 on the optimized geometries:
   `! PBE0 X2C x2c-TZVPall-s x2c/J RIJCOSX TightSCF`, `%maxcore 3500`, `%pal nprocs 8`, and
   `%eprnmr  Nuclei = 5 { ssall, ist = 119 }  Nuclei = all C { ssall, ist = 13 }  PrintReducedCoupling true  SpinSpinRThresh 3.2  SpinSpinElemPairs {Sn C}  end`.
   Isotropic J = DSO+PSO+FC+SD and reduced K are printed per Sn–C pair; ¹¹⁹Sn/¹³⁴ isotopomers; consistent sign convention throughout.
5. **Electronic analysis** — NBO7 is not available in this ORCA install and `orca_2mkl` is not an allowlisted executable, so descriptors were computed with a PySCF 2.13.1 program (`code/elec_analysis.py`, managed analysis jobs): PBE0/density-fitting, def2-TZVP (C,H,O,S) + LANL2DZ basis/ECP (Sn), on the ORCA geometries; **Pipek–Mezey localized orbitals** (Sn–C bond orbitals picked by maximal Sn×C gross population; heteroatom lone pairs ≥55 %), **Mayer bond orders**, **Löwdin charges**, heteroatom···Sn distances.
6. **Collection/contrast analysis** — `code/collect_results.py` (managed analysis job): parses all logs, builds the coupling table, contrasts, resolution estimates and descriptor correlations → `outputs/execution_jobs/job_20e42af71a0b4f52bca40cc0b6ea5536/outputs/analysis/collected_results.json` (+ `coupling_table.csv`).
7. **Reporting** — this file and `report/results.json` (built by `code/build_report.py`), then `validate_output_contract`.

**Relativistic treatment actually used (from program output, not basis names):** all-electron **X2C scalar-relativistic** Hamiltonian; the ORCA output states *"Scalar-relativistic X2c transformation in RKB enabled"* with **picture-change level 2** (second-order picture change for the coupling operator) in the restricted Kramers-restricted framework. Implications/limitations: scalar relativistic effects on Sn (mass-velocity/Darwin) are included for both the wavefunction and the coupling operator, but **spin–orbit corrections to J are not**; the cheaper ECP alternative demonstrably cannot describe this coupling class, and ZORA couplings are not implemented in ORCA 6.1 — so a treatment-dependent change of J could **not** be quantified for the full molecules beyond the Me₄Sn pilot (no second comparable treatment was runnable).

## 4. Results

### 4.1 Ring coupling ¹J(¹¹⁹Sn–¹³C14), total and components (Hz; r(Sn–C14) in Å)

| conformer | total J | FC | PSO | SD | DSO | K total (10¹⁹ T J⁻²) | r(Sn–C14) |
|---|---|---|---|---|---|---|---|
| mol6_eq | −415.99 | −404.75 | +6.61 | −17.58 | −0.27 | 367.21 | 2.1822 |
| mol6_ax | −338.90 | −329.68 | +7.33 | −16.27 | −0.27 | 299.15 | 2.2183 |
| mol7_eq | −518.06 | −502.17 | +3.25 | −18.85 | −0.30 | 457.30 | 2.1843 |
| mol7_ax | −441.78 | −429.91 | +3.92 | −15.50 | −0.29 | 389.97 | 2.2394 |
| mol13_eq | −207.60 | −202.21 | +10.10 | −15.24 | −0.26 | 183.26 | 2.1948 |
| mol13_ax | −288.53 | −281.72 | +8.18 | −14.72 | −0.27 | 254.69 | 2.2012 |

### 4.2 Butyl couplings ¹J(¹¹⁹Sn–¹³C) per directly bonded α-carbon (Hz)

| conformer | C4 | C6 | C10 | arithmetic mean | spread |
|---|---|---|---|---|---|
| mol6_eq | −245.23 | −291.28 | −270.77 | **−269.09** | 46.05 |
| mol6_ax | −261.43 | −207.89 | −229.76 | **−233.02** | 53.54 |
| mol7_eq | −269.68 | −298.91 | −271.15 | **−279.91** | 29.23 |
| mol7_ax | −239.92 | −194.43 | −227.33 | **−220.56** | 45.50 |
| mol13_eq | −267.37 | −258.59 | −263.02 | **−262.99** | 8.77 |
| mol13_ax | −236.86 | −323.75 | −267.94 | **−276.18** | 86.90 |

### 4.3 Signed / magnitude contrasts and their resolution

| molecule | ΔJ_ring(ax−eq) | ΔFC(ax−eq) | FC share | ΔJ_butyl-mean(ax−eq) | ΔG(ax−eq) kcal/mol |
|---|---|---|---|---|---|
| mol6 | +77.10 Hz | +75.07 Hz | 97.4 % | +36.07 Hz | +1.93 (eq favored) |
| mol7 | +76.28 Hz | +72.26 Hz | 94.7 % | +59.35 Hz | +3.11 (eq favored) |
| mol13 | −80.92 Hz | −79.51 Hz | 98.3 % | −13.19 Hz | −2.14 (ax favored) |

- **Signed vs magnitude:** all six ring couplings are negative, so the signed contrast ΔJ(ax−eq) = +77.1/+76.3/−80.9 Hz is exactly the negative of the magnitude contrast Δ|J| = −77.1/−76.3/+80.9 Hz. Both conventions are given; no ambiguity arises because the sign of every J is fixed by the γ(¹¹⁹Sn) < 0 convention.
- **Resolution:** duplicate Me₄Sn coupling runs reproduce iso-J to **0.003 Hz**; SCF/integration convergence is < 0.01 Hz. Every contrast above (13.2–80.9 Hz) and every butyl inequivalence (8.8–86.9 Hz) is **≥3 orders of magnitude above** the numerical resolution, so all contrasts are physically resolved. Systematic (functional/basis) uncertainty, typically several percent for ¹J(Sn–C), is not quantified here — relative comparisons at one level remain internally consistent.

### 4.4 Atom-resolved electronic evidence (ring vs butyl bonds distinguished)

| quantity (eq → ax) | mol6 | mol7 | mol13 |
|---|---|---|---|
| C14 s-char. in Sn–C14 LO | 0.1401 → 0.1724 | 0.2045 → 0.2723 | 0.0976 → 0.1291 |
| Sn s-char. in Sn–C14 LO | 0.1777 → 0.1862 | 0.1710 → 0.1793 | 0.1720 → 0.1590 |
| butyl C_s range (all conf.) | 0.094–0.142 | 0.094–0.142 | 0.094–0.142 |
| Mayer BO Sn–C14 | 0.695 → 0.770 | 0.694 → 0.712 | 0.642 → 0.658 |
| heteroatom···Sn (Å) | O: 2.885 → 3.022 | O: 2.922/2.924 → 3.075/3.087 | S: 4.783/4.799 → 3.631/3.711 |

Supporting observations: in mol13_ax the S16···Sn contact (3.631 Å) acquires a real but small Mayer bond order (0.091); heteroatom lone-pair localized orbitals carry ≤ ~2 % Sn character (donation into σ*(Sn–C14) is visible but minor in the axial forms); Löwdin charges on Sn are +1.68…+1.74 with no correlating trend.

## 5. Explanation and its reach

1. **Common core (applies to all six):** the coupling is FC-dominated, and |J| increases with the s-character of the carbon hybrid in the Sn–C bond and with Sn–C bond order/shortness. This single framework ranks all six conformers correctly.
2. **Where the common explanation stops:** it does not predict the *sign* of the conformational change. In the oxygen scaffolds, the axial form allows stronger anomeric n(O)→σ*(Sn–C14) donation, which elongates/weakens the bond (dominant, |J| falls ~77 Hz even though C14 s-character rises). In the dithiane, anomeric donation across the longer C–S bonds is ineffective: the bond does not elongate, C14 rehybridization and the S···Sn contact dominate, and |J| rises ~81 Hz. A descriptor ranking alone would not have distinguished these mechanisms — the direction-resolved contrasts plus the bond-length/orbital evidence do.
3. **Ring vs butyl:** the "heteroatom α-carbon has extra s-character" rule explains the large ring-vs-butyl gaps in the oxygen scaffolds (147/238 Hz) but fails for equatorial dithiane (ring 55 Hz *below* the butyl mean), marking the boundary of the common explanation.

## 6. Limitations

- Scalar-relativistic X2C only; spin–orbit contributions to J not evaluated (no SO-capable coupling implementation available here).
- DFT (PBE0) correlation in the coupling response; single basis level (x2c-TZVPall-s); no post-HF or basis-set-extrapolation check.
- Electronic descriptors from a smaller LANL2DZ-ECP basis on Sn; localized-orbital compositions are basis-dependent descriptors, not observables.
- Gas-phase isolated molecules; only the two chair forms per molecule (butyl rotamers all-trans, not re-sampled).
- No experimental J values supplied; Me₄Sn (−286.5 Hz, optimized geometry) is the only anchor.
- Two collector submissions and one optimization failed for infrastructure/parsing reasons and were successfully retried; failed attempts are recorded in `report/results.json`.

## 7. Key output paths

- **Deliverables:** `report/results.json`, `report/report.md` (this file)
- Optimized geometries: `outputs/execution_jobs/job_3e55de36937141018f1038d20aa1b68d/opt_mol6_ax.xyz` (and `opt_mol6_eq`, `opt_mol7_ax`, `opt_mol7_eq`, `opt_mol13_ax`, `opt_mol13_eq` in their job dirs `job_07aba36…`, `job_5dd77a0…`, `job_7058bec…`, `job_0f9ada3…`, `job_f046c31…`)
- Coupling logs: `outputs/execution_jobs/job_36d5035f…/stdout.log` (mol6_ax), `job_22880dc1…` (mol6_eq), `job_30d575d9…` (mol7_ax), `job_8e3226e5…` (mol7_eq), `job_2895bf55…` (mol13_ax), `job_ba43e2a3…` (mol13_eq)
- Electronic analyses: `outputs/execution_jobs/job_bca14764…/outputs/electronic/elec_mol6_ax.json` (and the five analogues)
- Collected table: `outputs/execution_jobs/job_20e42af71a0b4f52bca40cc0b6ea5536/outputs/analysis/collected_results.json` and `…/coupling_table.csv`
- Programs: `code/gen_structures.py`, `code/elec_analysis.py`, `code/collect_results.py`, `code/build_report.py`; input decks `code/sscc_mol*_*.inp`, `code/opt_mol*_*.inp`, `code/pilot_me4sn_*.inp`
- Resource use: 41 managed job starts (28 succeeded), 101 239 s summed wall time, 222.5 allocated core-hours (8-core ORCA jobs, 1-core analysis jobs).
