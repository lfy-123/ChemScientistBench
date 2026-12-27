# Case 12 — Photosensitized skeletal rearrangement of S to methyl 5-oxo-7-phenylbicyclo[5.1.0]octane-1-carboxylate

**Direct answer.** Under thioxanthone (TXO)/395 nm/DMSO conditions the substrate S (methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate) reaches its reactive manifold by **triplet energy transfer from TXO T1 to the substrate**: TXO E_T1 = 2.55 eV (adiabatic-like) / 3.10 eV (vertical) at B97-3c vs substrate E_T1 = 3.37 eV (vertical) / 3.63 eV (adiabatic-like), making the transfer exergonic by ≈0.2–0.5 eV. The required skeletal bond changes in the substrate numbering are: **break C5–C18, form C5–C7 and C18–C8, reduce C7=C8 to C7–C8**, with the carbonyl staying on C18 (ring expansion cyclopentanone → cyclohexanone C5-C15-C16-C17-C18-C8) and the cyclopropane being C5–C6–C7 (only the C5–C7 bond is new). Among the two candidate relative configurations, the **cis product is computed to be 19.9–24.0 kcal/mol more stable than the trans product** (GFN2-xTB electronic/ΔG298 and B97-3c electronic). A formation-specific ΔΔG‡(cis vs trans) could **not** be established: no transition state of the skeletal reorganization was validated (the searches relaxed to an alkene-isomerized conformer instead), and the only located biradical with product-type bond changes has a trans ester/phenyl disposition on its forming cyclopropane — contrary evidence from a non-product topology. The thermodynamic preference for cis is the supported selectivity statement; the TS-level formation preference is declared unresolved.

---

## 1. Models and methods

| Model | Method / software | Use |
|---|---|---|
| M_struct | RDKit ETKDGv3 + MMFF94s (managed `submit_analysis_program`, runtime `core`) | 3D construction of S, P_cis, P_trans, TXO, DMSO; S→P atom-mapping verification |
| M_xtb_gfn2 | GFN2-xTB 6.7.1 (`optimize_geometry` tight, `calculate_hessian`) | all minima, TS-candidate relaxations, triplet relaxations, RRHO thermochemistry (298.15 K) |
| M_orca_b973c | ORCA 6.1.1 B97-3c single points (incl. D3BJ + SRB, internal def2-mTZVP) | energy refinement on xTB geometries (dual-level) |
| M_orca_wb97xd4_tddft | ORCA 6.1.1 TD-DFT/TDA WB97X-D4rev/def2-SVP, 10 singlet + 10 triplet roots | TXO vertical absorption / triplet energy |

All calculations charge 0; closed-shell states multiplicity 1, open-shell triplets multiplicity 3 (validated by `<S²>` = 2.005–2.010 in ORCA and `uhf=2` xTB runs). Energies are **electronic** (B97-3c FINAL SINGLE POINT ENERGY incl. D3BJ+SRB; GFN2-xTB SCF) or **Gibbs** (GFN2-xTB RRHO, 298.15 K, 1 atm, frequencies above the 5 cm⁻¹ cut-off as computed). Common reference: the S ground-state minimum (optS1) at the same method. Gas-phase model; DMSO not explicitly solvated (declared approximation).

## 2. Structures and bond-change accounting (evidence E_struct_gen, E_conn, E_corrected)

The supplied atom maps fix the S→P mapping (18 of 19 bonds conserved; C7=C8→C7–C8; C5–C12 and C12–C19 formed in P numbering = C5–C7 and C18–C8 in S numbering; C5–C18 broken). In S numbering the rearrangement is: **break C5–C18; form C5–C7 and C18–C8; C7=C8 → C7–C8**; the carbonyl remains C18=O19; the ring expands C5-C15-C16-C17-C18 → C5-C15-C16-C17-C18-C8; the cyclopropane is C5–C6–C7, requiring only the new C5–C7 bond. The cyclopropane-face test on the two P minima gives +1.56 (cis) and −1.56 (trans), confirming both relative configurations were built and preserved.

## 3. Reactive-state access under TXO/395 nm (evidence E_tddft_txo, E_txo_s0_b973c, E_b973c_triplets)

