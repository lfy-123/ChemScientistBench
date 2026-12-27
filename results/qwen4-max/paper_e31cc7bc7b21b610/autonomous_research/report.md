# Short Ir–Ir contact in the neutral singlet Ir₂(Hap)₄ dimer model

**Paper ID:** paper_e31cc7bc7b21b610
**System:** complete neutral singlet Ir₂(Hap)₄ model, C₂₄H₂₀Ir₂N₄O₄, 54 atoms, gas phase (identity atom order from `data/Hap_core_identity.json`).
**Reference observation (not calculated):** experimental Egan dimer, unsupported Ir–Ir = 2.5584(4) Å, diamagnetic (`data/problem_context.json`).

All scientific calculations and code-based analyses were run as managed MCP jobs (native ORCA/xTB/critic2 jobs, predefined Actions, and `submit_analysis_program` Python jobs). No interpreter was launched through the shell for science; `data/` was never modified; no Internet or hidden benchmark references were used. Electronic quantities only are reported (no thermochemistry).

---

## 1. Direct answer

The short Ir–Ir contact is accounted for by a **genuine, net attractive metal–metal bond** inside a **face-to-face stack of two square-planar IrN₂O₂ units twisted by ≈56–57°**. The supported stable structure is the **broken-symmetry (BS) UKS PBEh-3c minimum** (stable wavefunction, ⟨S²⟩ = 0.8835), with **Ir–Ir = 2.5499 Å** (restricted RKS minimum 2.5431 Å), reproducing the experimental unsupported 2.5584(4) Å to within ≈0.01 Å. This is a **supported local minimum, not a claimed global minimum**.

The bond is **multi-orbital and hybridized**, not carried by one orbital or a formal oxidation label:

- Net Mayer Ir–Ir ≈ **0.69 (RKS)** / **0.76 (BS, ORCA printed)** = **+0.96 occupied bonding − 0.27 occupied antibonding** contributions spread over several MOs.
- **Ir(d)–Ir(d)** is the largest shell channel (**0.281**), but **s–d (0.089/0.087), d–p (0.039/0.038), s–s (0.074)** mixing also contribute.
- **Empty (unoccupied) antibonding virtual channels** (MO131 bₖ = −0.161 RKS / −0.097 per spin BS; MO151) keep the net order **below a formal single bond**.
- **QTAIM** independently shows an **Ir–Ir bond critical point**: ρ = 0.0887 (RKS) / 0.0874 (BS) e/bohr³, **positive Laplacian** +0.0953 / +0.0892 e/bohr⁵, low ellipticity 0.075 / 0.055 — a **depleted shared-shell (closed-shell-like) metal–metal bond**, not a pure covalent shared shell.

The **metal–ligand environment frames and constrains** the contact: each Ir is square-planar IrN₂O₂ with short **Ir–N (1.943/1.953 Å, BCP ρ 0.150)** and **Ir–O (2.007/1.999 Å, BCP ρ 0.114)** bonds whose BCP densities exceed the Ir–Ir BCP (0.087); donor planes are essentially perpendicular to the Ir–Ir axis (tilt < 0.02°) with **zero perpendicular Ir slippage**. Strong equatorial donation thus sets the stage for a weaker axial metal–metal bond.

The **relative arrangement is decisive**: the **eclipsed stack is a second-order saddle** (30.3i, 17.1i cm⁻¹; Ir–Ir 2.664 Å) that rolls to the twisted minimum; both staggered and eclipsed DFT seeds converge to the same ≈57–60° twisted basin (Kabsch RMSD 0.114 Å). A distinct **small-twist (≈8°) DFT stationary structure** exists but is **+60.9 kcal/mol** higher, strongly distorted (Ir1–N4 = 3.569 Å, donor-plane tilt 27.6°) with ⟨S²⟩ = 1.989 at its BS single point — it is **not a stable conformer**, and its DFT stationary character was **not Hessian-verified**.

The **diamagnetism** is explained by **ligand-centered antiferromagnetic coupling of non-innocent iminoxolene units** (Mulliken Ir spin ≈ 3×10⁻⁵ in the stable BS singlet, spin density on N/O/C) rather than a localized Ir(II)–Ir(II) d⁷–d⁷ label. The RKS singlet is internally unstable; the stable BS Ms=0 solution approximates the antiferromagnetically coupled diamagnetic singlet.

