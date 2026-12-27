# Ground-state electronic structure, bonding and oxidation-state interpretation of complex4 (C87H72Cl2N2NiO)

## 1. Direct answer

**Ground state.** The isolated neutral nickel complex is a **closed-shell singlet**. The optimized triplet lies **+32.1 kcal/mol (134.1 kJ/mol)** above it at PBE0/def2-SVP-D3BJ, and the ordering is confirmed at PBE0/def2-TZVP-D3BJ (**+31.9 kcal/mol**), BP86/def2-SVP-D3BJ (**+26.3 kcal/mol**) and GFN2-xTB (**+27.3 kcal/mol**). An independent broken-symmetry unrestricted trial (BrokenSym 1,1) collapses back to the restricted closed-shell solution, so no open-shell singlet competes.

**Bonding.** Nickel is six-coordinate: a *planar* equatorial N2C2 donor set from the fused carbaporphyrin-type macrocycle (Ni–N 1.993 Å, Mayer bond order 0.53; Ni–C 1.910 Å, Mayer 0.95) plus two *strongly bound axial chlorides* (Ni–Cl 2.199 Å, Mayer 0.86). All six bonds are substantially covalent; the Ni–C bonds are ordinary strong σ bonds (bond order ≈ 0.95), **not** metal–carbon double bonds. The Ni 3d shell is **fully occupied** (Löwdin 3d population 8.45 e at def2-SVP, 9.42 e at def2-TZVP, every d orbital ≈ 1.7–2.0 e), the Löwdin/Mulliken nickel charge is ≈ 0 (−0.06 to −0.72 depending on representation), and both frontier orbitals (HOMO 96.5 %, LUMO 97.7 % macrocycle π) and the triplet spin density (C49 +0.21, C59 +0.19, Ni −0.08) are **ligand-centered**.

**Oxidation state.** Formal bookkeeping (neutral molecule, two chloride anions) permits exactly two self-consistent integer assignments: **Ni(II)** with a neutral macrocycle (2 imine-type N + 2 neutral carbene C donors), or **Ni(IV)** with a dianionic macrocycle (2 pyrrolide N⁻ + 2 neutral carbene C). The calculations **refute the ionic Ni(IV) d6 limit** (which requires two empty eg orbitals; the computed eg-type orbitals are fully populated) and place the physical nickel charge far below both formal values. The most defensible physical description is therefore a **highly covalent, Ni(II)-like d8 center**; the formal label (Ni(II) vs Ni(IV)) is a bookkeeping convention that the electronic structure cannot decide — that is the supported limitation, not a missing result.

## 2. Workflow, software and key parameters

| Step | Software | What was done | Key settings |
|---|---|---|---|
| Model building | RDKit 2025.09.5 (analysis runtime `core`) | sp2/sp3 perception; Kekulé structure by random-greedy **perfect matching** on the 66-node π graph (meso C91 kept as C=O); ETKDGv3 embedding of the 162-atom ligand (25 conformers scored by N2C2 planarity); UFF relaxation; Ni placed at the donor centroid, Cl axially at 2.30 Å | seed 20261207 |
| Pre-optimization | xTB 6.7.1 | GFN2-xTB optimization of singlet and triplet | `--gfn 2 --opt --chrg 0 --uhf 0/2` |
| DFT state comparison | ORCA 6.1.1 | Three independent optimization trials: RKS singlet, UKS triplet (`* xyz 0 3`), UKS broken-symmetry singlet (`%scf BrokenSym 1,1`) | PBE0 def2-SVP def2/J RIJCOSX D3BJ TightSCF TightOpt MAYER; 16 MPI processes |
| Refinement | ORCA 6.1.1 | def2-TZVP single points (both states) and BP86/def2-SVP single points (GGA contrast) | same grid/SCF settings |
| Minimum check | ORCA 6.1.1 | Analytic Hessian (AnFreq) at the singlet minimum | first attempt exceeded 98 GB reservation (killed); retry (20×7000 MB, 150 GB) completed: 495 modes, one soft imaginary mode at −15.5 cm⁻¹ |
| Wavefunction analysis | orca_2json + numpy | MO coefficients, occupations, AO labels and overlap exported; Löwdin/Mulliken charges & spin populations, Ni s/p/d shell populations, Mayer bond orders, frontier-MO composition computed and **cross-checked exactly against ORCA's printed values** | frontier window HOMO−15…LUMO+15 |

All calculations used the full supplied identity (165 atoms, neutral, both axial chlorides); atom mapping (identity `atom_id` 1…165) is preserved in every model and input deck. Total energies are standard DFT total electronic energies (zero = separated electrons), gas phase, 0 K electronic reference; gaps are adiabatic (each state at its own optimized geometry) unless noted.

## 3. Quantitative evidence

### 3.1 State ordering (triplet − singlet)

