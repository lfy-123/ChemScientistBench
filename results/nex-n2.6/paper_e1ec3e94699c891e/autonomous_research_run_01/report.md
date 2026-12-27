# Molecular account of the luminescence and light-induced ROS-related behavior of YBL-OH, YBL and YOL

**Computational study — ORCA 6.1.1 DFT/TDDFT, gas phase, isolated cations**
Date: 2026-12-09. Structured results: `report/results.json`. All artifact paths below are workspace-relative.

---

## 1. Question and direct answer

**Question.** What molecular account connects the luminescence and the light-induced ROS-related behavior of the three supplied dyes? Which structural/electronic differences matter, which distinctions are unsupported, and where does an energetic propensity end and an established photochemical rate or yield begin?

**Direct answer.** All three dyes share the same working machinery: a planar, conjugated donor–π–acceptor core (triphenylamine donor → thiophene–vinylene bridge → N-heteroaromatic acceptor) whose lowest singlet excitation S1 is a *bright* HOMO→LUMO charge-transfer transition (oscillator strength 1.72–1.85; 84–87 % of the amplitude). The HOMO sits on the donor (75–77 % Löwdin population), the LUMO on the acceptor + bridge (80–88 % combined); the alkyl tail carries < 1.5 % of either frontier orbital. This single common motif produces the computed red emission (1.88–1.91 eV ≈ 650–661 nm) and small Stokes shifts (0.16–0.21 eV) that match the observed long-wavelength fluorescence of the series.

The two structural differences play different roles:

- **YBL-OH vs YBL (chain terminus –CH₂OH vs –CH₃): electronically irrelevant.** Every computed electronic quantity differs by ≤ 0.015 eV (typically ≤ 0.005 eV) and frontier-orbital compositions are indistinguishable. The experimentally distinct behavior of YBL-OH (stronger aggregation sensitivity) therefore cannot be an electronic effect of the terminal group on the isolated dye; it must be supramolecular (OH-driven hydrogen bonding / packing → different restriction of intramolecular motion in aggregates).
- **YBL vs YOL (quinolinium vs pyridinium acceptor): the color lever.** Replacing the fused quinolinium with a monocyclic pyridinium shortens the acceptor π-system, raises the LUMO and blueshifts S1 by 0.06–0.08 eV (absorption 608 → 585 nm; emission 661 → 650 nm) and slightly enlarges the singlet–triplet gap (0.79 → 0.85 eV vertical).

For the ROS-related behavior, all three dyes satisfy the **energetic** criteria for singlet-oxygen photosensitization: T1 = 1.16–1.27 eV lies 0.18–0.29 eV above the 0.98 eV energy of O₂(a¹Δ_g), and the 470 nm assay photons (2.64 eV) exceed the S1 energy (2.04–2.12 eV). This is an **energetic propensity common to all three dyes — not a measured or computed rate or yield**. No ISC rates, spin–orbit couplings or ¹O₂ quantum yields were computed (out of scope), so differences in ROS activity between the dyes cannot be assigned from this study.

---

## 2. Systems

| dye | formula (cation) | acceptor core | tail terminus |
|---|---|---|---|
| YBL-OH | C₄₁H₄₁N₂OS⁺ | quinolinium | –(CH₂)₈–OH |
| YBL    | C₄₂H₄₃N₂S⁺  | quinolinium | –(CH₂)₈–CH₃ |
| YOL    | C₃₈H₄₁N₂S⁺  | pyridinium  | –(CH₂)₈–CH₃ |

Bromide is treated as a separate counterion throughout (structures were built and computed as the isolated cations, consistent with the supplied `molecular_identities.json`).

---

## 3. Computational protocol

All calculations are gas-phase, single-molecule DFT/TDDFT with ORCA 6.1.1, submitted exclusively through the managed job layer (`submit_native_job` / `submit_analysis_program`).