**No single distance, orbital, formal oxidation label, or scalar bond index alone suffices.** The account combines occupied **and** unoccupied contributions, both metals **and** ligands, and real-space density evidence.

---

## 2. Action sequence, software, methods and parameters

| Stage | Action / software | Method & key parameters | Job(s) |
|---|---|---|---|
| Seeds | `submit_analysis_program` (`build_seeds.py`) | planar ligand templates, orthonormalized donor frames; 6 identity-ordered seeds (stag/ecl, d = 2.60/2.90 Å, 20° tilt) | job_63ce2c5f… (v3) |
| xTB pre-opt | `optimize_geometry` / xtb 6.7.1 | GFN2-xTB, charge 0, singlet | batch_d056e56b… (6 children) |
| xTB Hessians | `calculate_hessian` / xtb | GFN2-xTB analytic Hessian (hartree/bohr²) | job_9f2f75dc… (stag290), job_1220237875… (ecl290), job_45c0cb6d… (stag260t20) |
| Normal modes | `derive_vibrational_modes` / internal_vibrations | nonlinear, 162 modes; imaginary-mode counting | job_d4f4dc5b… (stag), job_eec75eea… (ecl), job_f784da69… (stag260t20) |
| DFT opt | native `orca input.inp` / ORCA 6.1.1 | `! PBEh-3c TightOpt SlowConv`; `%pal nprocs 8`, `%maxcore 3000`, `%scf MaxIter 500`, `%geom MaxIter 400` | job_3f87d167… (stag), job_cceeb332… (ecl), job_ff481113… (tw21) |
| PBE0 cross-check | `submit_analysis_program` (`pyscf_screen.py`) / PySCF 2.13.1 | RKS PBE0/def2-SVP + def2-ECP, density fitting (612 AO) | job_ae4aa8b9… |
| Stability + BS SP | native ORCA | `! PBEh-3c TightSCF SlowConv`, `%scf STABPerform true`; BS `FlipSpin 1 FinalMs 0.0` | job_2dc93307… (stag), job_f66dc4fd… (ecl), job_adabce62… (tw21) |
| BS opt | native ORCA | `! PBEh-3c UKS TightOpt SlowConv`, `FlipSpin 1 FinalMs 0.0 STABPerform true` | job_1f19230c… |
| BS SP + AIM | native ORCA | `! PBEh-3c UKS TightSCF SlowConv AIM`, `FlipSpin 1 FinalMs 0.0` → WFN/WFX | job_5b8f7293… (v2) |
| Orbital export | native `orca_2json input.gbw -json` | `input.json.conf`: MOCoefficients, Basisset, 1elIntegrals[S] | job_e61494af… (RKS opt), job_633562b6… (BS opt), + SP exports |
| Per-MO bonding | `submit_analysis_program` (`mo_per_irir.py`, `bonding_summary.py`) | exact spin-resolved bₖ = (S cₖ)_B·PS_BA·cₖ,A; Σ occₖ bₖ = B; shell-pair & Mulliken weights | job_7fbeb318…, job_7ba5cbad…, job_2f8e6196…, job_88b0ca92…, job_aec7ca4e… |
| Density (RKS) | `calculate_correlated_electron_density` + `export_electron_density_grid` / ORCA | RKS SCF density → WFX (EDF augmentation, 378 e⁻) | job_070117bf…, job_c14988a6… |
| QTAIM | `analyze_electron_density_topology` / critic2 1.2.1081 | system_type molecule, wfx, **native** interpolation, seed default, report long, grad tol 1e-7, max CP 600 | job_f662eb7f… (RKS), job_6c5007a2… (BS) |
| BCP extraction | `submit_analysis_program` (`qtaim_irir.py`) | Ir–Ir & Ir–donor BCP ρ, ∇²ρ, eigenvalues, ellipticity | job_24de8c73… (RKS), job_b1680acb… (BS) |
| Geometry descriptors | `submit_analysis_program` (`compare_orca_opts.py`, `bs_geom_comparison.py`) | twist (projected donors), plane tilt, slippage, Kabsch RMSD | job_4b4fdec9…, job_379436bb… |

**PBEh-3c composite:** def2-mSVP basis, 42% HF exchange, D4 dispersion, geometric counterpoise (gCP), def2-ECP on Ir (60 core electrons replaced → **584 AO, 258 valence electrons**). Scalar-relativistic ECP only; **no explicit spin–orbit coupling**. Resource envelope 48 cores / 204800 MiB / 0 GPU; per-job reservations summed within budget.

