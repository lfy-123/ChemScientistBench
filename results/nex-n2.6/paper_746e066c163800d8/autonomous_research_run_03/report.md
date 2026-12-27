# Static first hyperpolarizability and tensor character of four helicenes

**Paper:** paper_746e066c163800d8 · **Date:** 2026-12-12 · **Scope:** structure–response relationship from the static nonlinear optical response (ω = 0) of compound_1 (C30H18), compound_3 (C36H20), compound_5 (C48H24), compound_7 (C52H24), supplied as mapped SMILES.

---

## 1. Research question

How does the molecular structure of the four supplied helicenes control their static first hyperpolarizability response β_HRS(0;0,0) and the character of the β tensor, quantified by the irreducible dipole (J=1) / octupole (J=3) decomposition?

Per the task definition, β_HRS(0;0,0) = √(⟨β_ZZZ²⟩ + ⟨β_XZZ²⟩) with isotropic orientational averages, reported in 10⁻³⁰ esu, and DR = ⟨β_ZZZ²⟩/⟨β_XZZ²⟩. The static limit is computed directly (ω = 0); the 4556 nm (0.1 eV) condition mentioned in the problem facts is explicitly *not* the static limit and was not used.

## 2. Key result

**The static β_HRS of these helicenes is controlled by the fused-ring arrangement, not by molecular size.** Compound_5 (13 rings, 1.26×10⁻³⁰ esu) and compound_3 (9 rings, 1.20×10⁻³⁰ esu) respond roughly twice as strongly as compound_1 ([7]helicene, 7 rings, 0.59) and compound_7 (15 rings, 0.52) — the *smallest* response of the series belongs to the *largest* molecule, whose mean polarizability is nevertheless the largest (α_iso = 671 a.u. vs 321 a.u. for compound_1). All four are mixed dipole–octupole radiators (DR = 1.9–3.9, between the pure-octupole limit 1.5 and the pure-dipole limit 9), but their irreducible tensor characters differ sharply: compound_3 (ρ = ‖β(J=3)‖/‖β(J=1)‖ = 3.3) and compound_7 (ρ = 2.5) are octupole-amplitude dominated, while compound_1 and compound_5 are balanced (ρ ≈ 1.1–1.2).

## 3. Methods

**Pipeline:** supplied mapped SMILES → 3D helical seed → GFN2-xTB optimization + Hessian → DFT response single points → tensor analysis.

1. **3D seed construction (custom, `build_helical2.py`).** RDKit ETKDG returned zero conformers for all four fused helicenes and the OpenBabel builder produced wrong fusion geometry (xTB then relaxed to wrong isomers), so the connectivity was realized directly: SSSR ring perception on the sanitized graph, hexagonal-lattice tiling (C–C = 1.40 Å) walked over the ring-fusion graph, hydrogens on external bisectors, and a vertical lift z = 0.80 Å × ring-BFS depth that unrolls the self-overlapping planar spiral into a helical (P-type) staircase. Seeds have ring-bond deviations ≤ 0.21 Å and minimum interatomic distance 1.090 Å.
2. **Geometry optimization: GFN2-xTB** (`xtb 6.7.1`, `--ohess tight`, neutral singlet). All four converged (32–50 iterations, gnorm ≤ 4×10⁻⁴) with **zero imaginary frequencies** (lowest real modes 32.9–45.6 cm⁻¹, helical torsions). Ring counts (7/9/13/15) and formulas were re-verified on the optimized geometries by exhaustive 6-cycle enumeration.
3. **Static response: Gaussian 16 Rev. C.01, `Polar` (analytic CPHF)** on the xTB geometries: B3LYP/Def2SVP for all four (primary), CAM-B3LYP/Def2SVP for all four and B3LYP/Def2TZVP for compound_1/7 (sensitivity). Route `#p … Polar Int=UltraFine SCF=Tight`, 12 cores / 40 GB each.
4. **Independent replication: PySCF 2.13.1 finite-field** (DF-RKS B3LYP/def2-SVP, 19-field stencil, F = 0.002 a.u., grid level 4, conv_tol 10⁻¹¹): diagonal β_ijj = [μᵢ(+Fⱼ)+μᵢ(−Fⱼ)−2μᵢ(0)]/F², mixed β_ijk = [μᵢ(+Fⱼ+Fₖ)−μᵢ(+Fⱼ−Fₖ)−μᵢ(−Fⱼ+Fₖ)+μᵢ(−Fⱼ−Fₖ)]/(4F²).
5. **Tensor analysis (`analyze_beta.py`).** Gaussian's printed β is sign-converted to β_ijk = ∂²μᵢ/∂Eⱼ∂Eₖ = −∂³E/∂Eᵢ∂Eⱼ∂Eₖ (sign verified on the water pilot). With tᵢ = Σⱼ β_ijj: ‖β(J=1)‖² = (3/5)Σtᵢ², ‖β(J=3)‖² = ‖β‖²−‖β(J=1)‖², ⟨β_ZZZ²⟩ = ‖β₁‖²/5 + (2/35)‖β₃‖², ⟨β_XZZ²⟩ = ‖β₁‖²/45 + (4/105)‖β₃‖² (both closed forms verified against 200 000-rotation Monte-Carlo sampling, agreement < 0.1%). β_HRS = √(⟨β_ZZZ²⟩+⟨β_XZZ²⟩); DR = ⟨β_ZZZ²⟩/⟨β_XZZ²⟩; ρ = ‖β₃‖/‖β₁‖. **Unit conversion: 1 a.u. of β = 8.6393×10⁻³³ esu, i.e. β_HRS[10⁻³⁰ esu] = β_HRS[a.u.] × 8.6393×10⁻³.**

