# Conformational dependence of tin–carbon scalar coupling in three SnBu3 heterocycles

**Research question.** What electronic factors explain the conformational dependence of tin–carbon scalar coupling across the three supplied heterocycles (pair 6, C17H36OSn; pair 7, C16H34O2Sn; pair 13, C16H34S2Sn), and how far does a common explanation apply across the oxygen and sulfur scaffolds?

**Direct answer.** The conformational dependence is a *Fermi-contact effect modulated by Sn–C bond length*. Axial placement of the SnBu3 group (Sn–C14 bond 21–26° from the ring-plane normal) shortens the three butyl Sn–C bonds and makes their one-bond couplings 141–300 Hz more negative than in the equatorial conformers (58–71°). This mechanism is common to all three scaffolds. The *ring* Sn–C14 coupling, however, is governed by the heteroatom environment (O vs S) and the Sn–C14 bond order, not by bond length, and is scaffold-specific. All values below are single-conformer, single-point results — not a population average.

---

## 1. Conventions and method

- **Isotopes:** ¹¹⁹Sn (gn = −2.095) and ¹³C (gn = 1.405), as requested in the ORCA `%eprnmr` block (`ist = 119`, `ist = 13`).
- **Sign convention:** J values are reported exactly as printed by ORCA (isotropic total, Hz). One-bond ¹¹⁹Sn–¹³C J is negative here because the ¹¹⁹Sn nuclear g-factor is negative; the *reduced* coupling K (10¹⁹ T J⁻², printed via `PrintReducedCoupling true`) has the opposite sign and carries the same trends, so the conclusions are not an isotope artifact.
- **Electronic structure:** ORCA 6.1.1, single-point, PBE0/x2c-TZVPall, TightSCF, PAL4, %maxcore 7000, charge 0, multiplicity 1, gas phase. **Relativistic treatment (as actually used):** scalar-relativistic exact-two-component (X2C) decoupling with the all-electron x2c-TZVPall basis; ORCA applies full picture-change corrections for EPR/NMR core-sensitive properties by default at this level. Spin–orbit perturbations are OFF in these calculations (the output lists "Spin-orbit coupling perturbation ... NO"), so SOC contributions to J are absent. **No matched nonrelativistic calculation was run, so the relativistic contribution to these numbers is not isolated** — this is stated rather than quantified, per the task constraint.
- **Response terms:** all Ramsey terms (DSO, PSO, FC, SD, SD/FC) were computed for 122 nuclear pairs per molecule; `SpinSpinRThresh 6.0`.
- **Geometries:** axial/equatorial starting structures built from the identity-file atom mapping, pre-relaxed with GFN2-xTB (optimization_level normal). Sn = atom label 5; ring carbon = 14; butyl carbons = 4, 6, 10 (verified: Sn's neighbors are exactly {4, 6, 10, 14} in all three molecules).
- No empirical scaling of J or K was applied.

## 2. Required result 1 — coupling table and butyl means

Total isotropic ¹J(¹¹⁹Sn,¹³C) in Hz (ORCA sign convention; negative = larger |J| on this pair):

| Conformer | C4 (butyl) | C6 (butyl) | C10 (butyl) | **butyl mean** | C14 (ring) |
|---|---|---|---|---|---|
| 6_axial | −662.5 | −578.1 | −657.3 | **−632.6** | −655.8 |
| 6_equatorial | −488.7 | −429.4 | −470.7 | **−462.9** | −679.0 |
| 7_axial | −662.8 | −576.7 | −615.8 | **−618.5** | −858.9 |
| 7_equatorial | −472.0 | −459.3 | −499.4 | **−476.9** | −826.9 |
| 13_axial | −659.3 | −897.2 | −682.1 | **−746.2** | −647.0 |
| 13_equatorial | −440.2 | −467.5 | −431.8 | **−446.5** | −397.6 |

**Signed contrasts (axial − equatorial):**

| Scaffold | butyl mean ΔJ (Hz) | ring C14 ΔJ (Hz) |
|---|---|---|
| pair 6 (1 O) | **−169.7** (magnitude 169.7) | +23.2 |
| pair 7 (2 O) | **−141.6** (magnitude 141.6) | −32.0 |
| pair 13 (2 S) | **−299.7** (magnitude 299.7) | −249.5 |

Every individual butyl carbon is also more negative in the axial conformer (per-carbon ΔJ between −117.5 and −429.7 Hz; the largest is C6 of pair 13, −897.2 vs −467.5 Hz).

## 3. Required result 2 — which response contributions carry the change

Term-resolved axial−equatorial differences:

- **FC** accounts for 97–106 % of every per-carbon and butyl-mean ΔJ (e.g. pair 13 C6: ΔJ_total = −429.7 Hz, ΔJ_FC = −429.7 Hz; pair 6 butyl mean: ΔJ_total = −169.7 Hz, ΔJ_FC = −169.0 Hz). Percentages above 100 arise from small *opposing* non-FC terms.
- **PSO** changes are 0.3–3.3 Hz; **SD** changes 0.2–2.3 Hz; **DSO** changes below 0.05 Hz; **SD/FC** ≈ 0.
- In absolute terms FC is 97–100 % of |J| itself for every Sn–C pair (e.g. 13_axial C14: J = −647.0, FC = −643.2 Hz; PSO +3.2, SD −7.8, DSO −0.3 Hz).

**Correctly mapped electronic interaction:** the response is localized on the *individual Sn–C bonds* — the three Sn–C(butyl) bonds (labels 4, 6, 10) and the *ring* Sn–C14 bond. The atom mapping was verified from the identity files before any calculation: Sn's neighbors are exactly {4, 6, 10, 14}, with 14 on the heterocycle ring (path 14-15-16-17-18-19; heteroatoms: one O at 19 for pair 6, O at 15+19 for pair 7, S at 16+18 for pair 13). No coupling was averaged over non-equivalent bonds.

## 4. Required result 3 — explanation and its cross-scaffold reach

**Common mechanism (butyl bonds, all three scaffolds).** Over the 18 butyl Sn–C pairs, the Sn–C distance and total J correlate at Pearson **r = +0.854** (per scaffold: 0.92 for pair 6, 0.93 for pair 7, 0.86 for pair 13; J less negative at longer distance). Axial butyl Sn–C bonds are 2.174–2.203 Å vs equatorial 2.237–2.272 Å. Consistently, the Mulliken charge on Sn is more negative in every axial conformer (pair 6: −1.92 vs −0.67; pair 7: −1.43 vs −0.74; pair 13: −1.36 vs −0.82), i.e. axial geometry shifts Sn electron density toward the ring bond region, shortening and strengthening the Sn–C(butyl) σ bonds. Because the FC term dominates the one-bond response, this s-character/bond-length change maps almost 1:1 onto J. This is the common explanation, and it transfers across both the oxygen and sulfur scaffolds: **axial ⇒ shorter butyl Sn–C bonds ⇒ larger |FC| ⇒ more negative J**, by −141.6 to −299.7 Hz in the butyl mean.

**Where the common explanation stops (ring Sn–C14 bond).** The ring coupling does *not* follow bond length: r(d, J) = −0.147 over the six ring pairs, while the Mayer bond order of Sn–C14 anti-correlates with J at r = −0.69. The three scaffolds behave differently:

- **Pair 6 (one ring O):** ring J is essentially conformer-independent (−655.8 axial vs −679.0 equatorial, ΔJ = +23.2 Hz) despite a 0.075 Å distance change.
- **Pair 7 (two ring O):** the ring coupling is the *largest in the entire dataset* in both conformers (−858.9 and −826.9 Hz — larger than any butyl coupling) and only weakly conformation-dependent (ΔJ = −32.0 Hz). The equatorial Sn–C14 bond order is high (0.81 vs 0.56 axial) at a short distance (2.232 Å): the electron-withdrawing dioxa ring maximizes Sn 5s / ring-C 2s overlap at that bond.
- **Pair 13 (two ring S):** the ring coupling swings by −249.5 Hz (−647.0 vs −397.6 Hz) *at identical bond lengths* (2.266 vs 2.267 Å), tracking the bond order (0.64 axial vs 0.41 equatorial). The softer, more polarizable sulfur ring makes the Sn–C14 coupling the most conformation-sensitive of the three scaffolds.

So the common FC/bond-length explanation applies to the butyl couplings on all three scaffolds, but the ring coupling requires a **scaffold-specific term**: the heteroatoms (O vs S) modulate how much Sn 5s character is engaged in the Sn–C14 bond as the conformer changes, which the Mayer bond orders and Löwdin charges trace but do not fully decompose (an NBO-style orbital analysis would be the next step — see limitations).

**Population context (not a population average).** ETKDG geometric ensembles (200 conformers per input) are 88–94 % equatorial-like for all three scaffolds, so an experimental room-temperature average would weight the equatorial (weaker-butyl-J) values more heavily — but no Boltzmann population or conformer free energies were computed, and **no population-averaged prediction is made here**.

## 5. Action sequence, software, and parameters

1. **Atom mapping verification** — `code/parse_pairs.py` (managed analysis job `job_1fc455d35c454a76a6002ac5a945b068`): parsed the identity files' mapped SMILES into atom/bond graphs; confirmed formulas C17H36OSn (55 atoms), C16H34O2Sn and C16H34S2Sn (53 atoms each) and Sn neighbor sets {4, 6, 10, 14}.
2. **Conformer construction** — `code/build_geoms.py` + `code/make_sdf.py`: built axial (Sn along the ring normal) and equatorial (Sn in the ring plane) starting geometries with 2.15 Å Sn–C bonds at tetrahedral C–Sn–C angles, and V2000 SDFs for RDKit.
3. **xTB pre-relaxation** — GFN2-xTB `optimize_geometry` predefined actions (optimization_level normal, gas phase): six optimized geometries in `outputs/xtbopt/`.
4. **Conformer classification** — `code/classify.py` (job `job_3a6e46596a3e4046bc00774dff7e3bb5`): angle of the Sn–C14 bond vs the ring best-fit-plane normal; axial 21.1–25.9°, equatorial 58.1–70.7° (45° cutoff), plus the 200-conformer ETKDG census per ensemble (seed 20261204).
5. **Coupling calculations** — ORCA 6.1.1 native jobs (final round: `job_7684ce71df2442a1818d17fd03681ce1`, `job_ca9121f6fc8f44e98c0f18a06e03e6ac`, `job_fa00f22d2e0c4d8e9fdcb87a0b2941ba`, `job_b75ff2d0474940aebf3914b1ddb96a53`, `job_98ca5c154f074a6f960b0d4b58a088e3`, `job_6a33ed7406d24524a0f110a199e12a0b`; each ~1.6–2.0×10³ s wall, 4 cores): `! PBE0 x2c-TZVPall TightSCF PAL4`, `%maxcore 7000`, `%eprnmr` with `Nuclei = all C { ssall, ist = 13 }`, `Nuclei = all Sn { ssall, ist = 119 }`, `PrintReducedCoupling true`, `SpinSpinRThresh 6.0`. All six outputs end with "ORCA TERMINATED NORMALLY"; SCF converged (e.g. pair 6 axial after 21 cycles).
6. **Parsing and analysis** — `code/parse_orca.py` (job `job_555c037375bd4d99a8c2bfbf82e83e49`): extracted J and K (all terms) and distances for every Sn–C pair; `code/electronic.py` (job `job_2a08ca895f25468594a8a1e798c4189d`): Mulliken/Löwdin charges and Mayer bond orders; `code/final_analysis.py` (job `job_451eb1352c7549b39c55e65d9417fd33`): merged correlations and contrasts. The summary table was cross-checked against the raw parsed blocks (identical to 10⁻⁹ for all 24 pairs).

## 6. Output file paths

- `report/results.json`, `report/report.md` — this submission.
- ORCA inputs: `outputs/orca/pair{6,7,13}_{axial,equatorial}.inp`; outputs: `outputs/orca_out/pair{6,7,13}_{axial,equatorial}.out`.
- Geometries: `outputs/xtbopt/pair{6,7,13}_{axial,equatorial}.xyz`.
- Coupling tables: `outputs/execution_jobs/job_555c037375bd4d99a8c2bfbf82e83e49/outputs/sn_c_couplings.json` (per-carbon summary) and `.../orca_sn_c_raw.json` (all Sn–C pairs).
- Electronic descriptors: `outputs/execution_jobs/job_2a08ca895f25468594a8a1e798c4189d/outputs/electronic_analysis.json`.
- Conformer classification: `outputs/execution_jobs/job_3a6e46596a3e4046bc00774dff7e3bb5/outputs/conformer_classification.json`.
- Merged final analysis: `outputs/execution_jobs/job_451eb1352c7549b39c55e65d9417fd33/outputs/final_analysis.json`.
- Atom-mapping verification: `outputs/execution_jobs/job_1fc455d35c454a76a6002ac5a945b068/outputs/pair_graph_check.json`.
- Analysis code: `code/parse_pairs.py`, `code/build_geoms.py`, `code/make_sdf.py`, `code/classify.py`, `code/parse_orca.py`, `code/electronic.py`, `code/final_analysis.py`.

## 7. Limitations

- Single DFT level (PBE0/x2c-TZVPall); no functional/basis survey; pcJ coupling-optimized bases are unavailable in the installed ORCA binary.
- Geometries from GFN2-xTB, not DFT-optimized; residual geometry error enters the distance–J correlation.
- Scalar-relativistic X2C only: spin–orbit contributions to J are absent, and the relativistic contribution is not isolated (no matched nonrelativistic calculation was performed).
- Conformer-specific single-point values; no vibrational, solvent or population averaging (the ETKDG census is geometric context only, not a thermodynamic population).
- The ring-coupling mechanism is inferred from Mayer bond orders and Mulliken/Löwdin charges; an orbital-resolved (NBO) decomposition of the FC term was not run.
- Mulliken charges on Sn are basis-sensitive; the axial/equatorial charge contrast is used only as a consistent qualitative indicator.

## 8. Resource use

19 successful managed job executions; ORCA native jobs used 4 cores each (~1.6–2.0×10³ s wall per job; final-round total ≈ 1.10×10⁴ s, ≈ 13.3 core-hours; a superseded earlier round on first-generation geometries ≈ another 1.12×10⁴ s), xTB/ETKDG/analysis jobs were single-core and short. Total ≈ 2.25×10⁴ s wall, ≈ 29 core-hours — well within the 345600 s / 48-core / 204800 MB budget.