---

## 3. Intermediate results and evidence

### 3.1 Orientational test (xTB → DFT)

| Structure | Ir–Ir (Å) | twist_O (°) | Stationary character | Energy |
|---|---|---|---|---|
| xTB stag290 (twisted) | 2.5917 | 45.8 | **minimum** (no significant imag.; lowest real 7.11 cm⁻¹) | −97.351740 Eh |
| xTB ecl290 (eclipsed) | 2.6637 | ≈0.0 | **2nd-order saddle** (30.32i, 17.07i cm⁻¹) | −97.349611 Eh |
| xTB stag260t20 (21° seed → relaxed) | 2.5887 | ≈45.8 | **minimum** (imag. only 0.019/0.010 cm⁻¹ noise) | −97.351734 Eh |
| RKS stag opt | 2.5431 | 57.34 | converged; RKS **unstable** | −1652.154643 Eh |
| RKS ecl-seed opt | 2.5403 | 60.42 | converged; same basin (RMSD 0.114 Å) | −1652.154584 Eh |
| RKS tw21 opt (distorted) | 2.5683 | 8.07 (N 16.78) | converged; **DFT Hessian not run**; Ir1–N4 3.569 Å, tilt 27.6° | −1652.057560 Eh (+60.9 kcal/mol) |
| **BS UKS opt (supported)** | **2.5499** | **56.32** | converged, **stable**, ⟨S²⟩ 0.8835 | **−1652.156790 Eh** |

- Both staggered and eclipsed DFT seeds converge to the **same twisted basin** (Kabsch RMSD 0.114 Å); RKS↔BS RMSD 0.0756 Å.
- PBE0/def2-SVP cross-check at xTB geometries: stag290 E = −1652.64526, gap 2.264 eV; ecl290 E = −1652.62914, gap 1.816 eV → twisted lower, larger gap.
- The 21° xTB seed **relaxes to the twisted minimum** (Hessian confirms); the distinct ≈8° DFT structure is a **distorted, high-energy stationary point**, not a clean stable orientational isomer. Its BS single point has ⟨S²⟩ = 1.989 (poor single-determinant description).

### 3.2 Electronic character / diamagnetism

- RKS stability at the twisted geometry: lowest stability eigenvalue **−0.0120** → RKS unstable; auto-reconverged BS UKS lowers E by ≈0.012 Eh.
- BS optimum: **stable**, ⟨S²⟩ = 0.8835, **Mulliken Ir spin ≈ 3×10⁻⁵** (Ir1 0.000032, Ir2 0.000030); spin density on ligand N (−0.26), O (−0.07), C atoms → **ligand-centered antiferromagnetic coupling**, consistent with the observed **diamagnetism**.
- ORCA-printed charges at BS: **Mulliken Ir +0.759/+0.793**, **Löwdin Ir −0.070/−0.073**. (The `mo_analysis.py` script charges, e.g. −13.18, are **invalid** — Z = 77 used with ECP-valence density — and are **not** reported.)

### 3.3 Net metal–metal bonding (occupied + unoccupied, metals + ligands)

**Per-MO Mayer decomposition (exact; Σ occₖ bₖ = B to ~10⁻¹³; Tr(PS) = 258; orthonormality 5.8×10⁻¹⁴):**

- RKS optimum: B = **0.69477**; occupied **+0.9631 / −0.2684**.
  - Top bonding MOs: 112 (+0.318, Ir weight 1.075), 108 (+0.255), 113 (+0.085), 118 (+0.058).
  - Top antibonding occupied: 127 (−0.120), 125/123/126 (≈−0.03 each).
  - MOs 119/120 Ir-localized nonbonding (1.19 each); HOMO 128 ligand-dominated.
  - **Empty antibonding virtuals:** MO131 bₖ = −0.161, MO151 −0.135, MO143 −0.062; bonding virtual MO145 +0.076.
- BS optimum: spin-sum B = **0.37826** (B^α 0.18913 + B^β 0.18913); occupied **+0.4745 / −0.0962**; ORCA **printed** total-density Mayer **0.7565** (different convention — both recorded).
  - Empty antibonding virtuals MO131 bₖ = −0.0967/spin, MO151 −0.0718/spin.
