# complex4 — ground-state spin, coordination, and nickel valence

**Object.** Neutral nickel complex "complex4", C₈₇H₇₂Cl₂N₂NiO (165 atoms), specified only by identity/adjacency in `data/complex4_identity.json` (Ni = atom 1; Cl = 3, 5; N donors = 7, 9; C donors = 49, 59; carbonyl O = 75). All computations were run through the managed researchchem toolbox layers (analysis programs, native jobs, predefined actions); atom indices in every artifact follow the identity-file order.

---

## 1. Direct answer

**Ground state.** complex4 has a **closed-shell singlet ground state** (S = 0, ⟨S²⟩ = 0.000000). The competing spin states are far above it, and three independent levels agree:

| State | GFN2-xTB (opt) | B3LYP-D3BJ/def2-SVP (opt) | B3LYP-D3BJ/def2-TZVP (SP on DFT geom) | TPSSh-D3BJ/def2-TZVP (SP) |
|---|---|---|---|---|
| S₀ (singlet) | 0 (ref) | 0 (ref) | 0 (ref) | 0 (ref) |
| S₁ (triplet) | **+1.19 eV** | +1.37 eV | **+1.37 eV** (on GFN2 geom: +1.42) | +1.27 eV |
| S₂ (quintet) | +2.37 eV | +2.35 eV | +2.37 eV (on GFN2 geom: +3.12) | +2.46 eV |

Absolute references (hartree): GFN2 −247.2432617 (S₀), −247.1996799 (S₁), −247.1561384 (S₂); B3LYP/SVP −5967.4404124 (S₀), −5967.3901196 (S₁), −5967.3542034 (S₂); B3LYP/TZVP −5971.7106329 (S₀), −5971.6603230 (S₁), −5971.6234849 (S₂); TPSSh/TZVP −5974.3559955 (S₀), −5974.3094287 (S₁), −5974.2657280 (S₂). The gap margins exceed typical DFT spin-gap error bars (~0.2–0.4 eV) by a factor of 3–10, so the singlet assignment is robust. ⟨S²⟩ = 2.0617 (triplet) and 6.0657 (quintet) — clean spin states.

**Open-shell singlet: tested and withdrawn.** A broken-symmetry (BS) singlet search (ORCA `BrokenSym 1,1`, i.e. triplet input with one α→β flip) **collapsed to the closed-shell RKS solution**: ⟨S²⟩ = 0.000000 in all 48 optimization steps and in a single point on the RKS geometry, with energies within 0.001 mEh of RKS. There is **no** Ni(III)/ligand-radical antiferromagnetic singlet at this level. (This is a withdrawn hypothesis, reported as such — not a silent omission.)

**Coordination and bonding.** Pseudo-octahedral: an approximately square-planar **equatorial N₂C₂ plane** from the macrocycle and **two trans axial chlorides** (Cl···Cl 4.446 Å). Physical bonding character (lengths + Mayer bond orders + charges together):

| Bond | d (Å) | Mayer BO | character |
|---|---|---|---|
| Ni–C49 / Ni–C59 | 1.925 / 1.926 | 0.949 / 0.948 | strongly covalent, carbene/aryl-type σ donors (shortest, highest-order Ni–L bonds) |
| Ni–N7 / Ni–N9 | 2.006 / 2.007 | 0.537 / 0.537 | predominantly dative N→Ni |
| Ni–Cl3 / Ni–Cl5 | 2.226 / 2.227 | 0.848 / 0.848 | polar-covalent axial chlorides |

Total Ni bonded valence (Mayer BVA) = 4.89. Frontier orbitals sit on the macrocycle π system (Ni 3d fraction ≈0.2 % HOMO, ≈0.03 % LUMO; gap 0.0751 Eₕ = 2.04 eV) — the d⁸ center is electronically inert.

**Formal valence vs calculated structure.** Each chloride bonds only to Ni, carries partial charge −0.24 (Mulliken) / −0.15 (Löwdin), BVA ≈ 1.1 → **2 × Cl⁻**. The macrocycle donors carry near-zero charge (N −0.13/−0.005; C +0.10/+0.013) and there is **no ligand radical** (BS collapse; zero spin density in S₀) → **neutral N₂C₂ ligand**. Molecular neutrality then gives **Ni(II)**, d⁸ — exactly matching the computed d population of 8.29 (Mulliken) / 8.45 (Löwdin) electrons with dα = dβ. Ni(IV) d⁶ and Ni(III) d⁷ are excluded by the d-count.

**How far is "Ni(II)" physical?** The electronic evidence pins the formal oxidation state uniquely, but oxidation state is bookkeeping, not an observable: the **computed net charge on Ni is ≈ 0** (−0.10 Mulliken, −0.03 Löwdin) despite the formal +2, because the carbene-like C donors and chlorides donate covalently. The fractional d population (8.29–8.45, not exactly 8) reflects that covalent mixing — it is *not* a fractional oxidation state. The robust, defensible statement is: **Ni(II) is the only formal assignment consistent with the d-count, the S = 0 spin state, the absence of ligand radicals, and molecular neutrality.**

**Excited states** (for discrimination only): the optimized triplet keeps Ni d⁸ (8.27) with metal spin ≈ −0.07; the two unpaired electrons live on the macrocycle π system (C61/C69/C18/C83 ≈ +0.27…+0.29, carbonyl O75 +0.23, donor carbons C49/C59 +0.22, alternating signs). The quintet distorts toward axial Cl dissociation (Ni–Cl 2.856 Å, BO 0.13). Excited states are **ligand-centered, not metal-centered**.

---

## 2. What was done (action sequence, software, parameters)

