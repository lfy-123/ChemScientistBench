# Ligand-handedness thermodynamics of [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻

**Direct answer.** The two accessible relative ligand-handedness arrangements of the intact ruthenium dimer anion are **not** thermodynamically equivalent. At 298.15 K (isolated gas-phase anion, dispersion-inclusive DFT with harmonic quasi-RRHO thermochemistry) the **same-handed (P,P) arrangement is more stable than the opposite-handed (P,M) arrangement by ΔG = +3.49 kcal/mol (5.90 RT)**. The two-state equilibrium ratio is K(opposite/same) = exp(−ΔG/RT) = 2.75 × 10⁻³ (1.38 × 10⁻³ after weighting the two degenerate same-handed enantiomers against the single achiral opposite-handed state), i.e. ≥ 99.9 % same-handed in this model. The experimental salt `structure_03.cif` crystallizes exactly this preferred same-handed diastereomer, as a **racemate** (equal (P,P) and (M,M) anions related by the inversion center of C 2/c). Molecular-level origin (qualitative): in the opposite-handed form the two BIPHEP backbones are pressed into a more compressed, interdigitated contact geometry (shortest cross-ligand H···H 2.267 Å; 14 cross-ligand C···C pairs < 4.0 Å) than in the same-handed form (2.379 Å; 8 pairs), while phenyl C–H···Cl contacts to the Ru₂Cl₅ core are identical in count (12; 4 terminal + 8 bridging) and do not differentiate the diastereomers. The preference is method-robust: B97-3c single points reproduce it to within 0.004 kcal/mol (+3.394 vs +3.390 kcal/mol).

---

## 1. System, question and conventions

* **Target (from `data/inputs/system.json`):** intact monoanion `[{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻`, two unsubstituted BIPHEP ligands (C₃₆H₂₈P₂ each), two Ru(II) centers (d⁶, closed-shell singlet), three bridging chlorides, one terminal chloride per Ru — a face-sharing bioctahedral Ru₂Cl₅ core. Total composition C₇₂H₅₆Cl₅P₄Ru₂, charge −1, 139 atoms.
* **Question:** are the same-handed ((P,P)/(M,M)) and opposite-handed ((P,M)) relative axial-handedness arrangements of the two BIPHEP backbones thermodynamically equivalent at ≈ 298 K, and if not, why?
* **Thermodynamic convention:** isolated gas-phase anion, charge −1, multiplicity 1; harmonic quasi-RRHO thermochemistry at **T = 298.15 K**, 1 atm (ORCA default conventions, identical for both states). The diethylammonium counterion and the crystal lattice are treated as **separate structural context** (Section 6), consistent with the route guidance that the quantitative comparison concerns the anion.
* **Handedness label:** sign of the biphenyl dihedral C(ortho,2)–C(ipso,1)–C(ipso,1′)–C(ortho,2′) (P atoms on the ortho carbons); positive = P, negative = M. The two ligands of one dimer are "same-handed" if their signed torsions have equal sign.

## 2. Action sequence (dependency-ordered)