- **Shell-pair (RKS):** d–d **0.2813**, s–d 0.0894/0.0868, d–p 0.0385/0.0383, s–s 0.0739, s–p ≈0.03 → multi-orbital hybridized bond.
- **Wiberg–Löwdin Ir–Ir (RKS): 0.8769**; RKS HOMO–LUMO gap 3.058 eV.

### 3.4 QTAIM (real-space)

| BCP | ρ (e/bohr³) | ∇²ρ (e/bohr⁵) | ellipticity | Ir–BCP (Å) |
|---|---|---|---|---|
| Ir–Ir (RKS) | 0.08865 | +0.09529 | 0.0749 | 1.2705 / 1.2725 |
| Ir–Ir (BS) | 0.08737 | +0.08916 | 0.0555 | 1.2750 / 1.2749 |
| Ir–N (BS, Ir1) | 0.14962 | +0.5672 | — | — |
| Ir–O (BS, Ir1) | 0.11440 | +0.5793 | — | — |

- Ir–Ir BCP sits at the midpoint (≤8×10⁻⁶ Å off axis); **8 Ir–donor BCPs** present.
- **Positive Laplacian** with two negative perpendicular curvatures → **depleted shared-shell metal–metal bond** (typical of M–M bonds), not a pure covalent shared shell.
- **Non-nuclear attractors** break the Poincaré–Hopf sum (topological_sum 20 RKS / 46 BS vs expected 1; 512 / 494 CPs total) — the CP count is **not a closed topology**.

---

## 4. Relation to the experimental Egan observation & model limitations

- The gas-phase Hap model reproduces the **unsupported Ir–Ir 2.5584(4) Å** to within ≈0.01 Å (BS 2.5499 Å, RKS 2.5431 Å) and rationalizes the **diamagnetism** via ligand-centered AF coupling.
- **Hap omits Egan's straps and substituents**; molecular truncation, electron correlation, and scalar-relativistic-only treatment (def2-ECP, **no explicit SOC**) limit transfer to the full crystal dimer.
- The supported structure is a **local minimum** (no global-minimum claim); only a **finite orientational test** was performed (not a complete orientational surface).
- **No DFT Hessian** at the BS minimum or the small-twist DFT stationary structure — stationary character is inferred from convergence + stability + xTB Hessians, not fully DFT-verified.
- The BS determinant is **not a spin eigenfunction** (⟨S²⟩ = 0.88); no spin projection; **other spin states out of scope**.
- Bond indices are **convention-dependent** (printed UKS 0.7565 vs spin-sum 0.378); **no unique experimental bond order** is determinable.
- **Electronic quantities only**; no thermochemistry (ZPE/thermal/298.15 K) computed.

### Failed attempts retained honestly (all corrected; successful versions used)

- Seed builder v1 (KeyError 'O'), v2 (0.0173 Å N placement) → v3 clean.
- ORCA opt decks v1 (`Opt Tight` unrecognized), v2 (SlowConv in SCF block) → v3 `TightOpt` + simple-input `SlowConv`.
- Per-MO decomposition v1/v2 (wrong quadratic / total-PS formula for UKS) → v3 exact spin-resolved linear form.
- critic2 topology v1–v5 (system_type/seed_strategy/report_detail/interpolation enum errors; smoothrho-on-wfx failure) → native interpolation, max CP 600.
- BS SP+AIM v1 (MOREAD GBW staged as `input.gbw` → GUESS "No orbitals were found") → v2 FlipSpin (job_b5bbd12a… failure log retained).
- Action-layer density at the BS geometry computes the **restricted (unstable)** solution (E = −1652.153326) and was **not** used for the BS QTAIM claim; the BS density came from the native UKS ! AIM export.

---

## 5. Deliverables & provenance

- Machine-readable results: `report/results.json` (objects, methods, hypotheses, decisions, calculation_records, quantities, claims, artifacts with real sha256, conclusion, resources, limitations, failure_report).
- Every reported quantity traces to a **successful managed job**; artifact paths are workspace-relative under `outputs/…`, `data/…`, `code/…` with verified SHA-256.
- Resources: 66 computation jobs (55 success, 8 failed, 4 invalid_request) + 2 batches; allocated ≈177.85 core-hours (Σ duration × cores / 3600); envelope 48 cores / 204800 MiB / 0 GPU respected.
- Output contract validated with `validate_output_contract` before finishing.
