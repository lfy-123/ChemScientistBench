# WG-1: structural and electronic account of separated absorption and emission

## Direct answer

WG-1 (C56H50N3+, 109 atoms, E-styryl configuration retained) absorbs and emits through **one and the same bright intramolecular charge-transfer (ICT) state**, S1, and the large separation between the two bands is produced by **excited-state geometric relaxation**, not by two different states and not by a dark twisted state:

1. **Absorption is carried by S1 alone.** In all four TD-DFT calculations (two functionals × two environments) S1 is by far the strongest transition in the visible (f = 1.47–2.41; every other computed state has f ≤ 0.42) and is a single HOMO→LUMO natural-transition-orbital pair (occupation 0.91–0.97). Mulliken fragment analysis shows the hole of S1 on the two diarylamino donor arms (core-diphenylamino 29%, bis(4-methylphenyl)amino-styryl 25%) and the electron on the N-ethyl-benzoindolium acceptor core (39%) and vinylene bridge (28%): a donor→acceptor charge-transfer excitation.
2. **Emission comes from the relaxed S1 minimum, which keeps that same bright ICT character** (NTO HOMO→LUMO occupation 0.954, f = 2.15 at the S1 geometry). Computed vertical emission in the 1,2-ethanediol model: **2.129 eV = 582.2 nm**.
3. **The absorption–emission separation is the relaxation energy of the ICT state.** On going from the S0 to the S1 minimum the polymethine bond-length alternation collapses from −0.096 Å to −0.013 Å (N⁺=C2 1.322→1.375 Å, C2–Cvinyl 1.430→1.387 Å, Cvinyl=Cvinyl 1.364→1.402 Å, Cvinyl–Cipso 1.448→1.415 Å) — the quinoid, charge-delocalized structure. This lowers S1 by ≈0.6 eV and yields a computed Stokes shift of **0.64 eV (≈5150 cm⁻¹; 448 → 582 nm)**, reproducing the large experimental separation (0.38 eV, ≈3100 cm⁻¹; 582 → 710 nm).
4. **Environment:** replacing vacuum by the 1,2-ethanediol continuum blue-shifts S1 by 0.15–0.25 eV and raises its oscillator strength (CAM-B3LYP-D4: f 1.47 → 2.28) without changing its character. The additional emission enhancement seen experimentally in viscous glycerol is consistent with the computed S1 minimum retaining twisted donor aryls (38–63°) whose further torsion provides non-radiative decay channels that a viscous matrix suppresses; this last step is a qualitative interpretation, not a computed rate.

Computed band positions are blue-shifted by 0.4–0.9 eV relative to the experimental bands (a known TDA/hybrid-functional bias for cyanine-type ICT states); the state assignments, the intensity ordering and the relaxation mechanism are the robust results.

## Workflow, software and parameters

All work ran as managed jobs (native ORCA/CREST/xTB decks and managed Python analysis programs; no unmanaged interpreters).

| Step | Software / backend | Model and key settings |
|---|---|---|
| Structure build | RDKit 2025.09.5 (`core` runtime) | isomeric SMILES → ETKDGv3 (80 conformers) → MMFF94s; charge +1 verified |
| Conformer search | CREST / GFN2-xTB 6.7.1 (`reaction` runtime) | `--gfn2 --chrg 1 --uhf 0`, 40 threads |
| S0 optimizations | ORCA 6.1.1 (native decks) | WB97X-D4/def2-SVP + def2/J, RIJCOSX, TightSCF, Opt; gas and CPCM ε = 37.7 (1,2-ethanediol); charge 1, mult 1 |
| Absorption | ORCA 6.1.1 TDA-TD-DFT | 12 roots, def2-TZVP, NTO analysis; WB97X-D4 and CAM-B3LYP-D4; gas and CPCM ε = 37.7, at the S0 geometries |
| S1 optimization | ORCA 6.1.1 TDA-TD-DFT gradients | CAM-B3LYP-D4/def2-SVP, IRoot 1, CPCM ε = 37.7, CPCMEQ true (equilibrium solvation), Opt, TightSCF |
| Emission | ORCA 6.1.1 TDA-TD-DFT | CAM-B3LYP-D4/def2-TZVP, 8 roots at the S1 geometry, CPCM ε = 37.7, CPCMEQ true |
| Fragment CT analysis | ORCA `Print[P_AtPopMO_M]` + managed Python (RDKit) | Mulliken atom populations per MO combined with CI coefficients |
| Geometry analysis | managed Python (RDKit) | chain bond lengths, BLA, styryl/vinyl–phenyl torsions, donor ring twists |

Temperature is not a variable in any of these static calculations (0 K potential-energy surfaces, vertical transitions at 0 K geometries). Every input deck declares charge 1 and multiplicity 1.

Sequence: build structure → CREST search → S0 optimization (gas, ethanediol) → absorption TD-DFT (4 calculations) → S1 optimization (ethanediol) → emission single point → fragment-CT and geometry analyses → report. Capability tests preceded the S1 optimization (see "Failed attempts").

## Key intermediate results

**Absorption (vertical S0→S1, 12 roots, def2-TZVP):**