1. **Model building** (`code/build_complex4_model.py`, managed analysis program, RDKit): parsed the identity graph; built the organic frame (dative Ni bonds excluded, C=O double, 5/6-rings aromatic), sanitized, ETKDGv3 (30 conformers, seed 20261209), UFF relaxation, conformer ranking for a clean inward N₂C₂ pocket, iterative clash repair; Ni at pocket centroid, donors radially 2.05 Å, chlorides ±2.40 Å trans. Final v9 model: 0 clashes, min nonbonded distance 1.785 Å → `outputs/structures/complex4_rdkit_start.xyz`, `outputs/complex4_build_report.json`. (Eight earlier iterations failed — clashing/collapsed geometries crashed xTB; superseded, see failure notes.)
2. **GFN2-xTB pre-screen** (`xtb --gfn 2 --opt --uhf 0/2/4`, native jobs) for S₀/S₁/S₂ from the v9 model, plus `--hess` on S₀ (minimum confirmed; two tiny modes at −12.0 and −9.6 cm⁻¹).
3. **ORCA 6.1.1 B3LYP-D3BJ/def2-SVP optimizations** (`! B3LYP D3BJ def2-SVP Opt NormalOpt`, `MaxIter 150`, RIJCOSX, TightSCF, `nprocs 12`) for singlet (RKS), triplet and quintet (UKS), via `execute_action` with `method_spec.multiplicity` (a batched submission was rejected for missing that field and was resubmitted individually).
4. **Broken-symmetry test** (`code/orca_bs_singlet_opt.inp`, `code/orca_bs_sp_on_rks_geom.inp`; `! B3LYP D3BJ def2-SVP [Opt] TightSCF RIJCOSX` + `%scf BrokenSym 1,1`, `* xyz 0 3`): optimization + single point on the RKS geometry + `orca_2json` export.
5. **Refinement single points**: B3LYP-D3BJ/def2-TZVP on all optimized geometries (triplet and quintet on both DFT and xTB geometries) and TPSSh-D3BJ/def2-TZVP cross-checks.
6. **Electronic-structure extraction** (`code/analyze_complex4.py` + `code/summarize_analysis.py`, managed analysis programs): ORCA `property.txt` (Mulliken/Löwdin charges & spins, Mayer NA/QA/VA/BVA/bond orders, geometry), text output (energies, ⟨S²⟩), and `orca_2json` MO/overlap exports (nao = 1033). Densities built per spin (RKS: Pα = Pβ = C_occ C_occᵀ); Löwdin Q = S^½PS^½. Ni s/p/d gross populations, per-atom spin densities, frontier-MO metal/donor fractions. Condensed results: `outputs/complex4_report_numbers.json`; full evidence: `outputs/complex4_electronic_analysis.json`.

All input decks, logs and raw outputs are preserved under `outputs/execution_jobs/<job_id>/`; hashes and full paths are registered in `report/results.json`.

---

## 3. Key intermediate results

- **Spin gaps** (see table above); kT at 298 K = 0.026 eV ⇒ no thermal population of S₁/S₂.
- **Ni populations (S₀):** Mulliken total 28.10 (d 8.2945, dα = dβ = 4.1473); Löwdin total 28.03 (d 8.4470). Triplet: d 8.2745/8.4284, Ni spin −0.073/−0.055.
- **Charges (S₀, Mulliken/Löwdin):** Ni −0.098/−0.030; Cl −0.242/−0.154; N −0.128/−0.005; donor C +0.097/+0.013.
- **Geometry (S₀):** Ni–Cl 2.226/2.227 Å; Ni–N 2.006/2.007 Å; Ni–C 1.925/1.926 Å; Cl···Cl 4.446 Å (trans). Triplet geometry is nearly identical (Ni–N 1.989 Å); quintet is distorted (Ni–Cl up to 2.856 Å).
- **Mayer BVA:** Ni 4.886; Cl ≈ 1.12.

---

## 4. Limitations and scope

- Single-reference DFT only (no CASSCF/NEVPT2). The BS collapse and the large gap support single-reference adequacy, but a small multireference component cannot be excluded.
- def2-SVP geometries, def2-TZVP energies; no diffuse functions, no CBS extrapolation, no ZPE/thermal corrections. Gas-phase isolated molecule (no solvation/crystal packing — out of scope).
- No DFT Hessian (cost): minimum character verified at GFN2 level only (two modes < 13 cm⁻¹ — soft minimum).
- One starting conformer carried through; no conformer/tautomer ensemble sampled.
- Population analysis (Mulliken/Löwdin/Mayer) is basis- and scheme-dependent; d-counts are interpreted only to the precision needed to exclude d⁶/d⁷/d⁹ alternatives.
- Only the lowest triplet and quintet were characterized; no full spectroscopy, no water reactivity, no kinetics (all out of scope per task).
- Failed attempts retained for traceability: 8 early model builds, 3 xTB runs on clashed starts, 1 rejected action-batch submission, and the 2 collapsed BS trials (the collapse is itself the reported scientific result).

---

## 5. Files

- Structured results: `report/results.json` (objects, methods, hypotheses, decisions, calculation records, quantities, claims, artifacts with SHA-256, conclusion, resources, limitations, failure report).
- Condensed numbers: `outputs/complex4_report_numbers.json`; full extraction: `outputs/complex4_electronic_analysis.json`; build provenance: `outputs/complex4_build_report.json`; start structure: `outputs/structures/complex4_rdkit_start.xyz`.
- Code: `code/build_complex4_model.py`, `code/analyze_complex4.py`, `code/summarize_analysis.py`; BS input decks `code/orca_bs_singlet_opt.inp`, `code/orca_bs_sp_on_rks_geom.inp`.
