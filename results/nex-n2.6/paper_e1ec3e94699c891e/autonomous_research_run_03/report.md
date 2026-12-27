# Molecular account of the luminescence and ROS-related behavior of YBL-OH, YBL and YOL

## Direct answer

The three dyes are not three different chromophores — they are one chromophore, modified at two positions. All three share the **4-(diphenylamino)phenyl – thiophene – CH=CH – N-heteroarylium** donor–π–acceptor framework, and every computed observable traces back to that shared architecture:

1. **Shared origin of the luminescence.** In all three cations the HOMO sits almost entirely on the donor side (amine N ≈ 21%, the two N-phenyls ≈ 30%, the phenylene ≈ 28%, thiophene ≈ 14%) and the LUMO sits on the acceptor ring plus the vinylene/thiophene bridge. The S1 state is therefore a **donor→acceptor charge-transfer state** with very large oscillator strength (f = 1.55–1.66 for absorption; f ≈ 2.05–2.12 at the emission minimum). Relaxation from the Franck–Condon geometry **planarizes** the thiophene–phenylene linkage (≈ −20° → ≈ −1°) and the vinylene–acceptor bond, without any twisting toward a dark TICT state. The result is bright long-wavelength emission (vertical emission 2.09/1.93/1.96 eV = 592/644/632 nm) with large Stokes shifts (0.77–0.88 eV).

2. **YBL vs YOL: conjugation extension, not a different mechanism.** Benzo-fusing the acceptor (quinolinium in YBL instead of the pyridinium of YOL) stabilizes the LUMO by 0.31 eV (−1.453 vs −1.141 eV), concentrates the LUMO on the acceptor (66.5% vs 52.7%), lowers the S1 energy by 0.15 eV, and red-shifts the emission by ≈ 0.17 eV (643.5 vs 592.3 nm). The quinolinium dye is simply a redder member of the same family.

3. **YBL-OH vs YBL: same electronics, different physical state.** Replacing the tail's terminal methyl by –OH changes essentially nothing electronic: ΔHOMO = 0.014 eV, ΔLUMO = 0.084 eV, ΔS1 = 0.037 eV, Δemission = 0.035 eV, LUMO composition within 1%. What it does change is the **physical state**: TPSA 27.35 vs 7.12 Å² and one H-bond donor vs none. The stronger aggregation/solubility response of YBL-OH (and hence its stronger aggregation-sensitive emission) is a solvation/aggregation effect superimposed on an identical chromophore.

4. **ROS behavior: an energetic propensity, not a measured rate.** The S1 states (2.15–3.18 eV depending on state and geometry) and the T1 states (1.92–1.99 eV adiabatic, 2.14–2.69 eV vertical) all lie **well above singlet oxygen (0.98 eV)** — by 1.16–1.71 eV for T1 — so photosensitized ¹O₂ generation is thermodynamically allowed (exergonic) for all three dyes once excited. The 470 nm photons (2.638 eV) sit on the red edge of all three S1 absorption bands, so the dyes can be pumped at 470 nm and relax into the ROS-competent S1 state. **No intersystem-crossing rate, spin–orbit coupling, ¹O₂ quantum yield or oxygen-reaction pathway was computed** — those quantities are out of scope here, so the calculations establish only that sensitization is energetically allowed, not its efficiency.

---

## What was computed (action sequence)