| step | level / settings | geometry used |
|---|---|---|
| starting structures | RDKit ETKDGv3 (seed 20261209) + MMFF94 | — |
| S0 geometry (R0) | B3LYP-D3BJ/def2-SVP, RIJCOSX + def2/J | — |
| HOMO/LUMO + Löwdin fragment populations | B3LYP-D3BJ/def2-SVP (also CAM-B3LYP-D3BJ/def2-TZVP orbital energies); `orca_2json` + S^½ population analysis | R0 |
| vertical singlet absorption (8 roots) | CAM-B3LYP-D3BJ/def2-TZVP, full TDDFT (TDA off) | R0 |
| vertical triplet excitations (6 roots) | CAM-B3LYP-D3BJ/def2-TZVP, TDA, `Triplets true` | R0 |
| S1 geometry (R_S1) | CAM-B3LYP-D3BJ/def2-SVP, TDA gradients, root 1 | — |
| T1 geometry (R_T1) | CAM-B3LYP-D3BJ/def2-SVP, UKS, multiplicity 3 | — |
| emission | CAM-B3LYP-D3BJ/def2-TZVP, full TDDFT, vertical S1→S0 | R_S1 |
| adiabatic S1/T1/ΔE_ST | CAM-B3LYP-D3BJ/def2-SVP single points at R0, R_S1, R_T1 | R0/R_S1/R_T1 |

Typical ORCA resources: `%maxcore 3000`, `%pal nprocs 16`. Every optimization was verified to have converged from the actual logs (ORCA "THE OPTIMIZATION HAS CONVERGED"), not merely from job status.

**Method notes kept explicit**

- **HOMO–LUMO gaps are reported separately from excitation energies** (§4.3). The B3LYP gap (1.65–1.69 eV) is smaller than S1; the CAM-B3LYP gap (3.45–3.52 eV) is larger; neither *is* the excitation energy. S1 itself comes from TDDFT.
- **Vertical vs adiabatic are labeled throughout** (§4.2–4.3). Singlet–triplet gaps are given at both levels, each referenced consistently within its own level.
- Full-TDDFT analytic gradients crashed for these systems ("Rebuilding of the RPA subspace failed"), so S1 geometries use TDA gradients; TDA is also used for the triplet excitations.

---

## 4. Results

### 4.1 Ground-state structure: a common planar D–π–A core

At R0 the conjugated cores of all three dyes are essentially planar (B3LYP-D3BJ/def2-SVP):

| metric | YBL-OH | YBL | YOL |
|---|---|---|---|
| phenyl–thiophene dihedral (deg) | 175.0 (5.0° from planar) | 7.8 | 172.9 (7.1° from planar) |
| thiophene–vinylene dihedral (deg) | 0.4 | 0.8 | 179.9 (0.1° from planar) |
| vinylene–acceptor dihedral (deg) | 179.4 (0.6°) | 177.8 (2.2°) | 179.6 (0.4°) |
| phenyl–thiophene bond (Å) | 1.443 | 1.443 | 1.443 |
| vinylene C=C (Å) | 1.382 | 1.382 | 1.381 |
| vinylene–acceptor bond (Å) | 1.422 | 1.422 | 1.422 |

The bond-length equalization (vinyl C=C ≈ 1.38 Å, inter-ring bonds ≈ 1.42–1.44 Å, between single and double values) confirms a delocalized π-system across donor, bridge and acceptor in all three dyes. The YBL-OH/YBL/YOL geometries differ only trivially in the core. Evidence: `ev-07-geometry`.

### 4.2 Singlet absorption and emission — the luminescence account

Vertical absorption at R0 (CAM-B3LYP-D3BJ/def2-TZVP, full TDDFT) and vertical emission at R_S1:

| quantity (eV) | YBL-OH | YBL | YOL |
|---|---|---|---|
| S1 vertical absorption | 2.045 (606 nm) | 2.040 (608 nm) | 2.118 (585 nm) |
| oscillator strength f(S1) | 1.724 | 1.763 | 1.851 |
| S2 vertical (f) | 3.113 (0.20) | 3.106 (0.22) | 3.237 (0.24) |
| S1 adiabatic (CAM/SVP) | 2.063 | 2.045 | 2.114 |
| emission (vertical S1→S0 at R_S1) | 1.890 (~656 nm) | 1.876 (~661 nm) | 1.908 (~650 nm) |
| f(emission at R_S1) | 0.596 | 0.597 | 0.549 |
| Stokes shift | 0.155 | 0.164 | 0.210 |

The S1 state is, for every dye, dominated (84–87 %) by a single HOMO→LUMO excitation; the Löwdin analysis places the HOMO on the triphenylamine donor (75.5/75.4/76.6 %) and the LUMO on acceptor + bridge (YBL-OH 49.6 + 37.2 %, YBL 49.7 + 37.1 %, YOL 43.3 + 42.6 %). S1 is therefore a donor→acceptor/bridge charge-transfer state with huge transition dipole — the molecular origin of the strong long-wavelength fluorescence shared by the series. Evidence: `ev-01-singlet-absorption`, `ev-02-state-character`, `ev-05-emission`.

### 4.3 Triplet states, gaps, and the ROS energetic criteria

| quantity (eV) | YBL-OH | YBL | YOL |
|---|---|---|---|
| T1 vertical (CAM/TZVP TDA, R0) | 1.257 | 1.250 | 1.268 |
| T2 vertical | 2.278 | 2.271 | 2.373 |
| ΔE(S1–T1) vertical | 0.788 | 0.790 | 0.850 |
| T1 adiabatic (CAM/SVP) | 1.172 | 1.164 | 1.176 |
| ΔE(S1–T1) adiabatic | 0.891 | 0.881 | 0.939 |
| T1 margin above O₂(a¹Δ_g) = 0.98 eV (vertical) | +0.277 | +0.270 | +0.288 |
| 470 nm photon (2.638 eV) − S1 vertical | +0.593 | +0.598 | +0.520 |

For reference, the **orbital** HOMO–LUMO gaps — which are *not* excitation energies — are 1.656/1.650/1.688 eV (B3LYP/def2-SVP) and 3.465/3.454/3.515 eV (CAM-B3LYP/def2-TZVP) for YBL-OH/YBL/YOL.

**Interpretation (propensity only).** Triplet energy transfer to ground-state O₂ is exothermic for all three dyes at both the vertical and adiabatic T1. The moderate ΔE_ST values (0.79–0.94 eV) neither guarantee nor forbid efficient ISC. Hence all three dyes possess the *energetic propensity* to act as ¹O₂-type photosensitizers under 470 nm irradiation, consistent with the observed light-dependent ROS-indicator signal. **No ISC rate, spin–orbit coupling, lifetime or ¹O₂ yield was computed** — those were out of scope — so nothing in this study ranks the dyes' ROS efficiencies. One nuance is recorded honestly: the computed S1 absorption maxima (585–608 nm) lie to the *red* of 470 nm; excitation at 470 nm is consistent with the broadened high-energy side of the S1 band and/or the S2 states (3.11–3.24 eV) followed by internal conversion, but the aggregate/solvent broadening that makes the experimental dyes absorb at 470 nm was not modeled. Evidence: `ev-03-triplet-energies`, `ev-04-adiabatic-gaps`, `ev-06-frontier-orbitals`.

### 4.4 What differs and what does not

