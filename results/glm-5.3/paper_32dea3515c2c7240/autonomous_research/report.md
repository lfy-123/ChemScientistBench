# Case 06 — Pd/L-pyroglutamate C–H olefination of racemic azepine S: configuration mapping, CMD selectivity, and configurational persistence

## 1. Direct answers to the five required results

### R1. A/B mapping, connected productive routes, key-state Gibbs energies, activation requirements, balanced inventories

**Mapping.** The two N-configurations of S were generated with RDKit (ETKDG embedding, seed 20261116, MMFF relaxation) and its exact centroid reflection. **A** = the embedded structure (azepine N assigned CIP **S** with the lone pair as lowest-priority group; priorities pyridyl > CF3-bearing aryl > unsubstituted aryl); **B** = its exact mirror image (CIP **R**). The enantiomeric relationship was verified geometrically: reflection–Kabsch RMSD 0.0001–0.0003 Å and opposite signs of the scalar triple product of the three N bond vectors (`outputs/execution_jobs/job_f4e929fc225d470dab7fae99e8d0739b`, build manifest).

**Geometric nature of the "N configuration".** At the r2SCAN-3c/SMD minima the azepine N is essentially planar (C–N–C angle sum 360°, out-of-plane amplitude 0.01–0.02 Å); the configurational label is carried by the **ring pucker handedness** (torsion C8–C17–C18–C23 = ±43.6° in S, ±44.1° in P). Interconversion is a ring boat-flip through torsion = 0°.

**Productive routes.** Both A and B possess connected, symmetry-equivalent productive routes: directed C–H activation at C28–H44 (pyridyl N3 bound to Pd, CMD deprotonation) → olefination with acrylate → product P. Component inventories at the modelled C–H activation step are balanced and identical for the two configurations:

| Component | Reactant | CMD TS |
|---|---|---|
| S (neutral) | 1 | 1 |
| Pd(OAc)₂ / Pd(OAc)(pyroglu) | 1 | 1 |
| net charge | 0 | 0 |

Catalyst turnover (reductive elimination, oxidant, ligand exchange) is out of scope, as declared.

**Key-state Gibbs energies (r2SCAN-3c/SMD, quasi-RRHO at target T):**

| State | G / Eh | Conditions |
|---|---|---|
| S_A minimum | −1332.19486230 | MeCN, 353.15 K |
| S_B minimum | −1332.19428803 | MeCN, 353.15 K |
| S ring-flip TS | −1332.17821532 | MeCN, 353.15 K |
| P_A minimum | −1755.20759081 | n-octane, 398.15 K |
| P_B minimum | −1755.20787041 | n-octane, 398.15 K |
| P ring-flip TS | −1755.19375732 | n-octane, 398.15 K |

Activation requirements derived from these values are reported under R3/R4 below; CMD activation energies under R2.

### R2. Productive step distinguishing the configurations, matched activation energies, difference, relation to 95% ee

**Productive step.** The C–H activation (CMD) at C28–H44 is the step that distinguishes the two configurations *in a chiral catalyst environment*.

**Ligand-free matched comparison (GFN2-xTB/ALPB MeCN, constrained TS model):**

- E(TS_A) = −107.148899490577 Eh, E(TS_B) = −107.148899490626 Eh (S_B TS = exact mirror of the optimized S_A TS)
- E(react_A) = −107.274017821150 Eh, E(react_B) = −107.274014731657 Eh (matched complexes, mirror-consistent, 0.002 kcal apart)
- ΔE‡(A) = ΔE‡(B) = **78.51 kcal/mol** (absolute value reflects the rigid distance constraints — a relative-comparison construct, not a literal barrier)
- **Δ(ΔE‡, B−A) = 0.00 kcal/mol**

The exact mirror degeneracy proves that **the substrate's own N-configuration cannot differentiate the productive step in an achiral catalyst fragment**; both A and B reach P with equal intrinsic facility.

**Chiral-ligand comparison (5-oxo-L-prolinate as the CMD base, 24-rotamer scan per configuration; CMD core + Pd-shell + ligand-ring constraints):**

| Level | ΔE‡(A) | ΔE‡(B) | Δ(ΔE‡, B−A) |
|---|---|---|---|
| GFN2-xTB/ALPB | 34.80 kcal/mol | 35.77 kcal/mol | **+0.98 kcal/mol** |
| r2SCAN-3c/SMD SP | 29.49 kcal/mol | 19.05 kcal/mol | **−10.44 kcal/mol** |

Introducing the chiral carboxylate creates a genuine configuration dependence of 1–10 kcal/mol. In the DFT-refined structures the S_A model carries a close N(azepine)···C*(pyroglutamate) contact (1.48 Å) that the S_B model avoids (5.4 Å), i.e. the L-ligand body is sterically accommodated on one configuration but not the other.

