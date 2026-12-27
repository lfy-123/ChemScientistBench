# Charge-separation destinations in cis-[Pd₂(L)₂(F)₂]⁴⁺ cages C_P and C_T

## 1. Direct answer

**Structural accommodation.** Both intact +4 cages accommodate the specified cis-Pd₂L₄ topology.
After GFN2-xTB relaxation in acetonitrile (ALPB), each Pd(II) node is square-planar PdN₄
(Pd–N = 1.99–2.02 Å; cis N–Pd–N ≈ 88–92°, trans ≈ 177–179°), with the two donor ligands
(P or T) adjacent and the two fluorenone (F) ligands adjacent. Pd···Pd = 13.69 Å (C_P) and
13.96 Å (C_T). The banana-shaped bridging ligands bow outward; donor-core→F-core centroid
separations are 9.26 Å (C_P) and 11.24 Å (C_T), consistent with the ~10 Å Coulomb model input.

**Ground-state donation/acceptance and its origin.** P (N-methylphenothiazine bis-ethynyl-pyridyl)
and T (N,N-bis(9,9-dimethyl-7-pyridylfluoren-2-yl)-4-methoxyaniline) are the electron donors;
F (2,7-bis(pyridyl)fluoren-9-one) is the electron acceptor. PBE0/def2-SVP (ddCOSMO MeCN) on the
intact cages shows the HOMO is ~100 % donor-localized and the LUMO ~99.6–99.7 % F-localized in
both cages. The donor strength ordering T > P (easier to oxidize) follows from the triarylamine
N lone pair conjugated into two fluorene arms plus the p-methoxy donor, versus the phenothiazine
S/N folded π-system; the fluorenone carbonyl provides the low-lying F π* acceptor. Computed
free-ligand vertical IPs (PBE0) are T 4.81 eV < P 5.24 eV < F 6.32 eV, and EAs F 2.90 eV >
P 2.03 eV > T 1.66 eV — independently reproducing the experimental cage oxidation ordering
(C_T +0.34 V < C_P +0.47 V vs Fc/Fc⁺).

**Thermodynamic plausibility of internal charge separation (shared energy balance).**
Using ΔG_PET_model = E_ox(D) − E_red(A) − E₀₀(D) − E_C (eV per event; E_C = +0.04 eV subtracted):

| Channel | E_ox (V) | E_red(A) (V) | E₀₀ (eV) | ΔG (eV) | E₀₀-envelope ΔG (eV) | Plausible? |
|---|---|---|---|---|---|---|
| P*→F (C_P) | +0.47 | −1.60 (F, exp) | 2.737 | **−0.707** | −0.825 … −0.651 | yes, robust |
| P*→Pd (C_P) | +0.47 | −2.516 (Pd, computed) | 2.737 | **+0.209** | +0.091 … +0.265 | no (marginal) |
| T*→F (C_T) | +0.34 | −1.49 (F, exp) | 2.880 | **−1.090** | −1.100 … −1.079 | yes, robust |
| T*→Pd (C_T) | +0.34 | −2.794 (Pd, computed) | 2.880 | **+0.214** | +0.204 … +0.225 | no (marginal) |

**Comparative driving tendencies.** The ligand (F) destination is thermodynamically plausible in
both cages; the metal (Pd) destination is nominally endergonic. T*→F is more exergonic than P*→F
by 0.383 eV (nominal), driven by T's lower oxidation potential outweighing its slightly larger E₀₀
and less-negative F reduction. Within each cage the F channel is more exergonic than the Pd channel
by 0.92 eV (C_P) / 1.30 eV (C_T). The F-over-Pd preference is **robust** to the supplied E₀₀
digitization envelopes, the E_C convention (0–0.10 eV), and a ±0.3 eV Pd-reference band. The
C_T-over-C_P F-channel ordering is robust in sign but the two E₀₀ envelopes overlap, so the
*absolute* cross-cage gap (0.38 eV) is less certain than the within-cage F-vs-Pd ordering.