| # | Step | Tool / software | Key settings |
|---|------|-----------------|--------------|
| 1 | CIF symmetry expansion → complete anion + cation; core verification; handedness assignment; construction of the opposite-handed candidate (mirror one ligand through its Ru–P–P chelate plane); salt-contact search | managed Python (`code/build_candidates.py`, stdlib), workflows runtime | C 2/c operations applied; covalent-radius connectivity (r_i+r_j+0.40 Å; H to nearest heavy < 1.35 Å); minimum-image component unwrapping |
| 2 | Handedness/identity re-check of the candidates | managed Python (`code/analyze_structure.py`) | same connectivity rules on plain Cartesian coordinates |
| 3 | Pre-relaxation of both candidates | native **xTB 6.7.1**, `--gfn 2 --opt --chrg -1 --uhf 0`, 8 cores each | runs `job_21e1d311…` (same), `job_d38de94f…` (opp) |
| 4 | DFT geometry optimization of both candidates | native **ORCA 6.1.1**, `! r2SCAN-3c Opt RIJCOSX def2/J`, charge −1, mult 1, PAL20, maxcore 3000 MB/proc, SCF maxiter 250 (`code/orca_opt_same.inp`, `code/orca_opt_opp.inp`) | runs `job_ce401c43…` (same), `job_c5dba4bd…` (opp) |
| 5 | Harmonic frequencies + thermochemistry at both optima | native **ORCA 6.1.1**, `! r2SCAN-3c Freq RIJCOSX def2/J`, tight SCF (`code/orca_freq_*.inp`) | runs `job_1ebd8d29…` (same), `job_6fbb56b2…` (opp) |
| 6 | Structure/contact analysis of both optima | managed Python (`code/analyze_structure.py`, `code/compare_candidates.py`) | cross-ligand H···H and C···C counts at fixed cutoffs; C–H···Cl < 3.0 Å by Cl type |
| 7 | Two-state thermodynamic comparison | managed Python (`code/thermo_comparison.py`) | ΔG = G(opp) − G(same); K = exp(−ΔG/RT) |
| 8 | Method-sensitivity cross-check | native **ORCA 6.1.1**, `! B97-3c RIJCOSX def2/J` single points on both r²SCAN-3c geometries (`code/orca_sp_b97_*.inp`) | runs `job_857de264…` (same), `job_2515dc9f…` (opp) |

r²SCAN-3c = r²SCAN meta-GGA + D4 dispersion + geometrical counterpoise (gCP), def2-mTZVPP basis, def2-ECP for Ru. B97-3c = B97-GGA + D3(BJ,ATM) + gCP, def2-mTZVP. Both are dispersion-inclusive as required by the route. Resource use: 20 cores / 70 GB per quantum job, two jobs concurrent (≤ 40 of 48 cores); single-point/frequency jobs ran 0.4–7.6 h each.

## 3. What the experimental structure contains (step 1)

Symmetry expansion of the 79-site asymmetric unit gives 4 complete anions + 4 diethylammonium cations per cell (Z = 4); **no ether-solvent coordinates are resolved** in the CIF (the solvent appears only in the chemical formula), and none was invented.

* Anion formula Ru₂Cl₅P₄C₇₂H₅₆ (139 atoms) — matches the target identity; each Ru is 6-coordinate (2 P + 3 μ-Cl + 1 Cl_term).
* Core metrics: Ru–Ru 3.320 Å; Ru–P 2.270–2.276 Å; Ru–Cl(bridging) 2.406–2.534 Å; Ru–Cl(terminal) 2.414 Å.
* **Both BIPHEP backbones have biphenyl torsion +78.32°** → the crystallographic anion is the **same-handed (P,P)** diastereomer (the two ligands are related by the crystallographic 2-fold axis, a proper rotation that preserves handedness).
* Salt contacts: diethylammonium N–H···Cl(terminal) **2.418 Å at 161.4°** (two symmetry-related H-bonds), weaker N–H···Cl(bridging) at 2.797/2.839 Å, ethyl C–H···Cl(bridging) 2.987 Å.

Evidence: `outputs/execution_jobs/job_7040999bfb1e4fe0a823fcc2d820313f/outputs/analysis/crystal_analysis.json` and the exported geometries `…/outputs/structures/anion_same.xyz`, `…/outputs/structures/anion_opposite.xyz`, `…/outputs/structures/cation.xyz`.

## 4. Relaxation and stationary-point validation (steps 3–5)

Both candidates were pre-relaxed with GFN2-xTB and then fully optimized with r²SCAN-3c. **Both optimizations converged normally and both harmonics show zero imaginary frequencies** (417 modes incl. 6 trans/rot; lowest genuine modes 11.91 cm⁻¹ same-handed, 14.46 cm⁻¹ opposite-handed) — both are genuine local minima, so the comparison is between valid thermodynamic states, not unconverged geometries.

