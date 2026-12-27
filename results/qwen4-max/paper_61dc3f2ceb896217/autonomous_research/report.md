# WG-1 photophysics: structural and electronic account of the separated absorption/emission bands and environment-sensitive optical behavior

## 1. Direct answer

WG-1 is the **monocation C56H50N3+** (charge +1, singlet) defined by the supplied isomeric SMILES, with an **E** styryl double bond, an N-ethyl/gem-dimethyl fused **benzoindolium acceptor**, a para-**di-p-tolylaminophenyl** donor on the styryl phenyl ring, and a para-**diphenylaminophenyl** donor on the fused aromatic system. The supplied graph, charge and E configuration were retained and verified (canonical heavy-atom SMILES match; styryl N3–C4=C5–C6 dihedral ≈ 179°).

The separated absorption and emission bands and the environment sensitivity are explained by a **bright intramolecular charge-transfer (ICT) excited state** and its **Franck–Condon relaxation**, computed in the two specified models — **SMD(1,2-ethanediol) solution** and the **isolated molecule**:

| Quantity (CAM-B3LYP/def2-SVP/D4, full TD-DFT) | Isolated molecule | SMD 1,2-ethanediol |
|---|---|---|
| Bright absorption root(s) | S1 2.408 eV / **514.9 nm** (f = 1.46); S2 2.759 eV / 449.4 nm (f = 0.67) | S1 2.659 eV / **466.2 nm** (f = 2.07) |
| Vertical emission (relaxed S1) | not computed (out of scope) | 2.244 eV / **552.6 nm** (f = 2.10) |
| Stokes shift | — | **0.415 eV = 3351 cm⁻¹** (466 → 553 nm) |
| Adiabatic S1 gap | — | 2.271 eV / 545.9 nm |

**Which excitations carry absorption.** The visible response is a single donor→acceptor ICT transition (HOMO/HOMO-1 → LUMO). The LUMO is ≈ 85 % localized on the benzoindolium + styryl acceptor (42.5 % core + 42.9 % styryl phenyl, Loewdin reduced orbital populations); the HOMO/HOMO-1 are rich on the triarylamine donor arms. Unrelaxed excited-state Mulliken analysis shows ≈ 0.4 e transferred from the donor arms to the acceptor on excitation. The state is identified by its **physical character (MO-pair composition + excited-state density), not by root number**, which is not a universal identity across environments (see §6).

**Why absorption and emission are separated.** Absorption is a vertical transition at the relaxed **S0** geometry; fluorescence is a vertical transition at a relaxed **S1** geometry. The S1 relaxation redistributes bond order along the styryl bridge (C4=C5 1.420 → 1.386 Å; C3–C4 1.324 → 1.375 Å, quinoidal shift) and twists the di-p-tolylamine arm (C9–C10–N11–C12 −22.0° → −30.0°), while the rigid acceptor core and the planar E styryl configuration are preserved. The resulting Stokes shift (0.415 eV) is accounted for by the reorganization energies **λ_S1 = 0.236 eV** and **λ_S0 = 0.209 eV**.

**Why the optical behavior is environment-sensitive.** The absorption shifts by **+0.251 eV** from vacuum to ethanediol, decomposed into a **reaction-field contribution of +0.278 eV** and a **geometry contribution of −0.027 eV**. The polar continuum stabilizes the charge-separated ICT state (large excited-state dipole; S0 dipole ≈ 15.5 D in SMD), so the transition energy responds strongly to solvent polarity, while the rigid core keeps the structural contribution small. This is the electronic origin of the polarity-dependent optical behavior.

**Limits of the environmental interpretation.** The experimental observations (glycerol: absorption 582 nm / emission 710 nm; ethanol/petroleum-ether 1:9: enhanced emission at 650 and 710 nm; emission stronger in glycerol than PBS and rising with glycerol fraction) are in **different media** than the ethanediol/vacuum models. The calculations establish the ICT character, the Stokes-shift mechanism, and the polarity (reaction-field) sensitivity, and they show that the triarylamine/biaryl torsions are soft coordinates (CREST biaryl |twist| 37–143°). These are the structural prerequisites for a rigidity/viscosity-gated non-radiative decay, **consistent with** the reported emission enhancement in viscous/rigid media. However, **no twisted-state pathway, viscosity-dependent rate, aggregate dynamics, or biological performance was computed** (explicitly out of scope), so a specific "molecular-rotor / TICT" mechanism is offered only as a hypothesis, not a demonstrated result.