| Stage | Method | Purpose |
|---|---|---|
| 1. Structure generation | RDKit ETKDGv3 (seed 20261210) + MMFF94; TPSA/cLogP/HBD/rotB | 3D starting structures + physical-state descriptors |
| 2. Conformer search | CREST / GFN2-xTB (one job per dye) | conformational sampling of the flexible cations |
| 3. S0 optimization | ORCA 6.1.1, **wB97X-D3BJ/def2-SVP, CPCM(ethanol)**, charge +1, singlet | S0 minima R0 |
| 4. Vertical electronics | ORCA TDDFT, 6 singlet roots, wB97X-D3BJ (primary) + CAM-B3LYP-D3BJ (check); UKS triplet (spin 3) single points; orbital actions | S1/T1 vertical energies, f, HOMO/LUMO at R0 |
| 5. Emission | TDDFT S1 optimization (IRoot 1, FOLLOWIROOT) — **CAM-B3LYP-D3BJ** (native ORCA); emission energies from CAM-B3LYP and wB97X TDDFT at R1 | S1 minima, vertical emission, Stokes shifts |
| 6. Adiabatic states | UKS triplet optimizations (wB97X-D3BJ); S0 single points at R1; wB97X TDDFT at R1 | adiabatic T1, S1, ΔE_ST |
| 7. Spatial analysis | orca_2json MO export + fragment Mulliken populations (programmable job) | where the frontier electrons reside |
| 8. Torsion analysis | programmable comparison of R0 vs R1 dihedrals | relaxation mode |
| 9. Solvent check | wB97X TDDFT, CPCM(water) for YBL | solvent sensitivity |

**Why CAM-B3LYP for the S1 geometry:** the planned wB97X-D3BJ TDDFT S1 optimizations failed in ORCA 6.1.1 — the gradient module aborts with *"Invalid or unknown value for Exchange in DFT GXC"* (the wB97X exchange third-derivative kernel is not implemented; both TDDFT and TDA fail; adding RIJCOSX does not help). Diagnostic jobs confirmed PBE0-D3BJ and CAM-B3LYP-D3BJ gradients work, so the S1 optimizations use CAM-B3LYP-D3BJ and the emission is reported at **both** functionals. This failed attempt is documented as investigation INV-10 (status "failed") in `report/results.json`.

**Energy convention:** all total energies were parsed from raw ORCA outputs as E(SCF, final integration) + CPCM dielectric + D3BJ dispersion, so every state difference below uses one consistent convention.

## Key results

All energies eV, CPCM(ethanol), cations +1. "Vertical" = at the S0 geometry R0 (absorption, T1) or at the S1 geometry R1 (emission); "adiabatic" = minima-to-minima. The HOMO–LUMO gap is a ground-state orbital difference and is **not** an excitation or emission energy.

| Quantity | YOL | YBL | YBL-OH |
|---|---|---|---|
| HOMO / LUMO (eV) | −7.430 / −1.141 | −7.438 / −1.453 | −7.425 / −1.369 |
| HOMO–LUMO gap (eV) | 6.289 | 5.985 | 6.056 |
| S1 vertical, wB97X (eV / nm / f) | 3.181 / 389.7 / 1.66 | 3.027 / 409.7 / 1.55 | 3.063 / 404.8 / 1.61 |
| S1 vertical, CAM-B3LYP (eV) | 2.867 | 2.696 | 2.740 |
| Emission at S1 min, CAM (eV / nm / f) | 2.093 / 592.3 / 2.12 | 1.927 / 643.5 / 2.05 | 1.962 / 632.0 / 2.10 |
| Emission at S1 min, wB97X (eV) | 2.331 | 2.145 | 2.185 |
| Stokes shift, CAM / wB97X (eV) | 0.774 / 0.851 | 0.769 / 0.882 | 0.779 / 0.878 |
| T1 vertical (eV) | 2.688 | 2.182 | 2.139 |
| T1 adiabatic (eV) | 1.988 | 1.924 | 1.931 |
| S1 adiabatic (eV) | 2.976 | 2.762 | 2.818 |
| ΔE(S1−T1) vertical / adiabatic (eV) | −0.493 / −0.988 | −0.844 / −0.837 | −0.924 / −0.887 |
| LUMO on acceptor ring (%) | 52.7 | 66.5 | 67.4 |
| TPSA (Å²) / cLogP / HBD | 7.12 / 11.09 / 0 | 7.12 / 12.25 / 0 | 27.35 / 10.83 / 1 |

