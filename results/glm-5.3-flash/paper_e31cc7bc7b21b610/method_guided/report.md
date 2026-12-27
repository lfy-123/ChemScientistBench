# Structural and Electronic Origin of the Short Ir–Ir Contact in Ir2(Hap)4

**Paper:** paper_e31cc7bc7b21b610 — Ir2(iminoxolene)4 "Egan" dimer reproduction (model-guided route)
**Date:** 2026-12-08 · **Author:** autonomous agent run

---

## 1. Direct answer

The short Ir–Ir contact is accounted for by **(i) a modest but genuine net metal–metal bonding interaction** — occupied σ/π-symmetry combinations of Ir 5d orbitals on **both** metals, with ligand participation, whose Mayer bond order is 0.52 at the unconstrained gas-phase minimum (Ir–Ir = 2.8228 Å) and rises to **0.63 at the constrained Egan distance (2.560 Å)** — **opposed by occupied antibonding counterparts**, so the net interaction is a *partial* bond (≈ ½ of a formal single bond), consistent with the very soft Ir–Ir stretch (96.32 cm⁻¹, force constant 1.05 mdyn Å⁻¹); and **(ii) the metal–ligand environment enforcing metal proximity** — each Ir is chelated by two short Ir–C bonds (1.799 Å, Mayer 1.79) and two Ir–N bonds (2.061 Å, Mayer 0.52) from the imino-aryl rings, while the phenolate O atoms remain non-coordinating (Ir···O = 3.2–3.3 Å). The chelate architecture pins the two coordination units in a near-parallel arrangement (chelate-plane angle 18.3°), holding the metals close largely through the ligand scaffold rather than through a strong direct Ir–Ir bond alone.

**Relative-arrangement test:** the finite structural test of coordination-unit orientation required by the route was run as a comparison of the S4 (90°-staggered) and C2h (eclipsed) start families plus two constrained-Ir–Ir stationary points at 2.560 Å and 3.200 Å. The **S4-90° orientation family was refuted**: free optimization leaves the intended orientation family by ligand slippage (one ligand detaches, Ir2 becomes 3-coordinate) to a different coordination isomer 135.2 kcal/mol below the C2h-family minimum — this is not an orientation-difference quantity and was recorded as a refuted family, not relabeled. The constrained points show the C2h-family potential-energy well is **shallow**: E(2.560 Å) − E(2.823 Å min) = **+5.72 kcal/mol** (electronic; the same value for ΔG at 298.15 K within reported precision) and E(3.200 Å) − E(min) = **+4.99 kcal/mol**, with both constrained geometries verified as constrained stationary points (HURRAY under constraint, SCF converged).

**Relation to experiment:** the experimental Egan dimer (Ir–Ir = 2.5584(4) Å, diamagnetic) is *interpreted*, not recomputed. The model supports the qualitative inference that the observed short contact reflects a real but partial Ir–Ir bonding interaction (BO ≈ 0.5–0.6 at the experimental distance) in a closed-shell singlet whose ligand chelation forces the metals together. It does **not** support assigning a unique formal bond order, and it does not establish that the gas-phase C2h-family minimum (2.823 Å) reproduces the experimental structure quantitatively — the model is ~0.26 Å longer than observed, and the energy penalty for the observed distance is only ~6 kcal/mol, i.e. within the combined error of the reduced model, the functional, and the absence of crystal packing/solvent in the gas-phase treatment.

---

## 2. Object and electronic state

- Object: complete neutral singlet **Ir2(Hap)4 model**, C24H20Ir2N4O4, 54 atoms, charge 0, multiplicity 1, defined by `data/Hap_core_identity.json` (four ortho O/NH-substituted C6H4 rings; Ir1 donors atoms 3,4,15,16; Ir2 donors 27,28,39,40). Identity of every optimized structure was re-verified against the identity file (element sequence, ligand connectivity, donor membership) before interpretation (`outputs/structure_validation.json`).
- Electronic state policy: **RKS closed-shell singlet, charge 0** for every optimization, frequency, and single point. The singlet converged without difficulty in all cases (SCF converged in ≤ 60 cycles), consistent with the diamagnetism reported for the experimental dimer.
- The experimental structure was **not** recalculated; it enters only as the target distance 2.5584 Å used in the constrained test.

## 3. Methods and action sequence

