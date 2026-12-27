# Molecular account of the luminescence and light-induced ROS-related behavior of YBL-OH, YBL and YOL

## 1. Direct answer to the task

The three supplied dyes are **one homologous donor–π–acceptor (D–π–A) family**: a neutral
triphenylamino (Ph₂N–phenyl) donor joined through an (E)-vinylene–thiophene bridge to a
cationic N-alkylated quinolinium (YBL, YBL-OH) or pyridinium (YOL) acceptor, isolated as
bromide salts (dissociated monocations in the polar media used). Their shared photophysics
follows from a **single electronic origin**: in every dye the HOMO is ~97 % localized on the
triphenylamino donor and the LUMO is spread over the acceptor head, bridge and tail, so the
lowest strong absorption is an intramolecular **charge-transfer (CT) excitation** with a
HOMO→LUMO centroid displacement of 6.9–7.2 Å. This is what produces the long-wavelength
fluorescence, and it is the same transition in all three dyes.

Computed quantities (B3LYP/def2-SVP, TD-DFT, isolated monocation, xTB-optimized geometry):

| Quantity | YBL-OH | YBL | YOL |
|---|---|---|---|
| HOMO–LUMO gap (eV) | 1.4952 | 1.5004 | 1.5877 |
| Bright CT singlet (eV / nm / f) | 2.342 / 529 / 1.234 | 2.345 / 529 / 1.160 | 2.506 / 495 / 1.258 |
| Weak lowest singlet S1 (eV) | 1.136 | 1.141 | 1.220 |
| Lowest triplet T1 (eV) | 0.957 | 0.961 | 1.024 |
| S1–T1 splitting (eV) | 0.179 | 0.180 | 0.196 |
| HOMO donor population (grid) | 0.969 | 0.971 | 0.970 |
| LUMO acceptor-head population (grid) | 0.360 | 0.359 | 0.257 |
| HOMO→LUMO centroid distance (Å) | 7.20 | 7.17 | 6.92 |
| Ground-state dipole (D) | 6.57 | 8.36 | 2.50 |
| Tail Mulliken charge (+e) | 0.067 | 0.229 | 0.186 |

**Which molecular differences matter, per comparison**

- **YBL vs YBL-OH (nonyl vs 8-hydroxyoctyl tail):** electronically irrelevant. Gaps, bright
  singlets, triplets and frontier-orbital populations are identical to within 0.005 eV.
  The only computed differences are outside the conjugated path — the hydroxyoctyl tail
  carries +0.067 e vs +0.229 e and the dipole is 6.6 vs 8.4 D. Any observed photophysical
  difference between them must arise from solubility / H-bonding / aggregation (physical
  state), not from a different chromophore electronic structure.
- **YBL vs YOL (quinolinium vs pyridinium head):** the one structural change that shifts the
  chromophore. The smaller pyridinium is a weaker acceptor: the gap widens by 0.087 eV, the
  bright CT state blue-shifts 0.161 eV (529 → 495 nm), and the dipole drops from 8.4 to
  2.5 D, while the HOMO donor-localization and CT character are unchanged. YOL therefore
  absorbs and emits at shorter wavelength than the quinolinium pair.

**Aggregation-sensitive emission.** In all three optimized monocations the
head–C4=vinyl–thiophene segment is planar (torsions 174.5–177.7°) while the
thiophene–phenylene bond (21.4–31.1°) and the two amino-N/phenyl propeller bonds
(37.8–61.6°) remain strongly twisted. These large-amplitude torsions lie on the conjugated
path that carries the excitation and provide the non-radiative decay channel of the free
molecule; restricting them when aggregation grows in ethanol-rich DMSO/ethanol raises the
fluorescence. Because the three dyes share the same CT architecture and the same flexible
bonds, they share the aggregation-enhanced emission response.