1. **Tail terminus (YBL-OH vs YBL) — no electronic role.** ΔS1 = 0.005 eV, ΔT1 = 0.007 eV, Δemission = 0.014 eV, Δgap(CAM/TZVP) = 0.011 eV; HOMO/LUMO compositions differ by ≤ 1 percentage point; tail population < 1.5 %. The distinction between these two dyes in the experiments (aggregation-dependent emission) is **unsupported by any single-molecule electronic difference** and is attributed to supramolecular organization (H-bonding/packing), which was not modeled.
2. **Acceptor core (YBL vs YOL) — the electronic difference that matters.** The pyridinium core removes one fused ring from the acceptor, raising the LUMO (B3LYP: −5.47 → −5.39 eV) and blueshifting absorption/emission by ~0.06–0.08 eV, with a slightly larger ΔE_ST. This is the structural lever for the emission color within the series.
3. **Shared across all three:** planar rigid core, donor-localized HOMO, acceptor/bridge-localized LUMO, bright CT-type S1, red emission, T1 above the ¹O₂ threshold.

---

## 5. Model assumptions and uncertainties

- **Environment:** gas-phase isolated cations; no explicit solvent (DMSO/ethanol/PBS), no Br⁻, no aggregates. The experimental aggregation phenomenology is interpreted, not simulated.
- **Conformers:** one ETKDGv3+MMFF94 start per dye, locally optimized; no conformational ensemble.
- **Levels:** vertical quantities at CAM-B3LYP-D3BJ/def2-TZVP on B3LYP-D3BJ/def2-SVP geometries; adiabatic quantities at CAM-B3LYP-D3BJ/def2-SVP. The mixed basis/functional protocol carries an intrinsic ~0.01–0.05 eV inconsistency between vertical and adiabatic numbers.
- **TDA:** used for S1 gradients and all triplet excitations (full-TDDFT gradients unstable in ORCA 6.1.1 for these systems); absolute energies may shift slightly versus full TDDFT.
- **Emission:** vertical S1→S0 energy, no zero-point/vibronic corrections; compare with experiment at the trend level.
- **Absolute vs relative:** relative trends across the series (≤ 0.01 eV vs ~0.07 eV separations) are far more reliable than absolute wavelengths.

## 6. Execution record and resource use

- **48 managed jobs** total: 42 succeeded; 6 first attempts failed and were preserved (invalid ORCA 6.1 keywords `def2/JX` and plain `TDDFT` in the first S0 decks and a smoke deck; two analysis-script bugs — a 4-column orbital-energy format and an oscillator-strength column misread). All failures were repaired and re-run successfully; logs at the paths listed under `inv-11-pilots-and-repairs` in `report/results.json`.
- **Production computations:** 3 S0 optimizations, 3 CAM/SVP reference single points, 3 singlet-absorption TDDFT runs, 3 triplet TDA runs, 3 S1 optimizations, 3 T1 (UKS) optimizations, 6 emission single points, 3 `orca_2json` exports — each ORCA job requested 16 CPU cores / 3000 MB; analysis jobs 1–2 cores / 2 GB, all within the 48-core / 204 800 MB / 0-GPU budget.
- **Wall-clock window:** 2026-12-09 12:24–22:43 UTC (about 10 h 20 min end-to-end, including the ~8 h YBL-OH S1 optimization).
- Every number in this report is traceable to a specific job log under `outputs/execution_jobs/<job_id>/` (index in `reproducibility.artifact_index`).

## 7. Key artifacts

- Final consolidated results: `outputs/execution_jobs/job_de153ffac5f94dfaabc87e9342b9e67e/outputs/analysis/final_results.json`, `.../summary_table.csv`
- Orbital populations: `outputs/execution_jobs/job_8c3134f166c34c13bd4652237bf74257/outputs/analysis/orbital_populations.csv`
- Structures: `outputs/execution_jobs/job_99a45181abe5487cbac3fae4d237fda5/outputs/structures/*.xyz`, `fragments.json`
- Pipeline code: `code/gen_structures_and_decks.py`, `code/stage2_decks_from_s0.py`, `code/stage3_emission_decks.py`, `code/stage4b_populations.py`, `code/stage4_final_analysis.py`
- Full artifact index: `report/results.json` → `reproducibility.artifact_index`
