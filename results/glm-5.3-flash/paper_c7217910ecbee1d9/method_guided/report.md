# Effect of B(C6F5)3 ligation on electron acceptance by isolated gas-phase PAl12 (n = 0, 1, 2)

## Direct answer

Using zero-point-corrected adiabatic electron affinities, each species evaluated at its own relaxed
geometry with a free electron as the common zero (AEA = [E+ZPE]_neutral − [E+ZPE]_anion), at
PBE0-D3BJ/def2-SVP with parity-consistent states (neutral doublet, anion singlet):

| n | composition | AEA (eV) | change vs previous n |
|---|---|---|---|
| 0 | PAl12 | **1.749** | — |
| 1 | PAl12(BC18F15) | **6.271** | **+4.522** (first ligand) |
| 2 | PAl12(B₂C₃₆F₃₀) | **3.942** | **−2.328** (second ligand) |

Electron acceptance is **strongly enhanced by the first ligand (+4.5 eV)** and then **substantially
but only partially reversed by the second (−2.3 eV)** — a strongly non-monotonic dependence.
Arithmetic of each AEA (energies in Eh):

- n=0: (−3248.300297 + 0.017217) − (−3248.363612 + 0.016268) = 0.064278 Eh = 1.749 eV
- n=1: (−5452.806177 + 0.174050) − (−5453.036816 + 0.174239) = 0.230550 Eh = 6.271 eV
- n=2: (−7657.297240 + 0.332516) − (−7657.442120 + 0.332514) = 0.144949 Eh = 3.942 eV

## What was computed (action sequence, backends, methods)

1. **Structure generation** (`code/build_structures.py`): intact C₃ᵥ B(C₆F₅)₃ ligands built
   procedurally (B–C 1.566 Å, C–C 1.395 Å, C–F 1.345 Å, 22° propeller twist) on three
   symmetry-distinct Al approach axes (radial outward / nearest-neighbour Al-pair blend /
   P-direction blend); the idealized P-centered icosahedron from `data/bare_core_initial.xyz` was
   relaxed, not constrained. The n=2 second-ligand orientation was chosen by scanning axis variants
   × 12 propeller phases for maximum minimum ligand–ligand separation. Record:
   `outputs/analysis/structure_construction_summary.json`.
2. **GFN2-xTB screening** (xTB 6.7.1, `--gfn 2 --opt tight`): all six composition/charge candidates
   relaxed; all converged with intact ligand frameworks. xTB AEAs (4.45/10.91/7.61 eV) were strongly
   level-dependent and used only for screening, never reported as results.
3. **DFT optimization** (ORCA 6.1.1, PBE0-D3BJ def2-SVP RIJCOSX TightSCF Opt, 12 cores, 5000 MB/core):
   six endpoints (n=0/1/2 × neutral doublet/anion singlet) independently relaxed; the n=0 anion
   required a 50-cycle run + continuation. All converged ("HURRAY"/normal termination).
4. **Frequency analysis** (PBE0/def2-SVP Freq): 0 imaginary modes for five endpoints; the n=0 anion
   retains a persistent −52 cm⁻¹ soft mode (see limitations). Harmonic ZPEs extracted for every
   endpoint (`outputs/analysis/freq_thermo_eh.json`).
5. **Electronic analysis**: single points with Mulliken/Löwdin populations and spin-resolved orbital
   energies; `orca_2json` exports of MO coefficients + overlap matrix analyzed through a managed
   program (`code/mo_composition.py`) giving MO gross populations (core-P/Al vs ligand) for every
   frontier level; vertical EAs from anion single points at frozen neutral geometries; free-ligand
   reference optimization for binding energies.

Key parameters: isolated gas phase; SCF convergence TightSCF; harmonic frequencies at 298.15 K
(unscaled); AEA defined with ZPE only (no thermal free-energy term), per task convention.

## State/structure domain actually covered

- All three compositions at full composition, both charge states, parity-consistent states:
  171/172, 419/420, 667/668 electrons (neutral doublet, anion singlet).
- Six relaxed, frequency-characterized endpoints (`outputs/structures/*_pbe0_def2svp_opt.xyz`).
- Site coverage: three approach-axis variants and three n=2 relative placements built and screened
  at xTB; **one representative per composition refined at DFT** (n1A Al(2)-site start; AA two-ligand
  arrangement). Global-minimum status is **not** claimed.
- No alternative multiplicity was scanned at DFT; mild spin contamination in the doublets
  (⟨S²⟩ 0.770–0.781 vs 0.75 ideal).

## Electronic evidence: neutral-ligation redistribution vs attachment response

These two effects were analyzed **separately**:

**(a) Neutral ligation (redistribution within the open-shell complex).**
Mulliken group charges on the relaxed neutrals: ligand −0.42 e at n=1; at n=2 the sharing is asymmetric — ligand 1 carries +0.147 e (it donates density back to the core) while ligand 2 carries −0.444 e (it receives density), a net −0.297 e split between them. The open-shell SOMO migrates from the
Al shell onto the ligand acceptor: composition changes from **98% Al (bare)** to **89% ligand / 11%
core (n=1)** and **88% ligand (n=2)**. Binding is modest and weakens with the second ligand
(electronic BE −1.15 eV first, −0.75 eV incremental), with neutral B···Al contacts of 3.0–4.1 Å.
This is polarization/charge redistribution — **not integer electron transfer** (Mulliken values are
fractional and partition-dependent).