## 2. Action sequence, software, method and key parameters

All scientific calculations were run as managed Chemistry-MCP jobs (native ORCA, predefined Actions, and managed analysis programs). Temperature: standard 298 K SMD parametrization; no thermal/MD sampling beyond the CREST conformer search.

1. **Identity + 3D embedding** — `generate_3d_structure` (RDKit ETKDG, seed 42) on the supplied SMILES; managed analysis (`code/wg1_prep_identity.py`, runtime `core`) verified the heavy-atom isomeric graph, formula C56H50N3+, charge +1, singlet, E styryl, and wrote a fixed 1-based atom map.
2. **Conformer search** — `generate_conformer_ensemble` (CREST, **GFN2-xTB / ALPB**), 8 kcal/mol window. ALPB *ethyleneglycol* is not parametrized in xTB (first attempt failed); **ALPB ethanol** was used as a polar-protic surrogate. 36 conformers retained.
3. **S0 optimization (both models)** — native **ORCA 6.1.1**, `! CAM-B3LYP def2-SVP def2/J RIJCOSX D4 Opt TightSCF SlowConv`, charge +1 singlet; **SMD(1,2-ethanediol)** (ε = 40.245, n = 1.4318) for solution, no continuum for vacuum. `%pal nprocs 16`, `%maxcore 2500`. Both converged.
4. **Vertical absorption** — native ORCA full **TD-DFT (RPA, `tda false`)**, 8 singlet roots, `DoNTO true`, `UPOP true IROOT 1`, `Print[P_MOs]`/`P_ReducedOrbPopMO_L`; **LR-CPCM non-equilibrium** for vertical excitations in SMD. A **TDA** (`tda true`) cross-check was run in vacuum.
5. **S1 relaxation (solution)** — native ORCA excited-state optimization, full TD-DFT analytic gradient, `IROOT 1`, `FOLLOWIROOT TRUE`, **LR-CPCM equilibrium**; converged in 17 cycles, root 1 tracked throughout.
6. **Emission + S0-at-S1** — native ORCA vertical TD-DFT (6 roots) at the relaxed S1 geometry (emission energy, LR-CPCM non-equilibrium) and an S0 single point at the same geometry (ground-state reorganization).
7. **Shift decomposition** — native ORCA vacuum TD-DFT at the SMD S0 geometry to separate geometry vs reaction-field contributions.
8. **Managed analysis** — `code/wg1_parse_tddft.py` (spectra, NTO, fragment charges/orbital populations), `code/wg1_geom_compare.py` (Kabsch RMSD + internal coordinates), `code/wg1_crest_summary.py`, and `code/wg1_final_summary.py` (Stokes shift, reorganization, solvatochromic decomposition).

**Energy convention.** Vertical absorption/emission energies are read directly from the ORCA ABSORPTION SPECTRUM tables (LR-CPCM non-equilibrium). Reorganization energies use single-convention `CIS/TD-DFT TOTAL ENERGY` blocks: λ_S1 = E(tot)_S1(R_S0) − E(tot)_S1(R_S1) (first vs last S1-opt cycle), λ_S0 = E(SCF)(R_S1) − E(SCF)(R_S0) from the same run. Conversions: 1 Eh = 27.211386245988 eV; 1 eV = 8065.543937 cm⁻¹; λ(nm) = 1239.841984 / E(eV).

## 3. Important intermediate results