**What this does and does not establish.** These are conditional thermodynamic driving tendencies
within a declared mixed-data reference model. They establish that F is the energetically preferred
internal charge-separation destination and that Pd reduction is uphill at the nominal references.
They do **not** establish transfer rates, branching fractions, recombination lifetimes, or assembly
kinetics (all out of scope); no coupling, spectrum, or kinetic calculation was performed.

## 2. Physical references and their conditions (independently supplied)

From `data/system.json` (half-wave potentials vs Fc/Fc⁺; digitized peak-normalized free-donor
absorption/emission crossings):
- C_P: E_ox = +0.47 V, E_red(F) = −1.60 V, **acetonitrile**; E₀₀(P) ≈ 2.737 eV (453.0 nm, MeCN),
  envelope 2.681–2.855 eV. The optical sample and C_P electrochemistry concern the **N-hexyl**
  analogue; the computed P is **N-methyl**.
- C_T: E_ox = +0.34 V, E_red(F) = −1.49 V, **DMSO**; E₀₀(T) ≈ 2.880 eV (430.5 nm, DMSO),
  envelope 2.869–2.890 eV. T has the specified identity.
- E_C = 0.04 eV is a supplied common reference approximation (≈10 Å separation in MeCN), not a
  predicted result.

These are independent physical inputs, not computed cage charge-separation energies. Combining the
two solvents (MeCN for C_P, DMSO for C_T) and applying free-ligand optical data to intact cages are
explicit approximations retained throughout. The envelopes are digitization/normalization
sensitivities, **not** experimental confidence intervals or total model-error bounds.

## 3. Computed Pd effective reduction reference (distinct from F)

GFN2-xTB cage reduction (+4→+3) shows the added electron localizes on F: F_0 fragment charge drops
1.05→0.60 (C_P) / 1.02→0.55 (C_T) while Pd charge is nearly unchanged (−0.10→−0.12). Thus the
first cage reduction is F-centered, and a *Pd-associated* accepting state is a higher-lying state.
PBE0 places the Pd-mixed virtual orbital 0.92 eV (C_P, MO at −1.911 eV, 12.8 % Pd) and 1.30 eV
(C_T, MO at −1.473 eV, 18.1 % Pd) above the F-localized LUMO. Anchoring to the experimental
F-associated reduction on the same Fc/Fc⁺ scale:
E_red(Pd) = E_red(F)_exp − offset ⇒ **−2.516 V (C_P)**, **−2.794 V (C_T)**, with a ±0.3 eV band
(−2.216…−2.816 V and −2.494…−3.094 V). This is a computed, explicitly justified effective
reference for the metal-accepting state, distinct from the F-associated experimental potential.
No Pd-localized virtual orbital with >40 % Pd weight exists in the low-lying manifold; the Pd
character is mixed with F/donor π*, so the Pd destination is treated as a Pd-associated (not pure
metal-centered) state, and its reference carries the stated band.

## 4. Action sequence, software, methods and key parameters

1. **Ligand construction** (managed analysis, runtime `core`, RDKit 2025.09.5): SMILES → ETKDG
   ensembles → UFF relaxation; bent conformers via UFF N···N distance constraints (targets 12/13/14 Å).
   Formulas validated: P C₂₇H₁₇N₃S, T C₄₇H₃₉N₃O, F C₂₃H₁₄N₂O. (`code/build_ligands_rdkit.py`,
   `code/bend_ligands.py`)
2. **Cage assembly** (managed analysis, `core`, numpy): rigid-body placement of bent ligands so
   pyridyl N donors land at PdN₄ sites; cis azimuths (donor 45°/135°, F 225°/315°); Pd–Pd scan.
   (`code/assemble_cages.py`)
3. **GFN2-xTB geometry optimization** (native `xtb` 6.7.1, `--gfn 2 --opt normal --alpb acetonitrile`):
   free ligands (charge 0, uhf 0) and intact cages (charge +4, uhf 0). Cages converged
   (C_P 146 iter, C_T 302 iter; gradient norm < 1e-3 Eh/α). (`outputs/execution_jobs/job_811098…`,
   `job_ba745b…`)