**(b) Attachment (adding one electron).**
In the relaxed anions the added electron occupies a **core-centered orbital at n=0 and n=1**
(anion HOMO 98% Al at n=0, 95% Al at n=1), the core expands (avg P–Al 2.647 → 2.678 Å at n=0), and
the ligands swing inward to chemisorbed B–Al contacts of 2.2–2.6 Å (vs 3.0–4.1 Å neutral). At n=2
the attachment orbital becomes mixed (62% core / 38% ligand). Attachment therefore triggers a
structural reorganization of the whole cluster, distinct from the neutral polarization event.

**(c) AEA–VEA decomposition.**
Vertical EAs at frozen neutral geometries rise only mildly (1.385 → 1.814 → 2.132 eV; +0.43/+0.32 eV),
while the adiabatic values change by +4.52/−2.33 eV. The relaxation energy of the electron-added
cluster grows from 0.36 eV (n=0) to 4.46 eV (n=1) and shrinks to 1.81 eV (n=2). **The first-ligand
enhancement is dominated by anion structural relaxation, not the instantaneous level shift.**

**(d) Level correspondence (eigenvalues as levels only, never as affinities).**
- Bare core: SOMO −4.43 eV, LUMO −2.75 eV, both 98% Al — a delocalized, superatom-like shell.
- One ligand: ligand π* level rises above the core SOMO in the neutral, but after attachment the
  anion HOMO (−2.91 eV) is 95% core — the ligand polarizes but does not capture the electron.
- Two ligands: the neutral LUMO itself becomes ligand-localized (97% π* at −3.61 eV) and the anion
  attachment orbital is mixed, so the accepting level shifts back toward the ligand manifold and
  AEA falls.

## Superatomic character: what the evidence establishes and what it cannot

**Established:** the bare PAl₁₂ frontier manifold is Al-shell-localized (98% Al, 2% P, 0% ligand);
the attachment orbitals of the n=0 and n=1 anions remain in this shell; ligation does not destroy
the core manifold through n=1 and only partially mixes it at n=2.

**Cannot be established from this evidence:** a complete superatomic (jellium) shell configuration.
That would require (i) a defensible partition of delocalized vs ligand-localized electrons,
(ii) an angular-momentum (l-shell) decomposition of the core manifold, and (iii) a systematic
electron-count series — none of which a Mulliken projection or a single orbital eigenvalue provides.
The small HOMO–LUMO gaps of the bare cluster also leave possible multireference character
unexamined. This inference is bounded to the studied PAl₁₂(B(C₆F₅)₃)₀₋₂ family.

## Important intermediate results (files)

| quantity | value | file |
|---|---|---|
| ZPE-corrected AEAs + terms | 1.749 / 6.271 / 3.942 eV | `outputs/analysis/aea_final.json` |
| per-endpoint ZPE/enthalpy/Gibbs | e.g. ZPE(n0 neutral) = 0.017217 Eh | `outputs/analysis/freq_thermo_eh.json` |
| vertical EAs | 1.385 / 1.814 / 2.132 eV | `outputs/analysis/vea_eV.json` |
| ligand binding (electronic) | −1.15 / −0.75 eV | `outputs/analysis/ligand_binding_eV.json` |
| frontier levels + group charges | all six endpoints | `outputs/analysis/sp_orbitals_mulliken.json`, `mulliken_group_charges.csv` |
| MO gross populations (core/ligand) | frontier levels | `outputs/analysis/mo_composition.json` |
| endpoint SCF energies | Eh | `outputs/analysis/dft_endpoint_energies_eh.json` |
| consolidated narrative data | — | `outputs/analysis/electronic_analysis_summary.json` |

Relaxed structures: `outputs/structures/n{0,1A,2AA}_{neutral,anion}_pbe0_def2svp_opt.xyz`,
`outputs/structures/BC6F5_free_pbe0_def2svp_opt.xyz`. Job logs with SHA256:
`outputs/analysis/job_log_hashes.json`, `outputs/analysis/artifact_hashes.json`.

## Execution summary

34 engine launches (xTB pilots, DFT opts/freqs/SPs, orca_2json exports, managed analysis programs);
7 terminal failures (one invalid `%scf MaxRam` keyword, one memory-limited 81-atom frequency job)
diagnosed and rerun successfully; `report/results.json` records every execution with its job id.

## Limitations and unresolved questions

- **Basis/method**: def2-SVP is qualitative-grade; no higher-level benchmark. Bounded method
  uncertainty ~0.3–0.4 eV per endpoint (~0.5 eV on the changes). xTB screening differs from DFT by
  >2.7 eV on AEA(n1), illustrating level sensitivity.
- **Arrangement coverage**: one DFT-refined site/arrangement per composition; alternatives were
  screened only at xTB and not ranked at DFT. The n=2 change (−2.33 eV) is specific to the refined
  asymmetric AA arrangement.
- **n=0 anion soft mode**: a −52 cm⁻¹ mode persists after re-optimization (energy invariant to
  4×10⁻⁵ Eh) — an extremely floppy framework mode at the harmonic resolution limit; minimum status
  is supported but not certificate-grade.
- **No DFT multiplicity scan**; doublets show mild spin contamination.
- **No thermal free-energy term** in the reported AEA (per the chosen definition); 298 K
  thermochemistry is printed in the frequency logs for reference.
- No EDA/NOCV energy-decomposition or CASSCF-type multireference check was performed; the
  relaxation-vs-vertical attribution is geometry-based.