| Quantity | Value | Definition |
|---|---|---|
| 395 nm photon | 3.139 eV (72.4 kcal/mol) | hc/λ |
| TXO S2 (bright) | 4.485 eV, f = 0.113 | TDA WB97X-D4rev/def2-SVP vertical |
| TXO S1 (dark) | 3.919 eV, f ≈ 0 | same |
| TXO T1 (TDA) | 3.44 eV | same |
| TXO T1 vertical | 3.098 eV (71.4 kcal/mol) | B97-3c E(T1, TXO-S0 geom) − E(S0) |
| TXO T1 adiabatic-like | 2.545 eV (58.7 kcal/mol) | B97-3c E(T1, xTB-T1 geom) − E(S0) |
| S T1 vertical | 3.374 eV (77.8 kcal/mol) | B97-3c |
| S T1 adiabatic-like | 3.63 eV (83.5 kcal/mol) | B97-3c |

The 395 nm photon matches the computed TXO absorption onset, and TXO T1 (2.55–3.10 eV) lies above the substrate T1 (3.37 eV vertical), so Dexter-type triplet transfer TXO(T1) → S(T1) is exergonic by ≈0.2–0.5 eV. The substrate T1 is computed as a ketone-localized triplet (xTB-relaxed structure keeps the alkene intact, C7=C8 1.327 Å, C8···C18 4.88 Å). Direct substrate 395 nm absorption is spin-forbidden and is not part of the supported route. No ISC or energy-transfer rates were computed (out of scope).

## 4. Skeletal reorganization: computed stationary points (evidence E_opt_batch3, E_hess_batch, E_b973c_batch1, E_conn, E_corrected)

| Point | GFN2-xTB electronic | GFN2-xTB ΔG(298 K) | B97-3c electronic | Character (validated) |
|---|---|---|---|---|
| S (reactive folded conformer optSfold) | +2.45 | — | — | minimum, C8···C18 3.85 Å |
| "TS1g" | +61.78 | +50.77 | +59.33 | **alkene-isomerized minimum** (C6=C7 1.311 Å styrenyl; C5–C18 intact 1.528 Å; 1 imag. −18.6 cm⁻¹ = numerical zero) — NOT the skeletal TS |
| BR1 | +46.38 | +37.64 | +45.51 | ring-opened biradical, shallow stationary point (1 imag. −7.7 cm⁻¹): C5–C18 broken (2.64 Å), C5–C7 (1.50 Å) and C18–C8 (1.45 Å) formed, C7–C8 reduced (1.53 Å); extra C5–C8 (1.51 Å) and C6–C8 (1.50 Å) contacts = cyclobutane-fused topology, not the product |
| Triplet closure point (Ketyl_T1) | +84.96 | +69.23 | — | 2 imaginary modes (−261.4, −15.8 cm⁻¹) → **not a minimum**; contrary-pathway evidence only |
| S T1 (relaxed) | +77.77 | — | +77.8 vert / +83.5 adia | ketone-localized triplet, alkene intact |
| P_cis | −3.11 | −0.79 | +5.05 | minimum, cis face test +1.56 |
| P_trans | +16.74 | +20.33 | +29.08 | minimum, trans face test −1.56 |

**No validated transition state of the skeletal reorganization was located.** The coordinate-surgery search intended to find a concerted C5–C18-cleaving TS instead relaxed to an alkene-isomerized conformer; BR1 does contain the product-type bond pattern but with non-product extra bonds. Ground-state Norrish-I cleavage (BR1 at +45.5 kcal/mol above S0) and triplet ketyl-O addition (Ketyl_T1 not a minimum) were computed and rejected as accessible routes. The pathway is therefore supported at the level of (i) computed sensitized-state access (Section 3) and (ii) a biradical minimum that already contains the product bond changes, with the actual connectivity-forming transition state remaining unresolved.

## 5. cis/trans preference (evidence E_hess_Pcis, E_hess_Ptrans, E_b973c_batch1, E_conn)

**Thermodynamic preference: cis.** P_cis is lower than P_trans by 19.85 kcal/mol (xTB electronic), 21.13 kcal/mol (xTB ΔG298) and 24.03 kcal/mol (B97-3c electronic). Both minima have zero imaginary frequencies and the correct relative configuration (face tests ±1.56).

**Formation preference: not established at TS level.** No cis- or trans-leading skeletal transition state was validated. The single biradical conformer with product-type bond changes (BR1) has a **trans** ester/phenyl disposition on its forming C5–C6–C7 cyclopropane (face products −1.185 / +0.194) — contrary evidence for cis formation from that conformer, though BR1's cyclobutane-fused topology means it is not on the product path either. The conditional formation comparison required by the task is therefore reported as unresolved, clearly separated from the product-stability result and from the photophysical access statement.

## 6. State/precursor connection and rejected alternatives (evidence E_triplet_batch1/2, E_hess_ketyl, E_tddft_txo)