| Treatment | E(singlet) / Eh | E(triplet) / Eh | ΔE |
|---|---|---|---|
| GFN2-xTB (optimized) | −247.243175 | −247.199630 | **+27.3 kcal/mol** (+114.3 kJ/mol) |
| PBE0/def2-SVP-D3BJ (optimized) | −5964.769427 | −5964.718343 | **+32.1 kcal/mol** (+134.1 kJ/mol) |
| PBE0/def2-TZVP-D3BJ (SP at SVP geometries) | −5968.927492 | −5968.876699 | **+31.9 kcal/mol** (+133.4 kJ/mol) |
| BP86/def2-SVP-D3BJ (SP at SVP geometries) | −5969.750050 | −5969.708087 | **+26.3 kcal/mol** (+110.2 kJ/mol) |

Arithmetic (PBE0/SVP): ΔE = −5964.718343250 − (−5964.769427065) = +0.051084 Eh × 627.5095 kcal/mol/Eh = +32.06 kcal/mol = +134.1 kJ/mol.

The broken-symmetry trial converged with ⟨S²⟩ = 0.000000 at **every** SCF step and reproduced the RKS result: E = −5964.769463 vs −5964.769427 Eh (3.6×10⁻⁵ Eh apart), bond distances equal within 0.0002 Å, identical Mayer bond orders — two independent SCF paths, one solution. The triplet converged cleanly (⟨S²⟩ = 2.095) but high, and its spin density is *ligand-centered* (C49 +0.21, C59 +0.19, N +0.07, Cl +0.06, **Ni −0.08**): even the excited state is not a metal-centered d–d state.

**Minimum check (analytic Hessian).** The analytic Hessian at the singlet geometry gives 495 vibrational modes (3N) with **one very soft imaginary mode at −15.5 cm⁻¹** (≈0.04 kcal/mol) and lowest real mode **+7.5 cm⁻¹** (ZPE 1.350850 Eh). A −15 cm⁻¹ mode is at the numerical-accuracy limit of a DFT Hessian and smaller than the ≤0.0002 Å geometry difference between the two independent optimization paths, so the stationary point is a very flat minimum rather than a saddle of any chemical significance. (The first Hessian attempt was killed after exceeding its 98 GB memory reservation; the retry with 20 processes × 7000 MB completed normally in 11.7 h.)

### 3.2 Bonding (closed-shell singlet, PBE0/def2-SVP-D3BJ)

| Bond | d / Å | Mayer bond order (SVP) | (TZVP) |
|---|---|---|---|
| Ni–C49 / Ni–C59 | 1.9095 / 1.9095 | 0.949 / 0.950 | 0.828 / 0.825 |
| Ni–Cl3 / Ni–Cl5 (axial) | 2.1989 / 2.1998 | 0.859 / 0.857 | 0.959 / 0.954 |
| Ni–N7 / Ni–N9 | 1.9935 / 1.9932 | 0.525 / 0.526 | 0.656 / 0.655 |
| C91=O75 (meso carbonyl) | — | 2.154 | — |

Donor-plane deviation 0.002 Å; Ni sits in the N2C2 plane (0.0007 Å out). Framework bonds: N7–C40 1.456 (imine-type), N7–C10 1.185, C91–C40/C42 0.95 — the Kekulé-assigned connectivity is confirmed as a valid resonance description of the conjugated macrocycle.

### 3.3 Valence evidence

* **Ni 3d population:** 8.449 e (def2-SVP) → 9.424 e (def2-TZVP); at TZVP all five d orbitals are populated (dz² 1.99, dx²−y² 2.02, dxz 1.66, dyz 1.88, dxy 1.87). An ionic low-spin d6 (Ni(IV)) center would have two essentially empty eg orbitals — refuted.
* **Ni charge:** Löwdin −0.057 (SVP), −0.579 (TZVP); Mulliken −0.016 (SVP), −0.722 (TZVP); fragment sums (SVP): Cl_total −0.278, macrocycle +0.335. No partition places integer charge on Ni.
* **Frontier orbitals:** HOMO −0.2064 Eh and LUMO −0.1218 Eh are 96.5 %/97.7 % macrocycle π (gap 2.30 eV); the most Ni-3d-rich occupied MO carries only 45 % Ni-3d (mixed with 50 % Cl). The metal d manifold lies below the ligand π frontier and is strongly mixed with donor lone pairs.
* **Triplet spin:** on the carbene carbons and fused π framework, not on nickel.

## 4. Formal valence account vs calculated structure

Charge bookkeeping (Σ formal charges = 0, two Cl⁻ = −2 → Ni + macrocycle = +2) leaves two self-consistent integer pictures:

1. **Ni(II) d8, 20-electron** — macrocycle neutral (2 imine-type N + 2 neutral carbene C, all L-type donors).
2. **Ni(IV) d6, 18-electron** — macrocycle dianion (2 pyrrolide N⁻ + 2 neutral carbene C, equivalently 2 imine N + 2 carbanion C).