| Quantity | same-handed (P,P) | opposite-handed (P,M) |
|---|---|---|
| biphenyl torsions (optimized) | +70.96° / +70.96° | +76.13° / −73.89° |
| Ru–Ru (Å) | 3.349 | 3.393 |
| E_elec (Eh) | −6633.395031503 | −6633.389629370 |
| ZPE (Eh) | 1.06568815 | 1.06567571 |
| G − E(el) correction (Eh) | 0.96914438 | 0.96930766 |
| **G, 298.15 K (Eh)** | **−6632.42588758** | **−6632.42032146** |

Handedness was retained through relaxation in both cases (checked programmatically after xTB and after DFT), so the two states represent the intended stereochemical identities; the relative configuration did not collapse into a single well.

## 5. Thermodynamic comparison (steps 5, 7, 8)

Arithmetic (all quantities from the r²SCAN-3c jobs, identical conventions):

```
ΔE(elec)  = E(opp) − E(same) = (−6633.389629370) − (−6633.395031503) = +0.00540213 Eh = +3.390 kcal/mol
ΔZPE      = 1.06567571 − 1.06568815                                         = −0.00001244 Eh = −0.008 kcal/mol
ΔG(thermal)= (0.96930766 − 0.96914438)                                      = +0.00017572 Eh = +0.110 kcal/mol
ΔG(298 K) = G(opp) − G(same) = (−6632.42032146) − (−6632.42588758)          = +0.00556612 Eh = +3.493 kcal/mol
ΔG/RT     = 3.493 / (1.98720425864083e-3 × 298.15)                          = 5.90
K(opp/same)= exp(−ΔG/RT) = exp(−5.895)                                      = 2.75 × 10⁻³
```

* **ΔG(opposite − same) = +3.49 kcal/mol at 298.15 K** — about **6 RT**, far outside thermal noise: the two arrangements are decisively **not equivalent**, and the same-handed form is the preferred one.
* Two-state populations: same-handed ≈ 99.7 % (99.86 % after the 2:1 enantiomer/meso statistical weighting).
* Method check: B97-3c single points give ΔE(elec) = **+3.394 kcal/mol** (E_same = −6632.748047805 Eh, E_opp = −6632.742639123 Eh) — the sign and magnitude are method-robust within dispersion-inclusive DFT.

Evidence: `outputs/execution_jobs/job_bd10117a1ad545c293e0879a5adae98a/outputs/analysis/thermo_comparison.json`, plus the per-job summaries and raw ORCA logs listed in `report/results.json` (§ reproducibility.artifact_index).

## 6. Molecular-level explanation and salt context (steps 1, 6)

* **Crowding/contact test.** On the optimized geometries (common definition: plain interatomic distances, ligand membership from P-atom connectivity): same-handed has 2 cross-ligand H···H contacts < 2.5 Å (shortest 2.379 Å) and 8 cross-ligand C···C pairs < 4.0 Å (22 < 4.5 Å); opposite-handed has 1 H···H < 2.5 Å but at a shorter 2.267 Å, and **14** C···C pairs < 4.0 Å (29 < 4.5 Å, shortest 3.440 Å). The opposite-handed backbone arrangement is therefore the more interdigitated/compressed one. A pure "count of very short H···H clashes" would not have reproduced the ordering, which is why the broader C···C contact surface is reported as the meaningful descriptor.
* **C–H···Cl interactions.** Phenyl C–H···Cl contacts < 3.0 Å are **identical in count** in both forms (12; 4 to terminal, 8 to bridging chlorides; shortest 2.43–2.44 Å). They are candidate stabilizing contacts but are not the differentiator; consistent with the route, no uncomputed energetic contribution is assigned to them.
* **Interpretation status.** The steric-contact picture is a *geometric-compatibility interpretation* supported by the total thermodynamics; it is not a proven unique cause (no interaction-energy decomposition was computed — explicitly out of the route's scope).
* **Salt context.** The diethylammonium cations hydrogen-bond to the anion's **terminal** chlorides (N–H···Cl 2.418 Å, 161.4°) with weaker bridging-Cl contacts. These lattice contacts were measured at 183 K in the crystal and are deliberately **excluded** from the anion thermodynamic model. Three distinct levels must not be conflated: (i) intramolecular relative handedness (same vs opposite — computed here, same-handed preferred); (ii) enantiomeric composition of the sample (the crystal is racemic: (P,P) and (M,M) anions in equal amounts, related by inversion — "same-handed" does not mean enantiopure); (iii) the salt environment (H-bonded lattice, not part of the anion's internal thermodynamics).