**Validation.** A water pilot established Gaussian-CPHF ↔ PySCF-FD agreement to ~0.1 % on β (and opposite output-sign conventions). Kleinman symmetry (exact at ω = 0) is used to symmetrize the FD tensor; the spread between independent FD routes per component is ≤ 4.1 a.u. (largest on the small xxy component of compound_1) and is carried into the uncertainty estimates.

## 4. Results

**Primary level: B3LYP/Def2SVP (analytic CPHF) on GFN2-xTB geometries.**

| compound | rings | β_HRS (a.u.) | β_HRS (10⁻³⁰ esu) | DR | ρ = ‖β₃‖/‖β₁‖ | ‖β₁‖ (a.u.) | ‖β₃‖ (a.u.) | α_iso (a.u.) | gap (eV) |
|---|---|---|---|---|---|---|---|---|---|
| compound_1 | 7 | 68.36 | 0.591 | 3.93 | 1.10 | 117.5 | 129.7 | 321 | 3.84 |
| compound_3 | 9 | 138.53 | 1.197 | 1.88 | 3.32 | 122.8 | 407.8 | 499 | 1.31 |
| compound_5 | 13 | 145.74 | 1.259 | 3.76 | 1.16 | 246.1 | 285.9 | 575 | 2.01 |
| compound_7 | 15 | 60.46 | 0.522 | 2.12 | 2.54 | 66.2 | 167.8 | 671 | 1.59 |

**Sensitivity and replication (β_HRS in 10⁻³⁰ esu):**

| compound | B3LYP/Def2SVP (G16) | CAM-B3LYP/Def2SVP | B3LYP/Def2TZVP | PySCF FF B3LYP/def2-SVP | FF vs G16 |
|---|---|---|---|---|---|
| compound_1 | 0.591 | 0.437 | 0.730 | 0.593 | +0.4 % |
| compound_3 | 1.197 | 1.153 | — | 1.106 | −7.6 % |
| compound_5 | 1.259 | 1.004 | — | 1.282 | +1.9 % |
| compound_7 | 0.522 | 0.746 | 0.737 | 0.519 | −0.6 % |

The two engines agree to 0.4–7.6 % at the same level — far tighter than the functional/basis spread — so the numbers above are numerically robust, and the residual method uncertainty of the *absolute* values is ±10–40 %.

## 5. Tensor character: amplitude vs HRS intensity

The irreducible decomposition separates *how octupolar the tensor is* (ρ) from *how brightly it scatters* (β_HRS). These must not be conflated:

- **compound_3** has by far the largest octupole amplitude (‖β₃‖ = 408 a.u., ρ = 3.3) but essentially the same β_HRS as compound_5 (ρ = 1.2), because the orientational averages weight ‖β₁‖² with coefficients 1/5 and 1/45 but ‖β₃‖² only with 2/35 and 4/105 — i.e. **7–9.3× weaker per unit norm**. A pure-amplitude reading (ρ alone) would misrank the HRS response.
- **compound_7** combines a small dipolar norm (‖β₁‖ = 66 a.u.) with a large octupolar norm (‖β₃‖ = 168 a.u., ρ = 2.5): its HRS response is the smallest of the series even though its tensor is strongly octupolar.
- All four DR values (1.9–3.9) sit between the pure-octupole (1.5) and pure-dipole (9) limits: none of these molecules is a pure dipolar or pure octupolar HRS radiator.

## 6. Structure–response relationship

- **Annulation/extension of the helical π-framework raises the response:** adding fused rings to the [7]helicene backbone (compound_3) and extending the helical framework (compound_5) roughly doubles β_HRS relative to compound_1. The dominant β components (xxx, xxy, yxy, yyy) lie in the molecular plane along the helical long axis, i.e. the response is carried by the extended conjugated framework, with the helical wrap contributing the octupolar part.
- **Cyclically closed fusion suppresses the net response:** compound_7's 15-ring framework (cyclic fusion graph, most elongated shape, aspect ratio 3.2) supports the largest polarizability but the smallest β_HRS and a strong octupolar character — a more symmetric charge redistribution cancels the dipolar response that β_HRS weights most.
- **α and β dissociate:** α_iso grows monotonically with ring count (321 → 499 → 575 → 671 a.u.) while β_HRS does not (0.59 → 1.20 → 1.26 → 0.52). Polarizability is a size proxy; static β_HRS is not.
- **Caveat (association ≠ causality):** with four structures at one geometry level, ring count, fusion topology and helical pitch co-vary. The association between fusion pattern and tensor character is established; a unique causal attribution to a single structural feature is **not** established (and new derivatives / torsion scans were out of scope).

## 7. Robustness, limitations, incomplete work

- **Robust:** high-response pair {compound_3, compound_5} vs low-response pair {compound_1, compound_7} at every level computed; octupole-dominance ordering ρ(compound_3) > ρ(compound_7) > ρ(compound_5) ≈ ρ(compound_1); two-engine agreement; Monte-Carlo-verified averaging.
- **Method-sensitive:** absolute β_HRS (±10–40 %); CAM-B3LYP lowers compound_1/5 by 20–26 % but raises compound_7 by 43 %; Def2TZVP raises compound_1/7 by 24–41 %. The **compound_1 vs compound_7 ordering is not settled** (B3LYP/Def2SVP: 1 > 7; CAM-B3LYP and Def2TZVP: 7 > 1).
- **Not done (see `incomplete_work` in results.json):** DFT-level geometry optimization (all response values use GFN2-xTB geometries); FF field-amplitude/basis convergence for the compound_3 offset (7.6 %); unique structural-causality attribution.
- **Provenance note:** an infrastructure interruption (host migration) cancelled 4 PySCF and 8 Gaussian jobs mid-flight; they were identified via the job records (status `cancelled`, `source_host_stopped`, no outputs) and resubmitted under new submission keys. No completed work was duplicated and no cancelled run is treated as evidence. One genuine method bug was found and fixed during the rerun: the unhyphenated `CAMB3LYP` Gaussian keyword is invalid (`QPErr` syntax error); the corrected `CAM-B3LYP` decks produced the reported values.

## 8. Conclusion

The static nonlinear optical response of these four helicenes is **not a size effect**. It is governed by how the fused-ring framework distributes oscillator strength between dipolar and octupolar response channels: annulated/extended helical frameworks (compound_3, compound_5) double β_HRS relative to [7]helicene, while the cyclically fused 15-ring compound_7 — despite the largest polarizability — has the smallest β_HRS and a strongly octupolar tensor. Because HRS intensity weights the dipolar irreducible component 7–9× more strongly than the octupolar one per unit norm, octupole-amplitude dominance (ρ ≫ 1) does not by itself produce large HRS response. All quantitative claims rest on two independent engines that agree to 0.4–7.6 %, closed-form orientational averages verified by Monte-Carlo sampling, and minima verified to have zero imaginary frequencies.

---

*Evidence: all raw logs, geometries, tensors and merged tables are listed with SHA-256 hashes in `report/results.json` (evidence section); the compact numbers quoted here are from `outputs/execution_jobs/job_dc612f8c0009449c87e2f181846356a5/outputs/analysis/beta_hrs_table.csv` and `beta_summary.json`.*