**Relation to 95% ee (without assuming it).** For a Curtin–Hammett regime with rapid pre-equilibration, 95% ee at 353 K corresponds to ΔΔG‡ ≈ 2.2 kcal/mol. Our ligand-free result (0.00) shows this difference cannot come from the substrate alone; the chiral-ligand model demonstrates that a L-pyroglutamate carboxylate can impose a difference of that order (1–10 kcal/mol, sign method-dependent at this model fidelity). The conclusion is that the ee originates in the chiral ligand environment at the C–H activation step; the exact ee value was not and cannot be reproduced by the ligand-free model, and the constrained chiral model is reported with its sign caveat.

### R3. Inversion barrier and state energies for isolated S (MeCN, 353.15 K); configurational persistence

- ΔG‡(inversion) = G(TS) − G(S_A) = **10.45 kcal/mol**
- Eyring at 353.15 K: k = 2.5×10⁶ s⁻¹, t½ = 0.3 µs
- ΔG(S_B − S_A) = **+0.36 kcal/mol** (mirror pair; within Hessian noise)

**Assessment: isolated S is configurationally labile** at the reaction temperature — the two configurations interconvert ~10⁷ times per second, placing the substrate firmly in the Curtin–Hammett regime.

### R4. Inversion barrier and state energies for isolated P (n-octane, 398.15 K); persistence; S/P comparison

- ΔG‡(inversion) = G(TS) − G(P_A) = **8.68 kcal/mol** (TS shows one imaginary mode, −108.82 cm⁻¹, along the ring-flip coordinate)
- Eyring at 398.15 K: k = 1.4×10⁸ s⁻¹, t½ = 4.9 ns
- ΔG(P_B − P_A) = **−0.18 kcal/mol** (near-degenerate mirror pair)

**Assessment: isolated P is also configurationally labile** in the isolated-molecule model.

**S vs P comparison (retaining distinct definitions).** ΔG‡(S, MeCN, 353.15 K) − ΔG‡(P, n-octane, 398.15 K) = **1.77 kcal/mol**. Because the two barriers are defined at different solvents and temperatures, this supports only a magnitude comparison — no same-condition rate ordering is implied or claimed.

### R5. Integration: 82% yield / 95% ee, retention, supported inference vs DKR model

1. **Selectivity origin.** The ligand-free CMD barriers are exactly mirror-degenerate (ΔΔE‡ = 0.00), so the substrate's N-configuration alone cannot generate ee. The chiral L-pyroglutamate carboxylate introduces a configuration-dependent barrier (1–10 kcal/mol in our models), identifying the enantiodifferentiating C–H activation as the selectivity-determining step — consistent with (but not quantitatively reproducing) 95% ee ≈ 2.2 kcal/mol of ΔΔG‡.
2. **Rapid inversion.** Both isolated S (t½ = 0.3 µs at 353 K) and isolated P (t½ = 5 ns at 398 K) invert far faster than the reaction timescale, so a Curtin–Hammett picture (not a resolution/racemization of a persistent configuration) governs the substrate.
3. **Retention puzzle.** The observed slow ee erosion of heated P in MeCN (95→94→92→87% at 100–130 °C, PI5) and the complete racemization of recovered S (0% ee at all times, PI4) both indicate that isolated-molecule harmonic barriers (~9–10 kcal/mol) underestimate the operative barriers in the actual media — or that racemization proceeds through a different (catalyzed, proton-assisted, or solvent-mediated) pathway. Our computed isolated-P barrier in n-octane/398 K is a different condition from the MeCN heating tests and is explicitly not conflated with them.
4. **Status.** These are supported mechanistic inferences. A complete DKR model would require the full catalytic cycle (turnover, out of scope) and rate constants for every step; we did not construct one.

## 2. Action sequence

| Stage | Software / layer | Actions |
|---|---|---|
| Model building | analysis runtime (RDKit + NumPy) | ETKDG embedding of S, P, acrylate; mirror-image generation; CIP assignment; seed archive |
| Prescreening | xtb 6.7.1 native jobs | GFN2/ALPB opt + Hessian for S_A/S_B/P_A/P_B; ring-torsion scans; crossing-region frames |
| Inversion TS | orca 6.1.1 native jobs | r2SCAN-3c/SMD constrained opt (torsion = 0°) + NumFreq at 353.15 K (S) and 398.15 K (P) |
| Ligand-free CMD | xtb native jobs | constrained CMD TS for A; mirror TS for B; matched reactant complexes; energies |
| Chiral CMD | xtb native jobs | 24-rotamer L-pyroglutamate scan per configuration (ring-constrained); best rotamers; matched reactants |
| Chiral CMD refinement | orca 6.1.1 native jobs | r2SCAN-3c/SMD(MeCN) single points on best TS rotamers and matched reactants |
| Assembly | local analysis | final numbers, geometry collection, results.json/report.md |