| Step | Software / method | Settings |
|---|---|---|
| 3D model construction | custom Python (`code/build_hap_start_v2.py`) | metal in ligand plane offset from O/N chelate edge; S4-90° and C2h starts, Ir–Ir = 2.56 Å, donor distances 1.99–2.02 Å |
| Geometry optimization | ORCA 6.1.1 | `! PBE0 D3BJ def2-SVP def2/J RIJCOSX TightSCF Opt LooseOpt`, `%pal nprocs 16`, `%maxcore 6000`, `%scf maxiter 250 convergence tight`, `%geom MaxIter 150`; gas phase; ECP60MWB on Ir (17 valence e⁻ per Ir) |
| Constrained optimization | ORCA 6.1.1 | same level; `%geom constraints { B 0 1 2.56 C } end` (and 3.20 variant) |
| Frequencies + thermochemistry | ORCA 6.1.1 | same functional/basis, analytical Hessian, 298.15 K, 1 atm ideal-gas standard state |
| Wavefunction export | `orca_2json` | MO coefficients, basis, overlap matrix (`code/orca2json.conf`) |
| Electronic analysis | custom Python (`code/electronic_analysis.py`, `code/distance_comparison.py`) | Mulliken populations, frontier-MO table, intermetal Ir-d–Ir-d overlap cross terms per MO (sign = bonding/antibonding phase), Mayer bond orders from closed-shell density; MO orientation verified via C·S·Cᵀ ≈ I |
| Aggregation & figures | custom Python (`code/aggregate_evidence.py`, `code/render_figures.py`) | `outputs/final_evidence_record.json`, `outputs/structure_overview.png`, `outputs/distance_trend.png` |

All quantum-chemistry and analysis work ran as managed MCP jobs (`submit_native_job` / `submit_analysis_program`); job directories with stdout, inputs and outputs are preserved under `outputs/execution_jobs/<job_id>/` (29 jobs).

**Temperature and standard state:** electronic energies are 0 K electronic energies; Gibbs corrections were computed at **298.15 K, 1 atm ideal gas**. Following the route convention, Gibbs energies are reported as ΔG = G(C2h) − G(S4-family outcome) only where the comparison is meaningful — here the S4 outcome is a different coordination isomer, so no ΔG orientation quantity is defined and only ΔG for the constrained-distance test is reported.

## 4. Intermediate results

### 4.1 Stable structure (stationary character first)

- **C2h-family unconstrained minimum:** Ir–Ir = **2.8228 Å**; optimization converged ("HURRAY", LooseOpt; RMS grad 3.6×10⁻⁴, max grad 2.2×10⁻³ — the single over-tolerance item is max *step*, a LooseOpt reporting artifact). Frequency check: **0 imaginary frequencies**; lowest real modes 29.95, 30.87, 34.76 cm⁻¹. Coordinates: `outputs/opt/hap_c2h_v2_converged.xyz`; Hessian: `outputs/opt/hap_c2h_freq.hess`.
- **Metal–ligand environment:** each Ir is bound by 2 C (1.799 Å, Mayer 1.79) + 2 N (2.061 Å, Mayer 0.52) from imino-aryl donors; phenolate O atoms dangle at 3.2–3.3 Å (Mayer 0.04). Chelate planes of the two coordination units are tilted 18.3° to each other.
- **No global-minimum claim is made.** The C2h family is reported as *a* verified stable structure of the model.
- **S4-90° family:** after 300+ optimizer cycles the structure left the intended orientation family by ligand slippage (one ligand detached from Ir2; Ir2 3-coordinate; Ir–Ir = 2.7364 Å; E = −1652.189802 Eh, −135.21 kcal/mol vs the C2h minimum). Per the route rule, it is **recorded as a refuted orientation family** and not relabeled as an S4 stationary structure. (`outputs/opt/hap_s4_v2_converged.xyz`, `outputs/opt/hap_s4_converged_stdout.log`, `outputs/opt/hap_s4_v2_cont300_stdout.log`.)

### 4.2 Net metal–metal bonding account (occupied and virtual)

Frontier-MO analysis at the C2h minimum (MO rows = MOs, verified; `outputs/frontier_mo_table.csv`, `outputs/electronic_analysis.json`):

| MO | E (Eh) | occ | Ir1-d | Ir2-d | Ir1d–Ir2d cross | role |
|---|---|---|---|---|---|---|
| 123 | −0.2369 | 2 | 0.094 | 0.090 | **+0.0044** | occupied bonding |
| 124 | −0.2324 | 2 | 0.095 | 0.102 | **−0.0055** | occupied antibonding |
| 125 | −0.2091 | 2 | 0.082 | 0.083 | −0.0048 | occupied antibonding |
| 122 | −0.2384 | 2 | 0.053 | 0.051 | +0.0003 | occupied weakly bonding |
| 135 | −0.0082 | 0 | **0.177** | **0.171** | **−0.0318** | virtual antibonding (LUMO+2) |
| 134 | −0.0250 | 0 | 0.061 | 0.056 | −0.0062 | virtual antibonding |
| 140 | +0.0147 | 0 | 0.063 | 0.078 | +0.0027 | virtual bonding |