**ROS-related behavior: energetic propensity vs established rate.** The experimental 470 nm
photons (2.638 eV) exceed the bright CT absorption of all three dyes, so all three absorb
the light. Their lowest triplets lie at 0.957–1.024 eV, i.e. within ±0.05 eV of the
O₂(³Σg⁻) → O₂(¹Δg) energy (0.98 eV), and their lowest singlets (1.136–1.220 eV) lie above
it. This establishes the **thermodynamic possibility** of singlet-oxygen sensitization (and
other oxidative chemistry from the CT state) for all three. It does **not** establish an
intersystem-crossing rate, a spin-orbit coupling, a ROS quantum yield or a per-molecule rate
constant: none of these quantities was computed, and the DCFH total-ROS indicator signal
(5 μM dye, 10 μM DCFH, PBS, 470 nm, 50 mW cm⁻²) is an integrated outcome of absorption,
aggregation state and yield — **an observed difference in a ROS indicator does not by itself
establish a distinct molecular rate constant**. The ±0.05 eV T1 margins are far smaller than
the demonstrated functional uncertainty (CAM-B3LYP moves YBL's low CT state by ~0.87 eV), so
even an energetic ranking of the three dyes is not justified.

**Proposed distinctions that are NOT supported by the calculations:** (i) that YBL-OH
differs from YBL in chromophore electronics; (ii) that the dyes differ in an *established*
ROS-generation rate or yield; (iii) that a single HOMO–LUMO gap is a sufficient
discriminator (equal gaps for YBL/YBL-OH; YOL's wider gap changes only the absorption
wavelength); (iv) that the quinolinium/pyridinium dye-class label by itself predicts the
photochemical behavior — the spatial evidence shows the same donor→acceptor CT in all three
with a modest, quantified blue shift for YOL.

## 2. Action sequence, software, methods, parameters

| Step | Action / software | Method & settings |
|---|---|---|
| Identity | `standardize_structure` (RDKit 2025.9.5) | SMILES from IUPAC names; largest fragment, no neutralization, no tautomer canonicalization; charge +1 from graph |
| 3D build | `generate_3d_structure` (RDKit ETKDG) | random seed 20261204 |
| Geometry | `optimize_geometry` (xTB batch) | GFN2-xTB, level "normal", charge +1, 0 unpaired electrons; batch `batch_a047dae93bd9488191b8cb9577f72b96` |
| Excited states | `calculate_excited_states` (PySCF) | TD-DFT (not TDA), RKS, B3LYP and CAM-B3LYP, def2-SVP, charge +1, spin 0, 5 states, singlet and triplet |
| Orbitals | `calculate_orbitals` (PySCF) | RKS/B3LYP/def2-SVP, charge +1, spin 0, coefficients retained |
| Analysis | managed program `code/electronic_analysis.py` (runtime `quantum`) | PySCF SCF re-run (conv_tol 1e-9) verified vs saved artifact to 1e-11 Ha; grid (100³, +6 Å box) + Voronoi and Mulliken fragment populations; dipoles; torsions |

Temperature: all quantum results are 0 K vertical excitations of the gas-phase isolated
monocation (no solvent, no counterion, no aggregation). Reference constants used: O₂(¹Δg)
0.98 eV; 470 nm photon 2.638 eV. Resource use: xTB 8 cores/job; PySCF TD-DFT 16–24 cores,
64–128 GB; analysis 8 cores, 32–64 GB. Full wall-clock ≈ 14 h.

## 3. Important intermediate results

- **Identity verification.** Fragment heavy-atom compositions from molblock connectivity —
  tail C₈O₁ (YBL-OH) or C₉ (YBL, YOL); quinolinium head C₉N₁ vs pyridinium head C₅N₁;
  bridge C₆S₁; donor C₁₈N₁ — reproduce the supplied formulas C₄₁H₄₁N₂OS⁺, C₄₂H₄₃N₂S⁺,
  C₃₈H₄₁N₂S⁺ exactly.
- **xTB optimizations** converged: YBL −120.5988 Ha, YOL −111.0000 Ha, YBL-OH −121.4887 Ha.
- **Frontier orbitals.** HOMO ≈ 97 % on the donor for all three; LUMO on head/bridge/tail;
  centroid displacement 6.9–7.2 Å → CT character. +1 charge shared head (+0.23…+0.35 e) /
  donor (+0.40 e).
- **Vertical excited states.** Bright CT singlet f = 1.16–1.26 at 2.342–2.506 eV; weak dark
  S1 at 1.136–1.220 eV; T1 at 0.957–1.024 eV; S1–T1 splitting 0.18–0.20 eV (CT-like).
  CAM-B3LYP on YBL: S1 = 2.007 eV (618 nm, f = 0.261), bright state 2.575 eV (481 nm,
  f = 1.159) — the functional-sensitivity bound.
- **Torsions (aggregation link).** Head–C4/vinyl/thiophene 174.5–177.7° (planar);
  thiophene–phenylene 21.4° (YOL), 27.0° (YBL-OH), 31.1° (YBL); amino-N/phenyl twists
  37.8–61.6°; vinyl C=C 1.369–1.370 Å.

## 4. Output file paths

- `report/results.json`, `report/report.md` (this file)
- Consolidated analysis: `outputs/summary/electronic_analysis.json`,
  `outputs/summary/electronic_table.csv`
- Managed analysis job (v3, reported): `outputs/execution_jobs/job_3aebf9e6e3f545b3be8b836b6b28aa9b/outputs/`
- Optimized structures: `outputs/execution_jobs/job_de29c6ce46b744e691b018b6d415c555/`, `job_120c04b02e9d4fce8fd247741b3347d0/`, `job_9baae027d422497ba4bc4fb19fe61483/` (`_tool_artifacts/objects/art_*.json`)
- Orbital artifacts: `outputs/execution_jobs/job_a707764e26ab4484bf1e08fb20e2a47d/`, `job_5acc1c1aab37465aa4c745ec130a8268/`, `job_942f4485facc4917948549fcb17b29be/`
- TD-DFT result envelopes: `outputs/execution_results/` (YBL singlet `eefa4ce3…`, YBL-OH singlet `23627748…`, YOL singlet `bf961fe8…`, YBL triplet `85089702…`, YBL-OH triplet `df2a3ff6…`, YOL triplet `893832f9…`, YBL CAM-B3LYP `4e4e6714…`)
- Programs: `code/electronic_analysis.py` (reported), `code/spatial_analysis.py`, `code/fragment_analysis.py` (earlier failed-map attempts)

A complete machine-readable index of every referenced artifact is in
`report/results.json` → `reproducibility.artifact_index`.

## 5. Failed / incomplete attempts (honest record)

1. **TD-DFT electronic-state preflight rejection** — the first `calculate_excited_states`
   submission (job `job_6d5c22e9ca0441598f87cbf90a240489`) was rejected because
   "electron count 324 and multiplicity 2 are inconsistent"; the monocation is a closed
   shell (spin 0). Corrected before any computation ran; log retained at
   `outputs/execution_results/c3f01029441e776f00b25f310c1b51f7e8353aa40f60d2937f870cb179164e2c.json`.
2. **Analysis fragment-map error (two runs)** — `fragment-analysis-v1` and
   `spatial-analysis-v1/v2` used SMILES-order atom maps that did not match the actual
   molblock order (detected via fragment formulas: bridge "C₆N₁" instead of "C₆S₁").
   Corrected in `electronic-analysis-v3` by deriving the maps from molblock connectivity;
   only v3 numbers are reported.
3. **Triplet parsing crash** — `electronic-analysis-v1` failed (exit 1) reading the triplet
   envelope; the wrapper-key mismatch was fixed and v2/v3 succeeded.

## 6. Unresolved questions

- Absolute CT excitation energies are functional-dependent (B3LYP vs CAM-B3LYP differs by
  0.2–0.9 eV); a solvent-aware and range-separated-functional treatment would be needed for
  quantitative band positions.
- Aggregation itself (dimers, exciton coupling, excimers) was not modeled, so the
  aggregation-enhanced emission link remains a mechanistic correspondence from computed
  monomer torsional flexibility.
- No spin–orbit coupling, ISC rate, ROS/singlet-oxygen yield or oxygen reaction pathway was
  computed; these remain open and were outside the task's required outcomes.