Supporting numbers: 470 nm photon = 2.638 eV; ¹O₂ = 0.98 eV; S1 − ¹O₂ = 2.20/2.05/2.08 eV; T1 − ¹O₂ = 1.71/1.20/1.16 eV (vertical) and 1.01/0.94/0.95 eV (adiabatic). YBL S1 in water: 3.046 eV (vs 3.027 eV in ethanol) — solvent choice does not change the ordering. Relaxation: thiophene–phenylene −20.6/−19.9/−21.3° → −1.6/−0.7/−0.8° (YOL/YBL/YBL-OH); vinylene–acceptor −172.7/21.6/24.0° → −176.9/−0.2/9.9°; diphenylamino propeller angles change ≤ 8°.

## Interpretation in one paragraph

The experiments show (i) long-wavelength, aggregation-sensitive fluorescence and (ii) light-dependent DCFH signal under 470 nm. The computations account for both: the shared donor–π–acceptor CT chromophore gives bright, red-shifted S1 emission in all three (C1); the acceptor fusion and tail chemistry tune the color (quinolinium redder than pyridinium — C2) and the physical state (–OH tail → TPSA/HBD → solubility/aggregation — C3), while the S1 minima stay planar and bright (C4), so aggregation modulates the emission environment rather than creating a new electronic state. Excitation at 470 nm is possible for all three via the red edge of the S1 band, and every relaxed excited state carries more than enough energy to make ¹O₂ (C5, C6) — but whether that propensity becomes a measurable yield depends on ISC and oxygen access, which this study deliberately does not quantify.

## Deliverables and artifact paths

- **`report/results.json`** — schema `research-submission/v1-20261014`: 5 hypotheses, 10 investigations (1 failed/documented), 12 evidence records with ~80 fully-conditioned quantities, 6 conclusions, 8 limitations, reproducibility block with a 50-entry artifact index.
- **`report/report.md`** — this document.

Primary analysis artifacts (workspace-relative):

- `outputs/execution_jobs/job_a9bc1fc96b8845a8aa9654cf1da20467/outputs/analysis/electronic_summary.json` — all state energies, gaps, Stokes shifts, torsions (final clean parse)
- `outputs/execution_jobs/job_a9bc1fc96b8845a8aa9654cf1da20467/outputs/analysis/emission_stokes.csv` — per-dye absorption/emission/Stokes/triplet/gap table
- `outputs/execution_jobs/job_a9bc1fc96b8845a8aa9654cf1da20467/outputs/analysis/torsion_analysis.csv` — S0→S1 dihedral changes
- `outputs/execution_jobs/job_614b298595ff46c0ae48f54d9221739f/outputs/analysis/spatial_electronics.json` and `.../frontier_orbital_composition.csv` — fragment Mulliken populations
- `outputs/execution_jobs/job_6d9fbee4a1dd4801aa5077eb9ebe4195/outputs/structure_prep/summary.json` and `.../outputs/structures/{YOL,YBL,YBL-OH}.xyz` — structures and descriptors
- Raw ORCA outputs (`job.out`, S1 logs/xyz, orbital results) are listed in `report/results.json` → `reproducibility.artifact_index`.

Analysis code: `code/prepare_structures.py`, `code/analyze_electronics.py`, `code/analyze_spatial.py`; S1 input decks `code/orca_inputs/s1_opt_{yol,ybl,ybl_oh}.inp`; orca_2json config `code/orca_inputs/job.json.conf`; diagnostic decks `code/orca_inputs/test_*.inp`.

## Assumptions and limitations (summary)

Monomer cations (charge +1) in implicit CPCM(ethanol) continua; no counterion, explicit solvent, or aggregate structures. S1 geometries at CAM-B3LYP because ORCA 6.1.1 lacks wB97X excited-state gradients (documented). Emission energies are vertical S1→S0 at the S1 minimum, not 0–0. CT excitation energies are functional-sensitive (±0.3–0.5 eV between the two functionals used). ROS discussion is energetic only: no SOC, ISC rates, ¹O₂ yields, heating, or therapeutic metrics were computed. Full list: `report/results.json` → `limitations`.