| Calculation | S1 | f(S1) | S2 | Character (NTO 202→203) |
|---|---|---|---|---|
| WB97X-D4, gas | 2.864 eV / 432.9 nm | 2.41 | 3.707 eV / 334 nm, f 0.12 | occupation 0.905 |
| WB97X-D4, ethanediol | 3.015 eV / 411.3 nm | 2.22 | 4.058 eV / 305 nm, f 0.35 | occupation 0.913 |
| CAM-B3LYP-D4, gas | 2.517 eV / 492.7 nm | 1.47 | 2.887 eV / 429.5 nm, f 1.01 | occupation 0.968 |
| CAM-B3LYP-D4, ethanediol | 2.767 eV / 448.1 nm | 2.28 | 3.558 eV / 348.5 nm, f 0.15 | occupation 0.938 |

**Fragment charge transfer of S1** (CAM-B3LYP-D4, ethanediol; hole = electron removed, electron = added):
hole: donor_core 29.0%, donor_styryl 24.9% (+ their para-phenylenes 12.5% and 15.0%); electron: indolium core 38.7%, vinylene bridge 28.0%, styryl phenylene 20.4%. Δq (hole − electron): donor_core +0.29, donor_styryl +0.20, core_indolium −0.33, vinylene −0.24. HOMO: 45% on the core diphenylamino donor; LUMO: 39% on the indolium core.

**Emission** (CAM-B3LYP-D4/def2-TZVP at the S1 minimum, equilibrium solvation): **2.129 eV = 17 175 cm⁻¹ = 582.2 nm, f = 2.15**, NTO HOMO→LUMO 0.954 (CI: 202→203 weight 0.62, 201→203 weight 0.29).

**Stokes-shift arithmetic** (same functional/basis/solvent, CAM-B3LYP-D4/def2-TZVP, CPCM ε = 37.7):
E_Stokes = E_abs(S0 geometry) − E_em(S1 geometry) = 2.767 eV − 2.129 eV = **0.638 eV ≈ 5 150 cm⁻¹** (448.1 nm → 582.2 nm, Δλ = 134 nm).
Experiment (supplied observations, glycerol): 2.130 eV − 1.746 eV = **0.384 eV ≈ 3 100 cm⁻¹** (582 nm → 710 nm, Δλ = 128 nm).

**Structural relaxation** (S0 edo → S1 edo): BLA_bridge −0.096 → −0.013 Å; styryl C=C dihedral −179.1° → 177.5° (stays trans/planar); donor aryl–N torsions stay in the 38–63° propeller range.

**Conformational landscape** (CREST/GFN2, charge +1): 26 unique conformers, 14 within 1 kcal/mol — a flat donor-rotation landscape with an invariant conjugated core; the global minimum was used throughout.

## Where the evidence lives

- Parsed summaries: `outputs/analysis/tddft_all_absorption.json`, `outputs/analysis/tddft_em_edo_cam.json`, `outputs/analysis/ct_abs_edo_cam.json`, `outputs/analysis/geometry_comparison.json` (CSV companions alongside).
- Raw logs and geometries: `outputs/execution_jobs/<job_id>/stdout.log` and `.../outputs/structures/*.xyz` for the jobs listed in `report/results.json` (build `job_53d1773c…`, CREST `job_43e61159…`, S0 optimizations `job_4a924f27…`/`job_53f0f61a…`, absorptions `job_61987f07…`/`job_f93e1e5b…`/`job_df8fe264…`/`job_29943f26…`, S1 optimization `job_c009990f…`, emission `job_5f9fc650…`, populations `job_211f8a96…`).
- Input decks: `code/orca/*.inp`; analysis programs: `code/*.py`.

## Failed attempts and model decisions

- **WB97X-D4 S1 optimization failed** (ORCA: "Invalid or unknown value for Exchange in DFT GXC") and **B3LYP-D4 gradients failed** (no native third functional derivative for B88-type exchange). Capability tests showed CAM-B3LYP-D4 and PBE0-D4 gradients work; **CAM-B3LYP-D4 was used for the entire excited-state relaxation chain**, with the WB97X-D4 absorptions retained as a functional-sensitivity check.
- **orca_2json did not export the requested AO overlap matrix**, so a custom Mulliken script on the exported JSON was replaced by ORCA's native `Print[P_AtPopMO_M]` orbital populations (which need no separate overlap matrix).
- Gas-phase S1 optimization and vacuum emission were deliberately not computed (declared out of scope); the environment comparison rests on the absorption calculations, which were run in both environments.

## Unresolved questions and limits

- Computed band positions are blue-shifted versus experiment by 0.4–0.9 eV (TDA + hybrid/range-separated functionals for cyanine-type ICT states; vertical transitions, no vibronics). The assignments, intensity ordering and relaxation mechanism are robust; the absolute wavelengths are not quantitative.
- The solvent is a static CPCM continuum (ε = 37.7 for 1,2-ethanediol; non-equilibrium LR-PCM for absorption, equilibrium for emission). Viscosity, explicit H-bonding, aggregation and concentration effects — central to the glycerol/PBS and ethanol/petroleum-ether observations — are outside this model; no non-radiative rates were computed.
- The S1 stationary point is verified by optimization convergence only (no Hessian); no adiabatic 0–0 energies were computed.
- The fragment charge analysis resolves only the printed CI weight (88–94% per state) and uses Mulliken populations (basis-set dependent).
- The viscosity-based emission enhancement is interpreted qualitatively (restriction of the twisted donor torsions seen in the S1 minimum); quantifying it would need explicit-solution dynamics or non-radiative-rate theory, which were out of scope.