## 7. Failed attempts and diagnostics (preserved)

* `build_candidates` v1/v2 (jobs `job_c5e00a35…`, `job_50a6e9a6…`): the component extraction wrote **periodicity-wrapped** molecules (parts of the anion lay across the cell boundary in Cartesian space). The first two xTB optimizations fed by those files (`job_6389d41e…`, `job_06f69989…`) are physically meaningless and were **discarded**; the bug was diagnosed by a connectivity check (`single_connected_component: false`) and fixed by minimum-image unwrapping in v4.
* Build v3 (`job_ba575f47…`) crashed (`'function' object is not subscriptable`); fixed and re-run as v4.
* The corrected pipeline re-verified identity (formula, connectivity, 3 bridging + 2 terminal Cl, 6-coordinate Ru) after every stage.

## 8. Limitations and unresolved questions

1. Gas-phase anion model: no counterion, solvent, or crystal field in the thermochemistry; transferability to the salt (and to solution) is qualitative only.
2. One representative conformer per diastereomer; phenyl-rotamer and chelate-conformation ensembles were not exhaustively searched (explicitly not required). ΔG refers to these representative states.
3. Harmonic quasi-RRHO thermochemistry with very low modes (11.9 / 14.5 cm⁻¹): the entropy terms carry uncertainty, though ΔG is dominated by ΔE(elec) (+3.39 of +3.49 kcal/mol).
4. Confirmed by two dispersion-inclusive DFT methods, but no higher-level (e.g., DLPNO-CCSD(T)) benchmark; absolute composite-DFT errors for such gaps are typically ≲ 1 kcal/mol.
5. Interconversion barriers, ligand exchange, and catalytic performance were not computed (out of scope). Equilibrium populations should not be read as kinetic accessibility.

## 9. Files

* Final structured results: `report/results.json`
* Inputs: `data/inputs/system.json`, `data/inputs/crystal_structures/structure_03.cif` (+ `index.json`, `README.md`)
* Programs: `code/build_candidates.py`, `code/analyze_structure.py`, `code/compare_candidates.py`, `code/parse_orca_freq.py`, `code/extract_orca_geometry.py`, `code/thermo_comparison.py`; ORCA decks `code/orca_opt_*.inp`, `code/orca_freq_*.inp`, `code/orca_sp_b97_*.inp`
* Key evidence (all relative to the workspace root, full index in `report/results.json`):
  * `outputs/execution_jobs/job_7040999bfb1e4fe0a823fcc2d820313f/outputs/analysis/crystal_analysis.json`
  * `outputs/execution_jobs/job_ce401c43be594d85ad1ae320b684a364/{stdout.log,orca_opt_same.xyz}` and `outputs/execution_jobs/job_c5dba4bd2caa4e28a118b9220eb2fc79/{stdout.log,orca_opt_opp.xyz}`
  * `outputs/execution_jobs/job_1ebd8d29b853491a9465e29c22068ad9/stdout.log`, `outputs/execution_jobs/job_6fbb56b20049488fac0d42ac121242ce/stdout.log` (frequencies/thermochemistry)
  * `outputs/execution_jobs/job_857de264c77e4a28a92880a06dd344c9/stdout.log`, `outputs/execution_jobs/job_2515dc9ffad24534a60372afa9811100/stdout.log` (B97-3c checks)
  * Analyses: `outputs/execution_jobs/job_5ce9213c1b424f508c3211fa707b2ac7/outputs/analysis/candidate_contact_comparison.json`, `outputs/execution_jobs/job_bd10117a1ad545c293e0879a5adae98a/outputs/analysis/thermo_comparison.json`, and the per-structure JSONs under `outputs/execution_jobs/<job_id>/outputs/analysis/`