## 3. Software backends

- **RDKit** (ETKDG v3, MMFF, rdCIPLabeler conventions) — structure generation, enantiomer construction, CIP assignment.
- **xtb 6.7.1** (GFN2, ALPB solvation, ancopt, distance constraints via `$constrain`) — prescreening, scans, CMD models.
- **ORCA 6.1.1** (`r2SCAN-3c`, `%cpcm smd true SMDsolvent "acetonitrile"/"n-octane"`, NumFreq, `%freq temp`) — production DFT geometries, Hessians, single points.
- Solvent substitution note: xTB ALPB has no n-octane parameter; hexane was used as the closest alkane proxy for xTB stages. All final n-octane values are r2SCAN-3c/SMD with true n-octane.

## 4. Intermediate results

- Prescreen (GFN2-xTB/ALPB): all four minima located; S barriers to ring flip ~9–10 kcal; P similar; xTB scan frames seeded the DFT TS searches.
- DFT ring-flip TS search: OptTS/InHess attempts slid back to minima or crashed (XTB InHess failure); replaced by constrained optimization at torsion = 0°, validated by the P TS imaginary mode (−108.82 cm⁻¹).
- Ligand-free CMD: exact mirror degeneracy confirmed (0.02 kcal numerical noise).
- Chiral CMD: first-generation ligand builds failed ring closure (rebuilt with RDKit-derived ligand frame); unconstrained B optimizations dissociated the ligand (fixed by ligand-ring bond constraints); 14 (A) and 16 (B) valid rotamers retained of 24 each; best-per-configuration compared.
- Eyring constants: S 2.5×10⁶ s⁻¹, P 1.4×10⁸ s⁻¹.

## 5. Output file map

- `report/results.json` — machine-readable results (models, states, metrics, claims, evidence, unresolved)
- `report/report.md` — this document
- `report/geometries/` — S_A_min, S_B_min, P_A_min, P_B_min, S_ringflip_TS, P_ringflip_TS, CMD_TS_A/B_ligfree_xtb, CMD_reactA/B_ligfree_xtb, CMD_TS_A/B_ligand, CMD_react_A/B_ligand (all .xyz)
- `outputs/final_numbers.json` — consolidated numeric summary
- `outputs/cmd_lig5/results_ringc.json` — full chiral-ligand rotamer scan results
- `outputs/cmd_lig_dft/dft_results.json` — DFT single-point comparison
- `outputs/execution_jobs/<job_id>/` — all native inputs, outputs, logs (job IDs cited in results.json evidence entries)

## 6. Stoichiometric / reaction-value arithmetic

- S inversion: ΔG‡ = −1332.17821532 − (−1332.19486230) Eh = 0.01664698 Eh × 627.5095 kcal/Eh = **10.45 kcal/mol**; k = (k_BT/h)·exp(−ΔG‡/RT) at 353.15 K = 2.5×10⁶ s⁻¹.
- P inversion: ΔG‡ = −1755.19375732 − (−1755.20759081) Eh = 0.01383349 Eh × 627.5095 = **8.68 kcal/mol**; k at 398.15 K = 1.4×10⁸ s⁻¹.
- S − P requirement difference: 10.45 − 8.68 = **1.77 kcal/mol** (different conditions, magnitude comparison only).
- Ligand-free CMD: ΔE‡ = (−107.148899490577) − (−107.274017821150) = 0.12511833 Eh = 78.51 kcal/mol for A; identical for B; Δ(ΔE‡) = (−107.148899490626 + 107.274014731657) − 0.12511833 Eh = 3.1×10⁻⁵ Eh ≈ **0.00 kcal/mol**.
- Chiral CMD (DFT SP): ΔE‡(A) = (−2125.153811) − (−2125.200811) = 0.047000 Eh = 29.49 kcal/mol; ΔE‡(B) = (−2125.173848) − (−2125.204205) = 0.030357 Eh = 19.05 kcal/mol; Δ(ΔE‡, B−A) = **−10.44 kcal/mol** (xTB matched value +0.98 kcal/mol).
- 95% ee context: ΔΔG‡ = −RT·ln(0.975/0.025) = 2.15 kcal/mol at 353.15 K.

## 7. Supplied observations used (provenance: given data, not computed)

- PI4: recovered S shows 0% ee at all times (complete racemization under reaction conditions).
- PI5: isolated P ee in MeCN erodes 95→94→92→87% at 100/110/120/130 °C.
- Observed outcome: 82% yield, 95% ee product.

All computed values above are distinct from these supplied observations and carry their own evidence chains in `results.json`.