- **Identity (I1):** 109 atoms (C56 H50 N3), charge +1, singlet; canonical heavy-atom SMILES equals supplied graph; styryl dihedral 179.3° = E.
- **Conformers (I2):** 36 conformers, 0–3.177 kcal/mol; global minimum E (dihedral 178.4°); biaryl |twist| 37.2–143.2° (soft); Z-styryl only higher in the window.
- **S0 minima (I3):** E_S0(SMD) = −2325.384493 Eh; E_S0(vac) = −2325.320252 Eh. Heavy-atom RMSD(SMD,vac) = 0.200 Å, localized in the two triarylamine arms (fragment RMSD 0.075–0.079 Å); core/bridge < 0.01 Å. Styryl C4=C5 = 1.420 Å (SMD), 1.411 Å (vac); bridge planar/E in both.
- **Absorption SMD (I4):** root 1 = 2.659 eV / 466.2 nm, f = 2.07; composition HOMO(202)→LUMO(203) 0.441 + HOMO-1(201)→LUMO 0.434. LUMO acceptor share 85.4 %. Δq(excited−GS): di-p-tolylamine +0.200, diphenylamine +0.007, benzoindolium −0.171, styryl phenyl −0.125, bridge −0.115 (≈ 0.4 e donor→acceptor). S0 dipole 15.51 D.
- **Absorption vacuum (I4):** root 1 = 2.408 eV / 514.9 nm, f = 1.46 (HOMO→LUMO 0.588 + HOMO-1→LUMO 0.336); root 2 = 2.759 eV / 449.4 nm, f = 0.67 (HOMO-1→LUMO 0.576). TDA cross-check: root 1 = 2.466 eV, root 2 = 2.866 eV (same ordering/character).
- **S1 relaxation (I5):** converged; relaxed S1 still bright ICT (HOMO→LUMO 0.656, f = 2.10). Styryl C4=C5 1.420 → 1.386 Å; C3–C4 1.324 → 1.375 Å; di-p-tolylamine twist −22.0° → −30.0°; heavy-atom RMSD(S0,S1) = 0.377 Å (donor arm 0.133 Å, core 0.021 Å). E/planarity preserved.
- **Emission (I5):** 2.244 eV / 552.6 nm, f = 2.10 (LR-CPCM non-equilibrium at R_S1).
- **Summary (I6):** Stokes shift 0.415 eV / 3351 cm⁻¹; λ_S1 = 0.236 eV, λ_S0 = 0.209 eV (equilibrium sum 0.445 eV; non-eq−eq offset −0.030 eV); adiabatic gap 2.271 eV / 545.9 nm. Solvatochromic shift +0.251 eV = reaction-field +0.278 eV + geometry −0.027 eV.

## 4. Output files (workspace-relative)

- Identity / atom map: `outputs/execution_jobs/job_d0b696ad8618438fb55de6889a64ba7e/outputs/wg1_identity_atommap.json`, `.../wg1_embed.xyz`
- Conformer ensemble: `outputs/execution_jobs/job_8860615468954583afad17288849fe96/outputs/generate_conformer_ensemble/crest/c997f9b92d5b/crest_conformers.xyz`; summary `outputs/execution_jobs/job_6e5a3cdc16f943479323545f469ea73c/outputs/analysis/crest_ensemble_summary.json`
- S0 geometries/logs: `outputs/execution_jobs/job_106608afb7474afdb5afb05eb636526d/{input.xyz,stdout.log}` (SMD), `outputs/execution_jobs/job_99734b3ffed7462a96b3d6f641d88e6f/{input.xyz,stdout.log}` (vacuum)
- Absorption analyses: `outputs/execution_jobs/job_9f8377f1446b4f93b98870dc9329304e/outputs/analysis/abs_smd_tddft_summary.json`, `outputs/execution_jobs/job_6aafb1c2b3724dc78fe8409b6f75d8ed/outputs/analysis/abs_vac_tddft_summary.json`
- S1 geometry/log: `outputs/execution_jobs/job_5eecec13a283435db3b0f54c89573d26/{input.xyz,stdout.log}`
- Emission analysis: `outputs/execution_jobs/job_b4cbab2c2af54fdc9330babf7b4ccbb1/outputs/analysis/emis_smd_tddft_summary.json`; emission log `outputs/execution_jobs/job_f0afdd3cc287401e98ceea21ec0ba0d0/stdout.log`
- Geometry comparisons: `outputs/execution_jobs/job_b865b60e2aa843e29255733f9fdb22ec/outputs/analysis/geom_s0_smd_vs_vac.json`, `outputs/execution_jobs/job_a70fe9418dab49d08d388fb8cedaa399/outputs/analysis/geom_s0_vs_s1_smd.json`
- Final photophysics summary: `outputs/execution_jobs/job_a6f2d5df0af84cdba239099c54755dd6/outputs/analysis/wg1_photophysics_summary.json`
- Analysis programs: `code/wg1_*.py`