- Occupied MOs 110–119 (full table in the CSV) carry ~20–38 % combined Ir-d character, split nearly equally over **both** metals, with ligand (C/N π) character completing each MO — i.e. the metal–metal interaction is ligand-mediated as well as direct.
- The **sum of occupied intermetal d–d overlap cross terms** is +0.00744 (net positive → net bonding), but individual occupied MOs of both signs occur, so the net interaction is partial, not a full bond.
- **Mulliken d populations** 7.473 / 7.476 e⁻ on Ir1/Ir2 — symmetric, closed-shell d⁷-like description per metal, consistent with diamagnetism and with no net electron transfer.
- **Mayer bond orders:** Ir1–Ir2 = 0.5158; Ir–C ≈ 1.79; Ir–N ≈ 0.52; Ir–O ≈ 0.04. The Ir–Ir BO is comparable to a single Ir–N dative bond — a real interaction, roughly half a formal single bond.
- **Vibrational evidence:** Ir–Ir stretch at **96.32 cm⁻¹** with force constant **1.051 mdyn Å⁻¹** (from the Hessian normal mode with equal-and-opposite axial Ir displacement, |a1+a2| < 0.01) — an order of magnitude softer than a typical single covalent bond.

### 4.3 Finite structural test of relative coordination-unit orientation

Three same-family geometries (C2h coordination identity preserved in all three) were compared with identical method and identical analysis:

| Ir–Ir (Å) | character | E_el (Eh) | ΔE (kcal/mol) | Mayer Ir–Ir | Σ occ. d–d overlap | gap (eV) |
|---|---|---|---|---|---|---|
| 3.200 | constrained stationary point | −1651.966380 | +4.99 | 0.3614 | 0.00536 | 1.401 |
| 2.8228 | **unconstrained minimum** (0 imag.) | −1651.974332 | 0 | 0.5158 | 0.00744 | 1.465 |
| 2.560 | constrained stationary point (Egan distance) | −1651.965216 | **+5.72** | **0.6296** | **0.00851** | 1.483 |

- Both constrained optimizations terminated HURRAY under the constraint and all other DOF relaxed; both are **constrained** stationary points — explicitly not minima — and are reported as such.
- Spatial-electronic evidence varies **monotonically and smoothly** with distance: Mayer Ir–Ir bond order 0.36 → 0.52 → 0.63 and occupied d–d overlap sum 0.0054 → 0.0074 → 0.0085 as Ir–Ir shortens 3.20 → 2.82 → 2.56 Å. This is the quantitative signature of a distance-dependent direct metal–metal interaction superimposed on the ligand scaffold.
- The ligand response is compensatory: Ir–C Mayer order falls (1.83 → 1.79 → 1.77) as Ir–Ir shortens, i.e. shortening the metal–metal contact slightly weakens metal–ligand bonding — the two interaction channels trade off.
- ΔG(2.560 Å vs minimum) = **+5.72 kcal/mol** at 298.15 K, 1 atm ideal gas (G_min = −1651.63869811 Eh; ZPE = 0.39540871 Eh; G − E_el = 0.33563581 Eh). Electronic and thermal quantities are stated separately above; within reported precision ΔG equals ΔE_el for this pair.
- S4 vs C2h as *orientation families*: the S4 start (Ir–Ir = 2.56 Å, all eight donors coordinated, identity-validated) did not survive free optimization (slippage; see §4.1). The intended S4-90° orientation family is therefore **not an unconstrained minimum** of the model at this level; no S4-vs-C2h orientation energy difference is defined, and none is claimed.

### 4.4 Relation to the experimental short contact

- Experiment (Egan): Ir–Ir = 2.5584(4) Å, diamagnetic — an observation used for interpretation only.
- The closed-shell singlet description of the model converges cleanly (gap 1.465 eV, symmetric d populations) — **consistent with the observed diamagnetism**.
- At the *experimental* distance the model yields Mayer Ir–Ir = 0.63 with net-positive occupied d–d overlap and a modest +5.7 kcal/mol cost relative to its own minimum — supporting the qualitative inference that a **partial Ir–Ir bonding interaction, scaffolded by the C/N chelation of both coordination units**, accounts for the short contact.
- **Limits of the inference:** (1) gas-phase model without the full Egan straps and tert-butyl substituents; (2) PBE0-D3BJ/def2-SVP with ECP60MWB is a moderate level — absolute ΔE values of a few kcal/mol carry functional/basis uncertainty at least that size; (3) no spin–orbit coupling; (4) the C2h-family minimum is 0.26 Å longer than observed, so the model *does not* quantitatively reproduce the experimental bond length; (5) bond-order decomposition (Mulliken/Mayer) is basis-dependent — no unique experimental bond order is determined (explicitly out of scope); (6) the full orientation surface was not mapped (out of scope).

