# Thermal rearrangement preference of the cyclopropane-bridged bis(dienyl) system 3a

## Direct answer

Within this finite GFN2-xTB investigation, the **classic vinylcyclopropane-type rearrangement (M2)** — cleavage of the cyclopropane bond **C2–C3** with formation of a new **C10–C2** sigma bond (five-membered ring C1–C8–C10–C2–C3) — is the **kinetically favored product-forming rearrangement** of the supplied dibutadienylcyclopropane **3a**:

| Pathway | Forming bond | ΔE‡ (kcal/mol) | ΔG‡, 298.15 K (kcal/mol) | TS validation |
|---|---|---|---|---|
| **M2 classic VCP-type** | C10–C2 | **+76.1** | **+72.5** | 1 imaginary mode (−45.2 cm⁻¹) |
| M3 vinylogous VCP-type | C16–C2 | +165.1 | +151.8 | 1 imaginary mode (−371.7 cm⁻¹) |
| M1 Cope/DVCPR-type | C10–C13 | **unresolved** | — | no saddle point found (see below) |

All values are referenced to the **same** lowest reactant conformer (GFN2-xTB minimum, E = −30.564104 Eh), i.e. the arithmetic is `ΔE‡ = E(TS) − E(reactant)` on one surface with one declared atom order. The ~89 kcal/mol margin between M2 and M3 is far larger than the semiempirical error scale, so the preference is robust; M1 is reported honestly as unresolved rather than ranked.

Product stabilities (same reference): p_vvcp −19.9, p_vcp −15.4, p_cope −8.4 kcal/mol — the vinylogous product is the most stable, but its pathway is by far the slowest, so **kinetic (not thermodynamic) control selects the M2 product**.

## Workflow, software and key parameters

| Stage | Tool | Method/settings |
|---|---|---|
| Structure building | RDKit 2025.09.5 (managed `submit_analysis_program`, runtime `core`) | mapped SMILES → 25-atom models, ETKDGv3 + MMFF94s, chirality enforced; `code/build_structures_full.py` |
| Reactant/product minima | xTB 6.7.1 via `optimize_geometry` (xtb backend, batch) | GFN2-xTB, `--opt tight`, charge 0, uhf 0 |
| Saddle-region guesses | xTB 6.7.1 native jobs with `$constrain` xcontrol blocks | GFN1-xTB, distance constraints (fc = 0.5 Eh/Bohr²), `--opt tight` |
| TS location | pysisyphus via `locate_transition_state` | RS-PRFO, xtb GFN2 calculator, hessian_init=xtb, gau convergence, ≤300 cycles |
| NEB corridors | pysisyphus via `search_reaction_path` | CI-NEB, 11 images, IDPP, climb=true |
| Hessians/thermochemistry | xTB 6.7.1 native `--hess` | GFN2-xTB, **T = 298.15 K, 1 atm ideal gas RRHO** |
| Electronic characterization | xTB WBO files, HL gaps, UHF triplet SPs | GFN2-xTB closed-shell vs `--uhf 2` probes |

Temperature 298.15 K and the 1 atm ideal-gas standard state were declared once and used for every stationary point. Charge 0 / multiplicity 1 were declared explicitly in every job (strict electronic-state policy).

## Evidence trail

**1. Stationary points.** Reactant minimum `outputs/structures/r3a_full_gfn2_xtbopt.xyz` (Hessian: 0 imaginary modes, HL gap 3.05→3.57 eV). Products: `p_vcp_full_gfn2_xtbopt.xyz`, `p_vvcp_final_gfn2_xtbopt.xyz` (re-optimized along a −43 cm⁻¹ mode to reach a true minimum), `p_cope_full_gfn2_xtbopt.xyz` — all 25-atom, single map order (heavy maps 1–20, H maps 26–39).

**2. Transition states.** `pysis_ts_vcp_gfn2.xyz`: C2–C3 = 3.60 Å (broken), C1–C3 = 1.32 Å (vinyl π), **C10–C2 = 1.96 Å forming**, exactly one imaginary frequency. `pysis_ts_vvcp_gfn2.xyz`: C2–C3 = 3.61 Å, **C16–C2 = 2.51 Å forming** (C10–C2 still 2.46 Å), exactly one imaginary frequency. Both found by RS-PRFO from constrained GFN1 regions.