## 5. Reaction-energy / Stokes-shift arithmetic

This is a photophysics (not a reaction-energy) task; the relevant arithmetic is the Stokes shift and its reorganization decomposition (SMD ethanediol model):

- Vertical absorption E_abs = 2.659221 eV (466.2 nm); vertical emission E_em = 2.243730 eV (552.6 nm).
- **Stokes shift = E_abs − E_em = 0.415491 eV = 3351.16 cm⁻¹.**
- λ_S1 = [E(tot)_S1(R_S0) − E(tot)_S1(R_S1)] × 27.211386 = (−2325.1424301 − (−2325.151105598)) × 27.211386 = **0.236072 eV**.
- λ_S0 = [E(SCF)(R_S1) − E(SCF)(R_S0)] × 27.211386 = (−2325.226879084 − (−2325.234566863)) × 27.211386 = **0.209195 eV**.
- Equilibrium displaced-surface model: λ_S1 + λ_S0 = 0.445267 eV equals the equilibrium Stokes shift by construction; the −0.030 eV difference from the direct non-equilibrium shift is the equilibrium/non-equilibrium solvation offset.
- Adiabatic gap = [E(tot)_S1(R_S1) − E(SCF)_S0(R_S0)] × 27.211386 = **2.271097 eV (545.9 nm)**.
- Solvatochromic decomposition: total +0.251465 eV = reaction-field +0.278022 eV + geometry −0.026557 eV.

## 6. State identity across environments (why root number is not universal)

In vacuum the two lowest bright roots (S1 2.408 eV, S2 2.759 eV) are the in-phase/out-of-phase combinations of HOMO→LUMO and HOMO-1→LUMO across the two donor arms. In SMD ethanediol the polar reaction field differentially stabilizes the more charge-separated combination, collapsing the bright intensity into a single root 1 (2.659 eV, f = 2.07) and pushing the partner to higher energy (root 2 at 3.508 eV, f = 0.15). Thus "root 1" denotes a different physical mixture in each environment; the states are matched by their **donor→acceptor CT character and oscillator strength**, not by index. The printed ORCA NTO ladder is canonical (identical orbital indices for every root), so character was assigned from the per-root MO-pair weights and the unrelaxed excited-state Mulliken densities, and the vacuum ordering was validated with a TDA cross-check.

## 7. Established results vs unresolved questions

**Established (computed):** retained E-configured monocation identity; bright donor→acceptor ICT absorption in both models; relaxed bright ICT S1 in solution; quantitative Stokes shift (0.415 eV) and reorganization energies; bond-order/quinoidal bridge relaxation and donor-arm twist; reaction-field-dominated positive solvatochromism (+0.278 eV field vs −0.027 eV geometry); soft triarylamine/biaryl torsions.

**Unresolved / out of scope:** the specific non-radiative mechanism behind the viscosity/rigidity-dependent emission enhancement (no twisted-state pathway or rates computed); quantitative reproduction of the glycerol (582/710 nm) and ethanol/petroleum-ether (650/710 nm) bands (different media than the ethanediol/vacuum models); aggregate dynamics and biological performance. A "molecular-rotor/TICT" label is a hypothesis consistent with the soft torsions and CT character, not a demonstrated mechanism. Absolute CAM-B3LYP/def2-SVP energies carry functional/basis error (computed SMD absorption blue-shifted vs the glycerol experiment).

## 8. Failed/incomplete attempts (retained honestly)

- Two early native ORCA S0 jobs (`wg1_orca_gs_smd_opt_v1`, `wg1_orca_gs_vac_opt_v1`) exited with status 11: `TightSCF` was incorrectly placed inside the `%scf` block. Corrected to the simple-input keyword and rerun successfully (v2).
- First CREST attempt (`wg1_crest_gfn2_alpb_eg_ew8_v1`) failed: ALPB *ethyleneglycol* is not parametrized in xTB (`solvent 'ethyleneglycol' is not parametrized`). Repeated with ALPB ethanol (surrogate) successfully.
- An initial identity check compared explicit-H vs implicit-H canonical SMILES strings (false mismatch); corrected to a heavy-atom graph comparison, which matches.