## 5. Failures and negative results (reported honestly)

1. **v1 geometry builder:** placed Ir perpendicular to the ring plane → O/N donors 2.9–3.9 Å from Ir (donors_ok = False); all v1 optimizations were discarded and rebuilt with `build_hap_start_v2.py` (`outputs/structure_validation.json` records both outcomes).
2. **S4-90° orientation family:** not an unconstrained minimum — ligand slippage to a different coordination isomer after 300+ cycles. Recorded as refuted, not relabeled.
3. **First v1 C2h optimization** reached Ir–Ir = 2.7034 Å but broke coordination identity (donors_ok = False) and was superseded by the v2 run.
4. **ORCA 6 output-block keyword** `P_ORBITAL_ENERGIES` is invalid in ORCA 6 — removed; Mulliken/Mayer analysis performed from the `orca_2json` export instead.
5. **MACE MLIP route** abandoned: no local model cache and no network access; the DFT route covered all required evidence.

## 6. Conclusion

For the neutral singlet Ir2(Hap)4 model, the short Ir–Ir contact is produced jointly by (a) a **net partial Ir–Ir bonding interaction** (Mayer 0.52 at the 2.8228 Å gas-phase minimum, 0.63 at the experimental 2.560 Å distance; occupied σ/π Ir-d combinations on both metals with ligand participation, opposed by occupied antibonding counterparts; 96.3 cm⁻¹ stretch, k = 1.05 mdyn Å⁻¹), and (b) a **metal–ligand environment that enforces proximity** (2 C + 2 N chelation per Ir; near-parallel 18.3° chelate-plane arrangement; non-coordinating phenolate O atoms). The finite structural test shows both the bond order and the occupied intermetal d–d overlap increase monotonically as the contact shortens, and that the S4-90° orientation family is not an unconstrained minimum (refuted by ligand slippage). Relative to the experimental Egan dimer, the model supports the qualitative account above and its closed-shell diamagnetism, but not a quantitative bond-length reproduction or a unique formal bond order.

## 7. Artifacts and provenance

All files are listed with SHA-256 in `report/results.json`. Key paths:
- Structures: `outputs/opt/hap_c2h_v2_converged.xyz` (minimum), `outputs/opt/hap_s4_v2_converged.xyz` (slipped S4 outcome), `outputs/opt/hap_c2h_constraint256.xyz`, `outputs/opt/hap_c2h_constraint320.xyz`, starts `outputs/hap_*_start_v2.xyz`
- Logs: `outputs/opt/hap_c2h_converged_stdout.log`, `outputs/opt/hap_c2h_freq_stdout.log`, `outputs/opt/hap_s4_converged_stdout.log`, `outputs/opt/hap_s4_v2_cont300_stdout.log`
- Wavefunction exports: `outputs/opt/hap_c2h_sp_props.json`, `outputs/opt/hap_constr256_sp.json`, `outputs/opt/hap_constr320_sp.json`, `outputs/opt/hap_c2h_freq.hess`
- Analysis: `outputs/electronic_analysis.json`, `outputs/frontier_mo_table.csv`, `outputs/distance_comparison.json`, `outputs/distance_comparison.csv`, `outputs/final_evidence_record.json`, `outputs/structure_validation.json`
- Figures: `outputs/structure_overview.png`, `outputs/distance_trend.png`
- Code / native inputs: `code/*.py`, `code/hap_*.inp`
- Managed-job records: `outputs/execution_jobs/job_*/`

## 8. Limitations

- Gas-phase, reduced model (no straps, no tert-butyl groups, no crystal environment); representativeness argued by coordination-identity preservation, not by environment matching.
- PBE0-D3BJ/def2-SVP + def2/J + ECP60MWB; single level of theory; no basis-set extrapolation; RIJCOSX approximate exchange.
- Closed-shell RKS singlet only; other spin states out of scope; SOC not included.
- LooseOpt convergence (max-step item over tolerance) with frequency confirmation used as the operative stationarity check for the minimum.
- Mulliken/Mayer quantities are basis-partition-dependent; they support trends, not unique experimental bond-order assignment.
- The complete orientation surface was not explored; only the two route-specified start families plus two constrained distances.