**3. Mechanistic character.** Forming-bond WBOs 0.39 (M2) and 0.37 (M3); breaking C2–C3 WBO drops below the print threshold from ~0.95 in the reactant; spectator π bonds shift smoothly. Closed-shell HL gaps 1.29/0.60 eV; singlet–triplet gaps 33.7/18.5 kcal/mol at the TSs (71.0 at reactant). → **Concerted, predominantly closed-shell pericyclic saddle points**, not open-shell diradicals — established from computed WBOs/gaps/spin probes, not from the supplied spin label.

**4. Bridge organization.** In both TSs the *same* cyclopropane bond C2–C3 is fully broken while the adjacent C1–C3 contracts to a vinyl π bond; the side arms preorganize the forming bond. M3 is penalized because C16 (diene terminus) must reach across the cleavage face: 6.15 Å in the reactant and 2.51 Å even at its TS, versus 3.75 Å → 1.96 Å for M2's C10–C2 approach. This purely geometrical account explains the +89 kcal/mol barrier difference without a separate strain decomposition (as permitted by the task scope).

**5. Failed/withdrawn exploratory claims (kept distinct).**
- Turbomole-style `$opt ts=yes` decks were rejected by xtb ("coordinates not present") → switched to XYZ + `$constrain` xcontrol format (jobs `job_eabed0b6…`, `job_c0bf27c0…`).
- Heavy-atom-only seeds broke atom-count consistency → all models rebuilt as full 25-atom mapped molecules (`job_25d186cb…`, `job_a0a0e26b…`).
- The initial M2 constrained guess falls into the M3 product basin under free GFN2 optimization — recorded and **withdrawn** as a pathway assignment (`claim_vcp_guess_error`).
- Two RS-PRFO searches for the **M1 (Cope/DVCPR)** TS converged to minima (0 negative eigenvalues), and the NEB R→p_cope highest image is unconverged with 4 imaginary modes → M1 kept **unresolved**, its 121.5 kcal/mol NEI height quoted only as bracketing evidence.

## Key files

- Structured evidence: `outputs/structures/evidence_summary.json` (all energies, gaps, WBOs, job IDs)
- TS structures: `outputs/structures/pysis_ts_vcp_gfn2.xyz`, `outputs/structures/pysis_ts_vvcp_gfn2.xyz`
- TS WBOs: `outputs/structures/pysis_ts_vcp_gfn2.wbo`, `outputs/structures/pysis_ts_vvcp_gfn2.wbo`
- Native logs (staged): `outputs/evidence_stage/job_*.log`; full native jobs under `outputs/execution_jobs/<job_id>/`
- Analysis code: `code/build_structures_full.py`, `code/assemble_evidence.py`
- Constraint decks: `outputs/structures/ts_vcp.inp`, `outputs/structures/ts_vvcp.inp`, `outputs/structures/ts_cope.inp`

## Reaction-value arithmetic (explicit)

- ΔE‡(M2) = (−30.442900442358) − (−30.564104322018) Eh = +0.12120388 Eh × 627.509474 = **+76.06 kcal/mol**
- ΔG‡(M2, 298.15 K) = (−30.277975960421) − (−30.393450257390) Eh = **+72.46 kcal/mol**
- ΔE‡(M3) = (−30.301010661187) − (−30.564104322018) Eh = **+165.09 kcal/mol**
- ΔG‡(M3, 298.15 K) = (−30.151592427309) − (−30.393450257390) Eh = **+151.77 kcal/mol**
- Product ΔE: p_vvcp = (−30.595786484000) − (−30.564104322018) = **−19.88**; p_vcp = **−15.40**; p_cope = **−8.43** kcal/mol

## Limitations

1. GFN2-xTB semiempirical level: absolute barriers carry ~5–10 kcal/mol uncertainty; no DFT/ab initio refinement was performed in this finite investigation (the M2/M3 margin exceeds this error).
2. No validated Cope/DVCPR transition state: M1 is unresolved; its barrier is only bracketed by an unconverged, multi-imaginary NEB image.
3. RRHO thermochemistry treats the TS reaction-coordinate mode as a real vibration; quasi-harmonic corrections were not applied.
4. IRC integration was not run; TS→product connectivity rests on forming/breaking bond patterns, WBOs, downhill constrained-region optimizations and NEB corridors.
5. Conformational preparation screened 300 MMFF94s conformers and refined the lowest seed; other conformers were not exhaustively refined (same reference used for all competing pathways, so the comparison stays internally consistent).