4. **GFN2 redox single points** (native `xtb`, ALPB MeCN): free-ligand cation/anion (uhf 1) and
   cage +3/+5 (uhf 1) at the +4 geometry; tight SCC (`--acc 0.5`) for the near-degenerate +3 state.
5. **PBE0 DFT** (managed analysis, runtime `quantum`, PySCF 2.13.1): def2-SVP, Pd Stuttgart RSC ECP
   (28-core), ddCOSMO ε = 37.5 (MeCN), charge +4 singlet (cages) / 0,±1 (ligands). C_P used
   density fitting; C_T used direct SCF (memory-bounded). SCF converged for all.
   (`code/dft_one_cage.py`, `code/dft_cage_direct.py`, `code/dft_ligand_redox.py`)
6. **Fragment/charge/geometry analysis** (managed analysis, `core`): Mulliken fragment charges,
   per-MO LCAO fragment weights, Pd–N distances/angles, centroid separations.
   (`code/gfn2_cage_analysis.py`, `code/dft_one_cage.py`)
7. **Energy balance + sensitivity** (managed analysis, `core`): shared ΔG balance, Pd reference,
   E₀₀/E_C/reference-band sensitivity. (`code/pet_final_analysis.py`)

Temperature: electronic ground states (0 K electronic structure); no thermal/kinetic sampling.
All calculations are gas-phase-equivalent electronic energies with implicit solvent (ALPB or
ddCOSMO); explicit counterions/crystal solvent are not components, per the task.

## 5. Important intermediate results

- GFN2 cage HOMO–LUMO gaps: C_P 0.559 eV, C_T 0.420 eV (small, characteristic of the +4 cage).
- PBE0 cage gaps: C_P 2.834 eV (HOMO −5.662, LUMO −2.828 eV); C_T 2.302 eV (HOMO −5.079,
  LUMO −2.777 eV). HOMO donor / LUMO F in both.
- PBE0 cage Mulliken fragment charges: Pd ≈ +0.99 (C_P) / +0.95 (C_T) total; each ligand ≈ +0.75.
- GFN2 vertical cage EA: C_P 8.762 eV, C_T 8.684 eV; IP: C_P 10.064 eV, C_T 9.727 eV
  (absolute vertical values for the +4 cation; used only for localization/ordering, not as
  solution potentials).
- PBE0 free-ligand vertical IP/EA (eV): P 5.238/2.029; T 4.811/1.659; F 6.319/2.905.

## 6. Stoichiometric/energy arithmetic (per electron-transfer event)

ΔG_PET_model(D*→A) = e[E_ox(D) − E_red(A)] − E₀₀(D) − E_C; with potentials in V and E₀₀/E_C in eV
the numerical form is E_ox − E_red − E₀₀ − E_C (eV). Example, P*→F:
0.47 − (−1.60) − 2.737 − 0.04 = 2.07 − 2.777 = **−0.707 eV**.
P*→Pd: 0.47 − (−2.516) − 2.737 − 0.04 = 2.986 − 2.777 = **+0.209 eV**.
T*→F: 0.34 − (−1.49) − 2.880 − 0.04 = 1.83 − 2.92 = **−1.090 eV**.
T*→Pd: 0.34 − (−2.794) − 2.880 − 0.04 = 3.134 − 2.92 = **+0.214 eV**.

## 7. Sensitivity and robustness (no invented total error bar)

- **E₀₀ digitization envelopes** shift each ΔG by ≤0.12 eV (P) / ≤0.011 eV (T); both F channels
  remain exergonic across their envelopes; both Pd channels remain endergonic across E₀₀ envelopes.
- **E_C convention** (0 / 0.04 / 0.10 eV): F channels −0.667…−0.767 (P), −1.05…−1.15 (T);
  Pd channels +0.149…+0.249 (P), +0.154…+0.254 (T). Sign of every channel is unchanged.