Supported chain: 395 nm → TXO S2/S1 → TXO T1 → substrate T1 (exergonic transfer) → **[skeletal step unresolved]** → bicyclo[5.1.0]octanone. Computed contrary evidence: (i) the substrate T1 does not spontaneously close C8–C18 (relaxed T1 keeps the alkene); (ii) forced triplet closure is not a stationary point; (iii) ground-state Norrish-I is +45.5 kcal/mol above S0; (iv) no trans- or cis-leading skeletal TS was found from the folded conformer basin.

## 7. Failed attempts retained as provenance

- ORCA input-comment syntax errors (`!`-line title parsed as keywords): jobs `job_3ce5e7115097441ba8db1b8b582be580`, `job_02505ed81a2644c4a224481bd686c655`, `job_d24101012589424e9ccdc2a805a7ef3c`, `job_1d01005a81dd498785ab32953ce1037b`.
- `IMULT` is not a `%tddft` keyword in ORCA 6.1 (job `job_894942209d7148ba986b52f98e2cd654`); `NROOTS` + `TRIPLETS TRUE` is the supported form.
- Plain `WB97X` silently executed as RHF/TDA-CIS in this ORCA build (SCF −968.80 Eh, no XC term); detected by SCF-energy/state-character checks and replaced by WB97X-D4rev after an explicit acceptance test (`job_ec718070f64c4cdc866879524a4cdaf5`, echo "Exchange Range Separation … Long Range").
- Duplicate TXO triplet vertical jobs (batch items `sp_TXO_s0`/`sp_TXO_t1` both ran multiplicity 3); the TXO S0 singlet was computed separately (`job_a75920c0e09f4529908d96d93a6a3403`).
- Two triplet-batch staging failures resubmitted successfully in `batch_dc56f8aade6d49f69af080880043c05b`.
- No IRC/MECP computed.

## 8. Key output files

- Structures: `research/optS1.xyz`, `research/optPcis.xyz`, `research/optPtrans.xyz`, `research/optTS1g.xyz`, `research/optBR1.xyz`, `research/optS_T1.xyz`, `research/optTXO.xyz`, `research/optTXO_T1.xyz`, `research/optKetyl_T1.xyz`, `research/optSfold.xyz` (GFN2-xTB optimized).
- Vibrations/thermochemistry: `research/thermo_xtb.json`, `research/vib/hess_*.vibspectrum`, `research/hess_TS1g.hess`.
- TD-DFT: `outputs/execution_jobs/job_8937075656f3480f8290378ed41d2514/stdout.log`.
- B97-3c energies: `outputs/execution_results/e3c058b2ecb7434f0fd92d3f341e45415508a1f729c6e70cd6daaa26dba7fb6f.json`, `outputs/execution_results/c2f11fd65c8a57b36def59288809930abd33b4a26b0dcbcc1990f15df63434e1.json`, `outputs/execution_results/2eb1a5bab613fe34190b39abed9a9f1940e0fd899b55a2ef646606ae29904345.json`.
- Analyses: `outputs/execution_jobs/job_54e363b0e8204121b15880848bf5d73a/outputs/connectivity_check.json`, `outputs/execution_jobs/job_f128a0cd3f5c4a619eabcf0abc18fc94/outputs/energy_summary.json`, `outputs/execution_jobs/job_d17590db448840e89982af5ab6af5999/outputs/corrected_analysis.json`, `outputs/execution_jobs/job_f791579b598c442e9e46d3da0fddb9ba/outputs/structure_report.json`.

## 9. Arithmetic of the reported reaction values

All relative energies are simple differences of single-state energies at a common method and common reference: `ΔE(X) = [E(X) − E(S S0)] × 627.5094740621 kcal/mol per Eh`.

- TS1g (B97-3c): −845.724423545702 − (−845.818977730511) = +0.094554 Eh × 627.509 = **+59.33 kcal/mol**.
- P_cis − P_trans (B97-3c): −845.81092996045 − (−845.772630276996) = −0.038300 Eh × 627.509 = **−24.03 kcal/mol**.
- TXO T1 adiabatic-like (B97-3c): −973.206014387879 − (−973.299528321125) = +0.093514 Eh × 627.509 = **+58.7 kcal/mol = 2.545 eV**.
- Stoichiometry: every profile state has the same molecular formula C16H18O3 (or TXO C13H8OS); no fragment balancing is involved.

## 10. Scope and limitations

Gas-phase model; DMSO not explicitly solvated. No MECP, IRC, ISC or energy-transfer rates, no dr/yield prediction (out of scope). The thermodynamic cis preference (19.9–24.0 kcal/mol) is the supported selectivity statement; the TS-level formation comparison is unresolved. The 99% isolated-yield observation constrains connectivity only.