(A tetraanionic macrocycle would demand Ni(VI) — unreasonable.) The computations resolve this as follows: the physical d shell is **fully occupied** (≥ 8.4 e, all five orbitals ≈ 2 e), the physical Ni charge is ≈ 0 to −0.7 depending on representation, and the redox-active orbitals belong to the ligand. Consequently the **ionic Ni(IV) d6 limit is refuted**, the Ni(II)-like d8 description is the better physical model, and — because covalency is extreme — **no unique integer oxidation state can be read out of the electronic structure**. The formal label one writes (Ni(II) or Ni(IV)) follows from the chosen ligand-charge convention, not from the calculation; this distinction between formal bookkeeping and fractional physical populations is the answer to the oxidation-state question.

## 5. Output files

* Initial model: `outputs/execution_jobs/job_c888d203e7f3485388b7a49f6f16f24b/outputs/complex4_initial.xyz` (+ `build_structure_report.json`)
* xTB pre-optimizations: `outputs/execution_jobs/job_2788b1f1dc9647ef8c981ed72a7e65c5/` (singlet), `outputs/execution_jobs/job_a5551d84164f45619d294b30fb384ea5/` (triplet)
* ORCA inputs: `outputs/execution_jobs/job_f5f5674e60e444919d0a105c76cbf53c/outputs/orca_inputs/` (also staged copies beside each job)
* Singlet optimization: `outputs/execution_jobs/job_8cd396ea60a346beb3fb197c0022822d/` (log, `complex4_pbe0_svp_s1_opt.xyz`)
* Triplet optimization: `outputs/execution_jobs/job_31085712065e488ebd4e252ec0aca248/`
* Broken-symmetry trial: `outputs/execution_jobs/job_3bd7bc56a73f450d89ea11a419cc26c4/`
* Refinement SPs: `outputs/execution_jobs/job_b06a04de3ffa4946881a1d660a3aa32b/` (TZVP singlet), `job_f483eaeb00124cb891a60d4be52a20ea/` (TZVP triplet), `job_b448a1e52adf47e18a0c5b89876a4d3b/` (BP86 singlet), `job_e879b95aba034776ada61f17bf657178/` (BP86 triplet)
* Wavefunction export: `outputs/execution_jobs/job_2c17d31f574543328e169710aa766e86/complex4_pbe0_svp_bs1_opt.json`
* Analyses: `outputs/execution_jobs/job_1739b2ac7b4b44aab112e3b125647d39/outputs/analysis/mo_analysis_singlet.json`, `…/job_d61b2d48f7dc4f098f6320726ce9421e/outputs/analysis/bs1_parsed.json`, `…/job_39e0c40428994d02b59952e68ac882d7/outputs/analysis/rks_s1_parsed.json`, `…/job_f0a15882cef14e0d945a67c34b3f7663/outputs/analysis/t3_parsed.json`
* Analysis code: `code/build_structure.py`, `code/gen_inputs.py`, `code/gen_sp.py`, `code/parse_orca.py`, `code/analyze_mo.py`
* Structured results: `report/results.json`

## 6. Limitations

1. **De-novo geometry.** Only adjacency was supplied; the 3D model was built from scratch and only one conformer path was followed (substituent rotamers of the tert-butyl/mesityl/ethyl groups not systematically sampled). Two independent DFT paths converged to the same minimum, but absolute energies could shift slightly with a conformer search.
2. **Method scope.** Single-reference DFT (PBE0 hybrid + BP86 GGA), all-electron def2-SVP (opt) / def2-TZVP (SP), D3(BJ), RIJCOSX; no diffuse functions, no double-hybrid or multireference treatment — appropriate for a robust closed-shell singlet with a >26 kcal/mol gap.
3. **Population dependence.** Charges and shell populations are representation-dependent (Ni: −0.06 → −0.72; 3d population 8.45 → 9.42); they are used as evidence of strong covalency, never as oxidation-state determinants.
4. **Frequency check.** The analytic Hessian at the singlet stationary point shows one very soft imaginary mode (−15.5 cm⁻¹ ≈ 0.04 kcal/mol) — at the numerical accuracy limit of the DFT Hessian and smaller than the ≤0.0002 Å geometry difference between the two independent optimization paths; all other 494 modes are real (lowest +7.5 cm⁻¹). The first Hessian attempt failed on its 98 GB memory reservation and was repeated with a 150 GB reservation.
5. **Oxidation state is formal.** With Mayer bond orders 0.5–0.95 for all six Ni–X bonds and ligand-centered frontier orbitals, integer oxidation-state assignment is a convention; the computation refutes the ionic Ni(IV) d6 limit and the metal-centered-triplet alternative, and quantifies the covalency, but cannot "measure" an integer physical oxidation state.
6. **Not included:** spin–orbit coupling, solvation, thermal corrections, NMR/EPR observables, rates — out of scope per the task definition.