- **Pd-reference band** (±0.3 eV): P*→Pd −0.091…+0.509 eV; T*→Pd −0.086…+0.514 eV. The Pd
  channel can become marginally exergonic only at the most favorable edge of the computed
  reference band; nominally it is uphill. The F-over-Pd preference survives even this band.
- **Unresolved model uncertainty** (not quantified as a total error): solvent mismatch
  (C_P MeCN vs C_T DMSO), free-ligand→cage optical transfer, N-hexyl→N-methyl substituent
  transfer for P, and the orbital-energy→redox-potential approximation for the Pd reference.
  These affect absolute cross-cage comparisons more than the within-cage F-vs-Pd ordering.

## 8. Limitations

- Mixed-data model: experimental cage CV (two solvents) + free-donor optical crossings + computed
  Pd reference; not a same-medium charge-separated-state free-energy calculation.
- P optical/CV refer to the N-hexyl analogue; computed P is N-methyl (substituent transfer approximation).
- Free-ligand E₀₀ applied to intact cages; cage excited-state relaxation not computed.
- Pd effective reduction reference derived from orbital-energy offset anchored to F reduction;
  carries ±0.3 eV band; no pure Pd-centered low-lying acceptor exists.
- GFN2 absolute vertical IP/EA for the +4 cage are large (charged-system vertical values) and are
  used only for charge localization/ordering, not as solution redox potentials.
- Implicit solvent only; no explicit counterions, crystal solvent, or solvent-correction calculation.
- No transfer rates, branching fractions, recombination lifetimes, couplings, new spectra, or
  assembly kinetics (out of scope).
- One failed DFT attempt (density-fit Mulliken attribute error) and one cancelled memory-heavy
  C_T density-fit job were replaced by a corrected direct-SCF run; all final results are from
  converged calculations.

## 9. Resource use

48-core / 200 GB envelope. GFN2 cage optimizations used 12 cores each (C_P ~135 s, C_T ~507 s).
PBE0 cage SCF: C_P 16 cores ~5.8 h (density fit), C_T 24 cores ~7.4 h (direct SCF, memory-bounded
after the density-fit attempt exceeded practical memory). Free-ligand PBE0 redox 12 cores ~2.6 h.
All other analyses ≤4 cores, seconds–minutes. Total managed jobs: 34 (31 success, 2 cancelled,
1 failed); no successful calculation was duplicated on resume.

## 10. Artifact index (workspace-relative)

- `outputs/pet_final.json` — final energy balance, Pd reference, sensitivity (job_1e3384…)
- `outputs/dft_cage_C_P.json`, `outputs/dft_cage_C_T.json` — PBE0 cage electronic structure
- `outputs/dft_ligand_redox.json` — PBE0 free-ligand IP/EA
- `outputs/gfn2_cage_analysis.json` — GFN2 charges/geometry/coordination
- `outputs/assembly_report.json`, `outputs/bend_report.json`, `outputs/ligand_rdkit_report.json`
- `outputs/cage_opt/C_P_gfn2.xyz`, `outputs/cage_opt/C_T_gfn2.xyz` — relaxed cage geometries
- `outputs/fragmap_C_P.json`, `outputs/fragmap_C_T.json` — atom→fragment maps
- `outputs/consolidated_evidence.json` — consolidated computed inputs
- Native job logs: `outputs/execution_jobs/job_811098a4c90440f398269b31f2ad5475/` (C_P GFN2 opt),
  `job_ba745baf1a6140eca8ff30305d07d453/` (C_T GFN2 opt), `job_3d2309ca6a0140d99bd4828070c71f9d/`
  (C_P PBE0), `job_39c46cac936d42229c04762637f8f2cc/` (C_T PBE0),
  `job_37bf0b741c3246828b6dafa146371c57/` (ligand PBE0 redox)
- Code: `code/build_ligands_rdkit.py`, `code/bend_ligands.py`, `code/assemble_cages.py`,
  `code/dft_one_cage.py`, `code/dft_cage_direct.py`, `code/dft_ligand_redox.py`,
  `code/gfn2_cage_analysis.py`, `code/pet_final_analysis.py`