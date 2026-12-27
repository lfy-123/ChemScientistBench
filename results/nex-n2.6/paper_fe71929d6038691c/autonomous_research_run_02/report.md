# Ligand-handedness arrangements of [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻

**Question.** For the intact anion [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻ (two unsubstituted BIPHEP ligands, triply chlorido-bridged Ru₂Cl₅ core, charge −1; diethylammonium salt, ~298 K): are the accessible ligand-handedness arrangements — homochiral (Sₐ,Sₐ)/(Rₐ,Rₐ) vs heterochiral meso (Sₐ,Rₐ), where R/S denote the axial handedness of each BIPHEP biphenyl — thermodynamically equivalent or preferentially populated, and why?

## Direct answer

**They are not equivalent. The homochiral arrangement is preferred by ΔG°(298 K) ≈ +3.5 kcal/mol over the meso form.** If the three species ((Rₐ,Rₐ), (Sₐ,Sₐ), (Sₐ,Rₐ)) equilibrated at 298 K, the meso form would amount to only ≈0.13 % of the dimer population (meso : one homo enantiomer = 1 : 389). The preference is enthalpic/steric in origin: the meso arrangement forces the two BIPHEP backbones into close contact, while the homochiral dimer relaxes into an interdigitated conformation. In the supplied salt crystal every dimer is homochiral because the dimer sits on a crystallographic 2-fold axis (a proper rotation that exchanges the ligands and preserves handedness), and the bulk crystal is racemic because the space group C 2/c is centrosymmetric. The diethylammonium cations anchor the anion through N–H···Cl contacts that exist in both arrangements and do not select the handedness.

## Model and methods

| Item | Setting |
|---|---|
| System | intact anion, 139 atoms (Ru₂ Cl₅ P₄ C₇₂ H₅₆), charge −1, singlet, gas phase |
| Structure source | `data/inputs/crystal_structures/structure_03.cif` (C 2/c, 183 K), symmetry-expanded, PBC-bonded (`code/parse_cif.py`) |
| Candidates | homo = crystal anion (Sₐ,Sₐ); meso = one ligand reflected through its Ru–P–P plane (Sₐ,Rₐ), framework preserved exactly (max shift 0.000 Å) (`code/build_candidates.py`) |
| Geometry + frequencies | ORCA 6.1.1, **r²SCAN-3c** (r²SCAN/def2-mTZVP + D4 + gCP), TightOpt/TightSCF, 24 cores |
| Refined single points | PBE0-D4/def2-TZVP, r²SCAN-D4/def2-TZVPP, PBE0/def2-TZVP (no dispersion) on matched geometries |
| Thermochemistry | 298.15 K; ORCA harmonic + GoodVibes 4.3.0 quasi-harmonic (`--qh --fs 100 --fh 100 -v 1.0 --zpe-vscal 1.0`) |
| Chirality assignment | CIP-style signed torsion α about each biaryl C–C axis (P-bearing ortho C outranks H); α > 0 = Sₐ |

All input decks: `code/*.inp`; raw job outputs: `outputs/execution_jobs/<job_id>/`; analysis: `outputs/analysis/`, `outputs/structures/`.

## Results

### 1. Crystal structure recovery and chirality (intermediate → reference facts)

Symmetry expansion of the CIF gives 4 intact anions + 4 diethylammonium cations per cell. The anion has the expected face-sharing bioctahedral core: Ru–Ru 3.320 Å, Ru–P 2.270–2.276 Å, Ru–Cl 2.406–2.534 Å, 3 bridging (Cl1, Cl4×2) + 2 terminal (Cl3) chlorides. **Both BIPHEP ligands are Sₐ** (biaryl torsion α = +72.78°): the crystallographic dimer is homochiral. The Ru–Ru midpoint sits at fractional (1/2, 0.118, 1/4) — exactly on a 2-fold axis ∥ b — so the site symmetry *forces* equal handedness; the centrosymmetric group then guarantees an equal number of (Rₐ,Rₐ) dimers → **racemic crystal of homochiral dimers**. Details: `outputs/structures/crystal_analysis.json`.

### 2. Energetics of the two arrangements (main result)

Both candidates were independently optimized (r²SCAN-3c). The first homo optimization ended in a saddle point with 2 tiny imaginary modes; following those flat modes (`code/displace_modes.py`) and re-optimizing gave the true homo minimum, **2.81 kcal/mol lower** (interdigitated backbones). Both final structures have **zero imaginary frequencies**.

Matched-geometry comparison (meso − homo; positive = homo favored):

| Level | ΔE (kcal/mol) |
|---|---|
| r²SCAN-3c (geometry level) | **+3.41** |
| PBE0-D4/def2-TZVP // r²SCAN-3c | **+3.88** |
| r²SCAN-D4/def2-TZVPP // r²SCAN-3c | **+3.67** |
| PBE0/def2-TZVP, no dispersion | +5.67 |
| → D4 dispersion contribution | **−1.79** |

Thermodynamics at 298.15 K (r²SCAN-3c frequencies + GoodVibes qh):

| Quantity | Value |
|---|---|
| ΔH°(298) | +3.37 kcal/mol |
| ΔG°(298) harmonic | +3.53 kcal/mol (14.8 kJ/mol) |
| ΔG°(298) quasi-harmonic | **+3.55 kcal/mol** (14.9 kJ/mol) |
| ΔZPE | +0.005 kcal/mol |
| ΔS (qh) | ≈ 0 (0.000582 vs 0.000582 Eh/K) |

Population arithmetic (RT(298) = 0.5925 kcal/mol):
P(meso)/P(one enantiomer) = exp(−3.55/0.5925) = exp(−5.99) ≈ 2.6×10⁻³ = 1/389.
With two equally stable homo enantiomers: x_meso = 0.0026/(2+0.0026) ≈ **0.13 %**.

Raw energies (Eh): homo E = −6633.459419, G_qh = −6632.507069; meso E = −6633.453985, G_qh = −6632.501417 (r²SCAN-3c). Full table: `outputs/analysis/comparison_table.csv`, `outputs/analysis/thermo_summary.json`; GoodVibes: `outputs/analysis/gv_thermo2.json`.

### 3. Why the homochiral form wins (molecular-level explanation)

- **At fixed crystal-like geometry the two forms are nearly isoenergetic** (ΔE = +0.60 kcal/mol at r²SCAN-3c): the local ligand environments are similar.
- **The meso form is sterically compressed**: even at its own minimum the shortest inter-backbone H···H is 2.265 Å (fixed-geometry heavy-atom contact 1.995 Å). Removing dispersion, the meso penalty grows to **+5.67 kcal/mol** — this is the steric/Pauli term.
- **Dispersion partially rescues the meso form** (−1.79 kcal/mol) because its contacts are shorter, but only partly offsets the penalty.
- **The homo form has a relaxation channel the meso form lacks**: its two same-handed backbones can interdigitate (torsions relax 72.8° → 62.8°, H···H 2.374 Å), gaining 2.81 kcal/mol relative to its crystal-like conformer.
- Entropies are essentially identical, so the free-energy difference is enthalpic/steric.

### 4. Conformer sampling and salt environment

- CREST (GFN2, Ru–P constrained) on the homo minimum: **1 unique conformer within 6 kcal/mol** — no lower homo conformer exists at the xTB level (`outputs/execution_jobs/job_31615b45005242a49032e06ef189292a/stdout.log`).
- CREST on the meso form **failed** (GFN2 changes the topology at the P atoms during pre-optimization; trial-MTD did not converge; GFN-FF found only 1 conformer). Fallback: 6 randomly perturbed meso starts (σ = 0.15 Å) re-optimized with constrained xTB GFN2 — **all returned to the same meso conformer**. Failure logs preserved (job_efff4dacf…, job_333e548a…, job_ad0a0ab2…, job_2c6d2e21…).
- Salt: each diethylammonium donates N–H···Cl bonds to the **terminal** Cl3 (H···Cl 2.418 Å) and a **bridging** Cl4 (2.797 Å) — chloride sites present in both arrangements; the salt does not discriminate handedness (`outputs/analysis/salt_contacts.json`).

## Relation to the supplied crystal structure — three levels disentangled

1. **Intramolecular relative handedness**: every dimer in the crystal is homochiral (Sₐ,Sₐ) — symmetry-enforced by the 2-fold site axis, and consistent with the computed ≈3.5 kcal/mol thermodynamic preference.
2. **Enantiomeric composition of the sample**: the space group C 2/c is centrosymmetric → the bulk crystal contains (Sₐ,Sₐ) and (Rₐ,Rₐ) dimers in equal amounts, i.e. it is **racemic**. The computation cannot determine the composition of an actual bulk sample; this follows from the reported structure.
3. **Salt environment**: the diethylammonium H-bonds anchor chloride sites common to both arrangements; no handedness-selective packing motif is present, and quantitative packing energetics were not computed (out of scope).

## Limitations and uncertainties

- Gas-phase isolated-anion model; counterions/packing excluded from the energetics (per task scope), assessed only qualitatively via H-bond analysis.
- Meso conformer sampling is bounded, not exhaustive: CREST failed for meso (GFN2 topology change at P — logs preserved); 6 random constrained-xTB restarts + the crystal-derived start found one conformer. A lower meso conformer cannot be strictly excluded, but the ≈3.5 kcal/mol gap would require an unusually large undiscovered relaxation.
- DFT spread of ΔE across levels: 3.41–3.88 kcal/mol; single-reference treatment of low-spin d⁶ Ru(II) (all SCF converged cleanly; no multireference check).
- Quasi-harmonic thermochemistry (100 cm⁻¹ cutoffs); the entropy difference is negligible, so this correction is small.
- Interconversion barriers/rates not computed (out of scope); crystal measured at 183 K vs 298 K comparison; absolute solution populations out of scope (no solvent model).

## Artifact index

Key artifacts (all workspace-relative): analysis scripts and input decks in `code/` (`parse_cif.py`, `build_candidates.py`, `displace_modes.py`, `verify_reopt.py`, `perturb_struct.py`, `salt_contacts.py`, `analyze_results.py`, `orca_*.inp`, `crest_constraints.inp`, `xtb_bondconstraints.inp`); structures and structural analyses in `outputs/structures/` (`crystal_analysis.json`, `anion_from_crystal.xyz`, `candidates.json`, `cand_homo_reopt.xyz`, `cand_hetero_opt.xyz`, `reopt_check.json`, …); thermochemistry in `outputs/analysis/` (`thermo_summary.json`, `comparison_table.csv`, `gv_thermo2.json`, `salt_contacts.json`); raw logs in `outputs/execution_jobs/<job_id>/stdout.log` (list in `report/results.json` → `reproducibility.artifact_index`).
